import os

while 1:

    wall = input("> ")
    cmd = f"swaybg -i {wall} &"
    
    os.system(cmd)

