#!/bin/bash
cp -r /repo /w && cd /w
pip install -q uv 2>/dev/null; export UV_SYSTEM_PYTHON=1
uv pip install -q -e ".[default,test]" /wheel/*.whl || exit 9
uv pip list 2>/dev/null | grep -iE "^(numpy|pymoo|pytest|tcp|scipy) "
python /api.py & 
export GITHUB_ACTIONS=true GITHUB_API_URL=http://127.0.0.1:8099 GITHUB_REPOSITORY=ai/do GITHUB_TOKEN=x GITHUB_RUN_ID=1
printf 'every = 4\nmin_failed_runs = 3\n' > tcp-ga.toml
F1="networkx/generators/joint_degree_seq.py"; F2="networkx/algorithms/approximation/traveling_salesman.py"
for i in 1 2 3 4 5; do
  git checkout -q $F1 $F2
  case $i in 2|3) sed -i '463s/==/!=/' $F1;; 4|5) sed -i '1271s/>/>=/' $F2;; esac
  export GITHUB_SHA=commit$i
  echo "$(date +%s) bat dau $i" >> /out/api.log
  t=$(date +%s); timeout 1200 python -m pytest -q --tcp --junitxml=r.xml --doctest-modules --pyargs networkx > /out/p$i.log 2>&1
  echo "== lan $i exit=$? $(( $(date +%s)-t ))s"; sed -n '/= tcp-ga =/,$p' /out/p$i.log | cut -c1-200
  tcp-ga record r.xml; tcp-ga report > /out/r$i.md; cp r.xml /out/r$i.xml; du -h .tcp/history.sqlite
done
cp .tcp/history.sqlite /out/; git status --short
