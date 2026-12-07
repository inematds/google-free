#!/usr/bin/env bash
# Suíte local do kit (não precisa de GPU): compila os casos e confere README, PLAYBOOK e guia.
set -u; cd "$(dirname "$0")/.."; f=0
ok(){ echo "ok   $1"; }; ruim(){ echo "FALHA $1"; f=1; }
for c in casos/caso3_transcrever.py casos/caso2_blender.py casos/caso1_modelo_aberto.py; do
  python3 -m py_compile "$c" && ok "$c compila" || ruim "$c não compila"
  grep -q 'json.dumps' "$c" && ok "$c imprime o JSON do resultado" || ruim "$c sem JSON de resultado"
done
for d in README.md README.en.md README.es.md PLAYBOOK.md guia/index.html guia/en/index.html guia/es/index.html; do
  [ -s "$d" ] && ok "$d existe" || ruim "$d falta"
done
grep -q "O processo, do início ao fim" README.md && ok "README tem o processo" || ruim "README sem 'O processo, do início ao fim'"
grep -rqE '\{\{[A-Z_]+\}\}' guia README*.md && ruim "placeholder {{…}} solto" || ok "sem placeholder"
for h in guia/index.html guia/en/index.html guia/es/index.html; do
  [ -s "$h" ] || continue
  for img in $(grep -o 'src="[^"]*\.jpg"' "$h" | cut -d'"' -f2 | grep -v '^http'); do
    [ -s "$(dirname "$h")/$img" ] || ruim "$h: imagem $img não existe"
  done
done
[ $f = 0 ] && echo "conferir: ok" || { echo "conferir: FALHOU"; exit 1; }
