cd /home/claude/suivi-coran
for s in /tmp/hdt/part12.py /tmp/hdt/fr/p12.py /tmp/hdt/fr/p38.py /tmp/hdt/fr/rec_en_fr.py; do echo "== $s"; timeout 900 python3 $s 2>&1 | grep -i "introuvable\|error\|steps\|swipe" ; done
echo "== render"
python3 /tmp/hdt/renderall.py >/tmp/hdt/r1.log 2>&1; echo r1 $?
python3 /tmp/hdt/en/render_en.py >/tmp/hdt/r2.log 2>&1; echo r2 $?
python3 /tmp/hdt/fr/render_main.py >/tmp/hdt/r3.log 2>&1; echo r3 $?
python3 /tmp/hdt/fr/render_en.py >/tmp/hdt/r4.log 2>&1; echo r4 $?
echo DONE
