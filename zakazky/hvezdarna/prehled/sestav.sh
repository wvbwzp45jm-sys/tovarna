#!/bin/bash
# Přehled obsahu Mirasky: skupiny (node tiery.mjs), data, vložení a zabalení Smaragdem do jednoho souboru.
set -euo pipefail
cd "$(dirname "$0")"
python3 - <<'PY'
import json
d=json.load(open('prehled.json'))
import os
d['plan']=json.load(open(os.path.expanduser('~/minie/data/tovarna-plan.json')))
s=open('sablona.html').read().replace('/*DATA*/null', json.dumps(d,ensure_ascii=False).replace('</','<\\/'))
open('stranka.html','w').write(s)
PY
python3 ~/minie/projekty/design-system/sestav.py stranka.html mirasky-prehled.html
