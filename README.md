# ATK PS2 Gamepad Adapter for SPIKE™/EV3
<img width="100%" alt="image" src="https://github.com/user-attachments/assets/27ee7de4-bf99-4cb7-9c81-cbe5325ed6b0" />

**PS2 Gamepad to LEGO® Sensor Interface Module — Technical Data Manual**

| Item | Content |
|---|---|
| Manufacturer | AntonTek |
| Document Version | 1.2 (2026-11-29) |
| Applicable Firmware | v1.0.3 (103) and above |
| Supported Platforms | LEGO® SPIKE™ Prime / Robot Inventor Hub, MINDSTORMS® EV3 |
| Supported Software | Pybricks (Python / Blocks), SPIKE™ App 3 (Python / Word Blocks) |

---

## 1. Overview

The ATK PS2 Gamepad Adapter converts PS2 compatible gamepad (Ex. PS2, MJ2, MJ5, Retro Fighters..) signals into LPF2 / LUMP format, allowing the Hub to directly read the dual analog sticks and 16 buttons. The module presents itself to the Hub as a SPIKE™ Color Sensor-compatible device.

## 2. Specifications

| Parameter | Specification |
|---|---|
| Stick Axes | LX, LY, RX, RY, range 0–100, center approx. 50 |
| Direction Definition | X axis left = 0; Y axis up = 0 |
| Buttons | 16, output as a 16-bit mask, pressed = 1 |
| Prerequisite | The gamepad must be in Analog mode |
| Voltage | 3.3V |
| Current | 30 - 100mA |
| Device Type ID / Signature | 61 / `0x5053` (`"PS"`) |
| Data Modes | Mode 9: `LX, LY, RX, RY, BT`; Mode 8: `FW, CONNECTED, —, SIGNATURE` |

### 2.1 Button Mask
The button mask (BT) is a single 16-bit integer in which each bit corresponds to one button. Bit 0 is the least significant bit (SELECT) and bit 15 is the most significant bit (SQUARE). A bit is 1 when its button is pressed and 0 when released.

| Button Pressed | Bit | Calculation | Mask Value (Decimal) | Mask Value (Hex) |
|---|---|---|---|---|
| SELECT | 0 | 2⁰ | 1 | `0x0001` |
| L3 | 1 | 2¹ | 2 | `0x0002` |
| R3 | 2 | 2² | 4 | `0x0004` |
| START | 3 | 2³ | 8 | `0x0008` |
| UP | 4 | 2⁴ | 16 | `0x0010` |
| RIGHT | 5 | 2⁵ | 32 | `0x0020` |
| DOWN | 6 | 2⁶ | 64 | `0x0040` |
| LEFT | 7 | 2⁷ | 128 | `0x0080` |
| L2 | 8 | 2⁸ | 256 | `0x0100` |
| R2 | 9 | 2⁹ | 512 | `0x0200` |
| L1 | 10 | 2¹⁰ | 1024 | `0x0400` |
| R1 | 11 | 2¹¹ | 2048 | `0x0800` |
| TRIANGLE | 12 | 2¹² | 4096 | `0x1000` |
| CIRCLE | 13 | 2¹³ | 8192 | `0x2000` |
| CROSS | 14 | 2¹⁴ | 16384 | `0x4000` |
| SQUARE | 15 | 2¹⁵ | 32768 | `0x8000` |

### 2.2 Multi-Button Combination Examples
Because every button occupies a distinct bit, the sums never collide — each bit in the result still uniquely identifies whether its button is pressed. This is exactly how a bitmask encodes multiple simultaneous key presses in a single number.

| Buttons Pressed | Calculation | Mask Value (Decimal) | Mask Value (Hex) |
|---|---|---|---|
| CROSS + CIRCLE | 16384 + 8192 | 24576 | `0x6000` |
| CROSS + SQUARE | 16384 + 32768 | 49152 | `0xC000` |
| UP + RIGHT + CROSS | 16 + 32 + 16384 | 16432 | `0x4030` |
| START + SELECT | 8 + 1 | 9 | `0x0009` |
| L1 + R1 | 1024 + 2048 | 3072 | `0x0C00` |
| L2 + R2 + L1 + R1 | 256 + 512 + 1024 + 2048 | 3840 | `0x0F00` |
| All four direction buttons (UP + RIGHT + DOWN + LEFT) | 16 + 32 + 64 + 128 | 240 | `0x00F0` |
| All four face buttons (TRIANGLE + CIRCLE + CROSS + SQUARE) | 4096 + 8192 + 16384 + 32768 | 61440 | `0xF000` |
| All 16 buttons pressed | Sum of 2⁰ to 2¹⁵ | 65535 | `0xFFFF` |

## 3. Included Files

| File | Description |
|---|---|
| `ATK_PS2_Lib.py` | Pybricks library |
| `ATK_PS2_Ex_Python.py` / `_Multitask.py` | Pybricks Python examples (standard / multitask) |
| `ATK_PS2_Ex_Block.py` / `_Multitask.py` | Pybricks Blocks examples (standard / multitask) |
| `ATK_PS2_SpikeApp_Block.llsp3` | SPIKE App 3 Word Blocks example |
| `ATK_PS2_SpikeApp_Python.llsp3` | SPIKE App 3 Python example |

---

# Part 1　Pybricks

## 4. Usage

1. Upload `ATK_PS2_Lib.py` in the Pybricks editor (the filename must not be changed).
2. Connect the module before running the program; the library automatically searches for the port when loaded.
3. **Multitask mode**: The library automatically detects the execution environment. Reading functions called inside `run_task()` must be preceded by `await`; objects must be created before `run_task()`. `button_names()` does not access the device and does not require `await`.

## 5. API Reference

### 5.1 Class `AtkPS2(port=None)`

When `port` is `None`, the port is searched automatically.

| Method | Return Value | Description |
|---|---|---|
| `read()` | `(LX, LY, RX, RY, BT)` | Read all data at once (recommended) |
| `pressed(btn)` | `bool` | `btn` can be the constant `CROSS` or the string `"cross"` |
| `buttons()` | `list[str]` | List the names of pressed buttons |
| `connected()` | `bool` | Whether the gamepad is connected (uses Mode 8; do not call in a loop) |
| `firmware()` | `int` | Firmware version code (uses Mode 8) |

The module function `button_names(bt)` converts a mask into a list of names. Button constants `SELECT`…`SQUARE` can be used directly for bit checks, e.g. `bt & CROSS`.

### 5.2 Blocks Functions

| Function | Description |
|---|---|
| `ps2_init()` | Initialization; must be called first |
| `ps2_lx()` / `ps2_ly()` / `ps2_rx()` / `ps2_ry()` | Stick values 0–100 |
| `ps2_buttons()` / `ps2_button_names()` | Button mask / list of names |
| `ps2_pressed(btn)` | Whether the specified button is pressed |
| `ps2_connected()` / `ps2_firmware()` | Connection status / firmware version |

`ps2_pins()` is a reserved function and is not currently supported.

## 6. Examples

**Python standard mode** (`ATK_PS2_Ex_Python.py`): ends when START is pressed.

```python
from ATK_PS2_Lib import *
from pybricks.tools import wait

pad = AtkPS2()
print("FW:", pad.firmware(), "connected:", pad.connected())

while not pad.pressed(START):
    lx, ly, rx, ry, bt = pad.read()
    print(lx, ly, rx, ry, button_names(bt))
    wait(100)
```

**Python multitask mode** (`ATK_PS2_Ex_Python_Multitask.py`)

```python
pad = AtkPS2()
data = (50, 50, 50, 50, 0)

async def pad_task():
    global data
    while True:
        data = await pad.read()
        await wait(10)

async def print_task():
    while True:
        print(data[:4], button_names(data[4]))
        await wait(100)

run_task(multitask(pad_task(), print_task()))
```

**Blocks examples** (`ATK_PS2_Ex_Block.py` / `_Multitask.py`): in standard mode, `ps2_lx` and `ps2_ly` are output every 100 ms after `ps2_init`; in multitask mode, `task_SensorRead` stores the readings in `d_lx` and `d_ly`, and `task_Print` outputs them.
<img width="100%" alt="image" src="https://github.com/user-attachments/assets/dfcee7f6-1c5d-4606-b703-8fd3126815eb" />

## 7. Direct Access (Without the Library)

Without importing the library, you can directly use `PUPDevice` (`LUMPDevice` on EV3) to read Mode 9. Indices 0–3 are the stick values; index 4 with `& 0xFFFF` gives the button mask.

```python
from pybricks.iodevices import PUPDevice
from pybricks.parameters import Port
from pybricks.tools import wait

CROSS = 0x4000
dev = PUPDevice(Port.A)

while True:
    v = dev.read(9)              # Inside a multitask: v = await dev.read(9)
    bt = v[4] & 0xFFFF
    print(v[0], v[1], v[2], v[3], "CROSS" if bt & CROSS else "")
    wait(100)
```

The port must be specified manually. `PUPDevice` must be created before `run_task()`.

## 8. Troubleshooting

| Error Message / Symptom | Solution |
|---|---|
| `No ATK PS2 adapter found` | Check the wiring; connect the module before running |
| `...not found at startup...` | Create the object or call `ps2_init()` before `run_task()` |
| `Call ps2_init() first` | Blocks programs must call `ps2_init()` first |
| Stick values fixed at approx. 50 | The gamepad is not connected or is not in Analog mode |

---

## Part 2　SPIKE App 3

## 9. Data Mapping

The module is recognized as a "Color Sensor"; no library installation is required.

| Data | Word Blocks | Python |
|---|---|---|
| LX | Color | `color_sensor.color(port.A)` |
| LY | Reflected Light | `color_sensor.reflection(port.A)` |
| RX | Raw Red Value ÷ 256, rounded down | `math.floor(color_sensor.rgbi(port.A)[0] / 256)` |
| RY | Remainder of Raw Red Value ÷ 256 | `color_sensor.rgbi(port.A)[0] % 256` |
| BTNS | Raw Green Value | `color_sensor.rgbi(port.A)[1]` |

The "Raw Color" block requires adding the **More Sensors** extension first. Word Blocks has no bitwise operations; you can use `floor(BTNS ÷ mask value) mod 2 = 1` to determine whether a button is pressed.

## 10. Examples

**Word Blocks** (`ATK_PS2_SpikeApp_Block.llsp3`)

<img width="100%" alt="image" src="https://github.com/user-attachments/assets/0e467d70-8280-4582-8c5d-5cf25d8c4095" />


**Python** (`ATK_PS2_SpikeApp_Python.llsp3`)

```python
from hub import port
import runloop
import math
import color_sensor

async def main():
    while True:
        LY = color_sensor.reflection(port.A)
        LX = color_sensor.color(port.A)
        RX = math.floor(color_sensor.rgbi(port.A)[0] / 256)
        RY = color_sensor.rgbi(port.A)[0] % 256
        BTNS = color_sensor.rgbi(port.A)[1]

        print("LX, LY, RX, RY, Buttons: ", LX, LY, RX, RY, BTNS, sep=" ")
        await runloop.sleep_ms(100)

runloop.run(main())
```

---

## Revision History

| Version | Date | Description |
|---|---|---|
| 1.0 | 2026-11-24 | Initial release |
| 1.1 | 2026-11-29 | Added "Direct Access" section |
| 1.2 | 2026-11-29 | Content streamlined |
