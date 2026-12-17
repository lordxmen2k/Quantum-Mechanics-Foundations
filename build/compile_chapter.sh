#!/bin/sh
# Compile one chapter on its own, to catch LaTeX errors early.
# Usage: sh build/compile_chapter.sh ch07
set +e
NN="$1"
[ -z "$NN" ] && { echo "usage: sh build/compile_chapter.sh chNN"; exit 1; }
cd "$(dirname "$0")/../source" || exit 1
cat > _test_chapter.tex <<EOF
\\documentclass[11pt,twoside,openany]{book}
\\input{identity}
\\input{preamble}
\\input{generated}
\\begin{document}
\\input{chapters/$NN}
\\end{document}
EOF
xelatex -interaction=nonstopmode -halt-on-error _test_chapter.tex >/dev/null 2>&1
if grep -q '^!' _test_chapter.log; then
  echo "LATEX ERRORS:"
  grep -n '^!' -A6 _test_chapter.log | head -50
else
  echo "no LaTeX error"
fi
echo "undefined references: $(grep -c 'undefined' _test_chapter.log)"
echo "missing characters:  $(grep -c 'Missing character' _test_chapter.log)"
