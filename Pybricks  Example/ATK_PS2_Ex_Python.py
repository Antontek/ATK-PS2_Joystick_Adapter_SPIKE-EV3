# Python Example for ATK PS2 Gamepad Adapter (Regular)
# Author : Anthony Hsu
# Date   : 2026.11.08
from ATK_PS2_Lib import *
from pybricks.tools import wait

pad = AtkPS2()   # auto search, or AtkPS2(Port.A)
print("FW:", pad.firmware(), "connected:", pad.connected())

while not pad.pressed(START):
    lx, ly, rx, ry, bt = pad.read()
    print(lx, ly, rx, ry, button_names(bt))
    wait(100)
