# Python Example for ATK PS2 Gamepad Adapter (Multitask)
# Author : Anthony Hsu
# Date   : 2026.11.08
from ATK_PS2_Lib import *
from pybricks.tools import wait, multitask, run_task

pad = AtkPS2()   # inside run_task(), await every read
data = (50, 50, 50, 50, 0)

async def pad_task():
    global data
    while True:
        data = await pad.read()
        await wait(10)

async def print_task():
    while True:
        lx, ly, rx, ry, bt = data
        print(lx, ly, rx, ry, button_names(bt))
        await wait(100)

run_task(multitask(pad_task(), print_task()))
