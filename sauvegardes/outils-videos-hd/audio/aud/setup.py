import subprocess,time,json
from playwright.sync_api import sync_playwright
def start(lang='ar',port=8794):
    srv=subprocess.Popen(['python3','-m','http.server',str(port)],cwd='/home/claude/suivi-coran',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
    return srv
