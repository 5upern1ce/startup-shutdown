import os, time
myFile="chris cross animal sauce.txt"
pathCheck = os.environ['USERPROFILE']+f"\Desktop\{myFile}"
os.system("START CMD /K ECHO You have 3 minutes to add the file to desktop, GOOD LUCK :3")

def osCheck(pathCheck):
    start = time.time()
    checking =True
    while checking:
        currenttime=time.time()
        if (currenttime-start)<=160:
            if os.path.isfile(pathCheck):
                checking=False
            else:
                pass
        else:
            shutdown()
            checking=False
def shutdown():
    os.system('shutdown -s -t 0')

osCheck(pathCheck)