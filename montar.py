"""Monta a pasta publicada: as páginas e o config.json que o aplicativo lê."""
import json, os, pathlib, shutil, sys

out = pathlib.Path(sys.argv[1])
config = json.loads(pathlib.Path('config.json').read_text(encoding='utf-8'))
token = os.environ.get('POSTHOG_TOKEN', '').strip()

if 'token' in config:
    sys.exit('O token não fica no config.json. Use o segredo POSTHOG_TOKEN.')
if not isinstance(config.get('analytics'), bool):
    sys.exit('Em config.json, analytics precisa ser true ou false, sem aspas.')
if token and not token.startswith('phc_'):
    sys.exit('POSTHOG_TOKEN precisa ser o project token, que começa com phc_. Nunca use a chave pessoal.')
if config['analytics'] and not token:
    sys.exit('Analytics ligado sem o segredo POSTHOG_TOKEN. Nada foi publicado.')

config['token'] = token if config['analytics'] else ''
out.mkdir()
for page in ('index.html', 'privacidade.html'):
    shutil.copy(page, out)
(out / 'config.json').write_text(json.dumps(config) + '\n', encoding='utf-8')
print('Site montado, analytics', 'ligado' if config['analytics'] else 'desligado')
