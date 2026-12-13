set -e
cd "$(dirname "$0")"
python3 build.py >/dev/null; python3 pal_patch.py >/dev/null; python3 deep_patch.py >/dev/null; python3 ihrisko.py >/dev/null; python3 v8.py >/dev/null; python3 pomalsie.py >/dev/null
STORE=1 python3 i18n_build.py | head -3; cp weirder.html /tmp/store_src.html
python3 i18n_build.py | head -3; node --check /tmp/app.js
python3 store_build.py; node --check /tmp/store.js
