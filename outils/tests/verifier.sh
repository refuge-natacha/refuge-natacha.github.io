#!/bin/sh
# Lance tous les tests du refuge et dit clairement si tout va bien.
# Usage : sh outils/tests/verifier.sh   (depuis n'importe où)
# Finit par « TOUT EST OK » ou par la liste des tests en échec.

ICI=$(cd "$(dirname "$0")" && pwd)
JOURNAL="$ICI/captures/journaux"
mkdir -p "$JOURNAL"
TESTS="fit jump teaser sound knife2 mod3 feat decorfit jeu bonus bienvenue"
ECHECS=""

for t in $TESTS; do
  [ -f "$ICI/$t.py" ] || continue
  printf '%-10s ' "$t"
  python3 "$ICI/$t.py" > "$JOURNAL/$t.txt" 2>&1
  code=$?
  pb=""
  [ $code -ne 0 ] && pb="le script a planté (code $code)"
  grep -q "^errors \[\]$" "$JOURNAL/$t.txt" || pb="${pb:+$pb ; }pas de ligne « errors [] »"
  # Signaux d'échec écrits par les scripts
  if grep -nE "<<<|MOVES|CHECK|overflow [1-9]| False|ECHEC" "$JOURNAL/$t.txt" > "$JOURNAL/$t.pb"; then
    pb="${pb:+$pb ; }signal d'échec : $(head -1 "$JOURNAL/$t.pb" | cut -c1-140)"
  fi
  if [ -n "$pb" ]; then
    echo "ÉCHEC : $pb"
    ECHECS="$ECHECS $t"
  else
    echo "ok"
  fi
done

echo
if [ -z "$ECHECS" ]; then
  echo "TOUT EST OK"
else
  echo "PROBLÈMES :$ECHECS (détails dans outils/tests/captures/journaux/)"
  exit 1
fi
