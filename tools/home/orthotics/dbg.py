import sys
import sim,numpy as np
s=open('sim.py').read()
for st in (1,16):
    src=s.replace("settle=70",f"settle={st}").split("if __name__")[0];g={'__name__':'q'};exec(compile(src,'q','exec'),g);g['run']('T',0,f'clothT.npy')
    import subprocess;subprocess.run(['python3','look.py','T','0'],stdout=-3);import shutil;shutil.copy('k.png',f'd{st}.png')
