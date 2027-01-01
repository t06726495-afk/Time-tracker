import sys,subprocess,os
os.chdir(sys.argv[1]); print(subprocess.run([sys.executable,'../rec.py']+sys.argv[2:],capture_output=True,text=True).stdout[:400])
