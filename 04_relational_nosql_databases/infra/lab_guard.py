"""Optional lab guard: inspect a dedicated local Compose project, never start it."""
import json
import os
import re
import subprocess
from contextlib import contextmanager

SERVICES = {
    'postgres': ('postgres:16.6', '5432/tcp', '5433', '/var/lib/postgresql/data', 'pgdata'),
    'mongodb': ('mongo:7.0', '27017/tcp', '27017', '/data/db', 'mongodata'),
    'cassandra': ('cassandra:5.0', '9042/tcp', '9042', '/var/lib/cassandra', 'cassandradata'),
}


def requested():
    return os.getenv('RUN_LIVE_DB') == '1' and os.getenv('EP04_LAB_CONFIRM') == 'SIM'


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def docker(*args):
    # Explicit local socket; do not honor a remote Docker context or host.
    env = {k: v for k, v in os.environ.items() if k not in ('DOCKER_HOST', 'DOCKER_CONTEXT', 'DOCKER_TLS_VERIFY', 'DOCKER_CERT_PATH')}
    try:
        result = subprocess.run(['docker', '--host', 'unix:///var/run/docker.sock', *args],
                                env=env, capture_output=True, text=True, timeout=10, check=True)
    except (OSError, subprocess.SubprocessError):
        raise RuntimeError('Não foi possível comprovar o isolamento Docker local.') from None
    return result.stdout


def verify_lab(service):
    require(requested(), 'Duas confirmações explícitas são necessárias.')
    project = os.getenv('EP04_LAB_PROJECT', '')
    require(re.fullmatch(r'ep04-lab-[a-f0-9]{8}', project), 'Use projeto descartável ep04-lab-XXXXXXXX (hex).')
    image, internal, port, destination, volume = SERVICES[service]
    ids = docker('ps', '-q', '--no-trunc', '--filter', f'label=com.docker.compose.project={project}',
                 '--filter', f'label=com.docker.compose.service={service}').split()
    require(len(ids) == 1, 'Esperado exatamente um container ativo do serviço dedicado.')
    info, = json.loads(docker('inspect', ids[0]))
    config = info['Config']; host = info['HostConfig']; state = info['State']
    labels = config.get('Labels') or {}
    require(labels.get('com.docker.compose.project') == project and labels.get('com.docker.compose.service') == service,
            'Identidade Compose divergente.')
    require(config.get('Image') == image and state.get('Running') and state.get('Health', {}).get('Status') == 'healthy',
            'Imagem ou saúde do serviço não confirmada.')
    require(not host.get('Privileged') and host.get('NetworkMode') not in ('host', 'none') and not host.get('NetworkMode', '').startswith('container:'),
            'Modo de execução não isolado.')
    bindings = info['NetworkSettings']['Ports'].get(internal)
    require(bindings == [{'HostIp': '127.0.0.1', 'HostPort': port}], 'Porta local exclusiva não confirmada.')
    require(all(not b for k, b in info['NetworkSettings']['Ports'].items() if k != internal), 'Porta adicional publicada.')
    mounts = info.get('Mounts', [])
    require(all(m.get('Type') == 'volume' and m.get('Name', '').startswith(project + '_') for m in mounts),
            'Montagem compartilhada, externa ou não identificada.')
    selected = [m for m in mounts if m.get('Destination') == destination]
    require(len(selected) == 1 and selected[0].get('Name') == project + '_' + volume, 'Volume de dados não dedicado.')
    for mount in mounts:
        users = docker('ps', '-a', '-q', '--no-trunc', '--filter', 'volume=' + mount['Name']).split()
        require(users == ids, 'Volume associado a outro container.')
        v, = json.loads(docker('volume', 'inspect', mount['Name']))
        require((v.get('Labels') or {}).get('com.docker.compose.project') == project,
                'Propriedade do volume não confirmada.')
    networks = info['NetworkSettings'].get('Networks', {})
    require(set(networks) == {project + '_default'}, 'Rede Compose dedicada não confirmada.')
    network, = json.loads(docker('network', 'inspect', project + '_default'))
    require((network.get('Labels') or {}).get('com.docker.compose.project') == project, 'Propriedade da rede não confirmada.')
    require(set((network.get('Containers') or {}).keys()) == set(ids), 'Rede contém outros containers ativos.')
    # This confirms deployment metadata, not the provenance of every stored row.
    return int(port)


@contextmanager
def recover_created(cleanup, name):
    """Compensate only an object whose successful creation was acknowledged.
    An ambiguous creation result must be inspected manually, never guessed.
    """
    try:
        yield
    except BaseException:
        try:
            cleanup()
        except Exception:
            print('Limpeza não confirmada; inspecione manualmente o objeto desta sessão:', name)
        raise
