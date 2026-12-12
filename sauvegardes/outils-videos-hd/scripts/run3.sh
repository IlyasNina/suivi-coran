cd /home/claude/suivi-coran
timeout 900 python3 /tmp/hdt/part38.py 2>&1 | grep "DBG\|introuvable\|steps"
python3 /tmp/hdt/renderall.py >/tmp/hdt/r1.log 2>&1; echo r1 $?
python3 /tmp/hdt/fr/render_main.py >/tmp/hdt/r3.log 2>&1; echo r3 $?
echo DONE
