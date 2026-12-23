#!/bin/bash
# check.sh <pyoil> <proof.lean> : generate, compile the proof in a box, replay in the kernel, judge
set -u; H=$(cd "$(dirname "$0")" && pwd); W=$(mktemp -d); trap "rm -rf $W" EXIT; mkdir $W/m $W/p
python3 $H/gen.py "$1" > $W/m/Model.lean 2>/dev/null || { echo "generator refused"; exit 1; }
(cd $W/m && lean -o Model.olean Model.lean) >$W/log 2>&1 || { echo "model does not compile"; cat $W/log; exit 1; }
cp "$2" $W/p/Proof.lean
bwrap --ro-bind /usr /usr --symlink usr/bin /bin --symlink usr/lib64 /lib64 --symlink usr/lib /lib --ro-bind /etc/alternatives /etc/alternatives --proc /proc --dev /dev --tmpfs /tmp \
  --ro-bind $W/m /m --bind $W/p /p --unshare-all --die-with-parent --clearenv --setenv PATH /usr/bin --setenv LEAN_PATH /m --chdir /p \
  timeout 60 lean -o Proof.olean Proof.lean >$W/plog 2>&1; r=$?
echo "lean on the proof: exit $r; $(grep -m1 -E 'error|sorry' $W/plog | cut -c1-110)"
[ -f $W/p/Proof.olean ] || { echo "REFUSED: no compiled proof"; exit 1; }
LEAN_PATH=$W/m:$W/p leanchecker Proof >$W/klog 2>&1; k=$?; echo "kernel replay: exit $k $(tail -1 $W/klog | cut -c1-110)"
LEAN_PATH=$W/m:$W/p lean --run $H/Judge.lean NewtonRoot stays_above converges result_is_good arrives; j=$?
[ $k = 0 ] && [ $j = 0 ] && [ $r = 0 ] && echo "=> ALL PROVED" || { echo "=> REFUSED"; exit 1; }
