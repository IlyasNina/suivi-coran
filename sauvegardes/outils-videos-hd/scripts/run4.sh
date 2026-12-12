cd /home/claude/suivi-coran
for s in /tmp/hdt/en/rec_en.py /tmp/hdt/fr/rec_en_fr.py; do echo "== $s"; timeout 900 python3 $s 2>&1 | grep -i "introuvable\|error\|swipe\|Traceback" ; done
python3 /tmp/hdt/en/render_en.py >/tmp/hdt/r2.log 2>&1; echo r2 $?
python3 /tmp/hdt/fr/render_en.py >/tmp/hdt/r4.log 2>&1; echo r4 $?
echo DONE
