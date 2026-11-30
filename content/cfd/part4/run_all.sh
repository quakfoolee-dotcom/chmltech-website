#!/bin/bash
# Run step cases in sequence: run_all.sh "model:level model:level ..."   (serial, one core)
source /usr/share/openfoam/etc/bashrc >/dev/null 2>&1
cd "$(dirname "$0")"
for ml in $1; do
  m=${ml%%:*}; l=${ml##*:}; c=runs/${m}_${l}
  [ -f $c/done ] && continue
  rm -rf $c; NITER=${NITER:-4000} python3 make_case.py $c $m $l > /dev/null
  (cd $c && blockMesh > log.blockMesh 2>&1 && S=$(date +%s) && simpleFoam > log.simpleFoam 2>&1; echo "$? $(( $(date +%s)-S ))" > done)
  echo "$c $(cat $c/done)" >> runs/progress.log
done
