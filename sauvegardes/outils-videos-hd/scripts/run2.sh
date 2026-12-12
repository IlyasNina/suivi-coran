cd /home/claude/suivi-coran
for s in /tmp/hdt/part38.py /tmp/hdt/fr/p38.py; do echo "== $s"; timeout 900 python3 $s 2>&1 | grep -i "introuvable\|error\|steps" ; done
python3 /tmp/hdt/renderall.py >/tmp/hdt/r1.log 2>&1; echo r1 $?
python3 /tmp/hdt/fr/render_main.py >/tmp/hdt/r3.log 2>&1; echo r3 $?
echo DONE
