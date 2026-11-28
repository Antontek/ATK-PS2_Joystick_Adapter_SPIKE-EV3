# ATK PS2 Gamepad Adapter library for Pybricks (EV3 / SPIKE)
# Author : Anthony Hsu
# Date   : 2026.11.08, firmware >= 103
#
# Multitask: detected automatically. Inside run_task(), every read function
# returns an awaitable, so use `await`. Outside, it returns the value directly.

# !! Upload this file into your Pybricks editor !!

try:
    from pybricks.iodevices import PUPDevice as _LUMP
except ImportError:
    from pybricks.iodevices import LUMPDevice as _LUMP   # EV3
from pybricks.parameters import Port

# Buttons (pressed = 1)
SELECT, L3, R3, START = 0x0001, 0x0002, 0x0004, 0x0008
UP, RIGHT, DOWN, LEFT = 0x0010, 0x0020, 0x0040, 0x0080
L2, R2, L1, R1 = 0x0100, 0x0200, 0x0400, 0x0800
TRIANGLE, CIRCLE, CROSS, SQUARE = 0x1000, 0x2000, 0x4000, 0x8000

_NAMES = ("SELECT", "L3", "R3", "START", "UP", "RIGHT", "DOWN", "LEFT",
          "L2", "R2", "L1", "R1", "TRIANGLE", "CIRCLE", "CROSS", "SQUARE")

_SIGNATURE = 0x5053   # "PS"

_ALL_PORTS = []
for _p in ('A', 'B', 'C', 'D', 'E', 'F', 'S1', 'S2', 'S3', 'S4'):
    try:
        _ALL_PORTS.append(getattr(Port, _p))
    except AttributeError:
        pass


def button_names(bt):
    """
    Convert a button bitmask to the names of the pressed buttons.

    Args:
        bt: Button bitmask, e.g. the 5th value returned by read().

    Returns:
        List of names, e.g. ['UP', 'CROSS']. Empty list if nothing is pressed.

    Note:
        Pure conversion, no device access. Never use `await` with it.
    """
    return [n for i, n in enumerate(_NAMES) if bt & (1 << i)]


def _btn(b):
    # Accept a constant (CROSS) or a name ("CROSS")
    return 1 << _NAMES.index(b.upper()) if isinstance(b, str) else b



_ERR_ASYNC = ("ATK PS2 adapter not found at startup. Connect it before running "
              "the program, or create AtkPS2() before run_task().")


def _is_ps2(dev):
    """True / False, or None if it can't be verified (inside run_task())."""
    try:
        if dev.info().get('id') != 61:
            return False
        v = dev.read(8)
        if not isinstance(v, tuple):
            return None   # can't read the signature synchronously
        return (v[3] & 0xFFFF) == _SIGNATURE
    except Exception:
        return False


def _find(port=None):
    unverified = False
    for p in ([port] if port is not None else _ALL_PORTS):
        try:
            dev = _LUMP(p)
        except Exception:
            continue
        ok = _is_ps2(dev)
        if ok:
            return dev
        if ok is None:
            unverified = True
    if unverified:
        # A real SPIKE Color Sensor has the same type ID: refuse to guess
        raise RuntimeError(_ERR_ASYNC)
    raise RuntimeError("No ATK PS2 adapter found")


# Scan at import time (for Blockly, before run_task)
try:
    _scanned = _find()
except Exception:
    _scanned = None


async def _await(r, fn):
    return fn(await r)


class AtkPS2:
    def __init__(self, port=None, multitask=False):
        """
        Initialize the ATK PS2 Gamepad Adapter.

        Args:
            port: Target port, e.g. Port.A or Port.S1. None for auto-search.
            multitask: Kept for compatibility. Multitask is detected
                automatically; inside run_task() use `await` on every read.
        """
        if port is None and _scanned is not None:
            self._dev = _scanned
        else:
            self._dev = _find(port)

    def _get(self, mode, fn):
        r = self._dev.read(mode)
        if isinstance(r, tuple):
            return fn(r)          # normal program: value
        return _await(r, fn)      # inside run_task(): awaitable

    def read(self):
        """
        Read joysticks and buttons in a single transaction.

        Returns:
            Tuple (LX, LY, RX, RY, BT).
            LX, LY, RX, RY: 0..100, center ~50, up / left = 0.
            BT: button bitmask (pressed = 1), see button_names().

        Note:
            In multitask: data = await pad.read()
        """
        return self._get(9, lambda v: (v[0], v[1], v[2], v[3], v[4] & 0xFFFF))

    def pressed(self, btn):
        """
        Check whether a button is pressed.

        Args:
            btn: Button constant (CROSS) or name ("CROSS", case-insensitive).

        Returns:
            True if pressed.

        Note:
            In multitask: await pad.pressed(CROSS)
        """
        m = _btn(btn)
        return self._get(9, lambda v: bool(v[4] & m))

    def buttons(self):
        """
        Read the names of all pressed buttons (supports multiple at once).

        Returns:
            List of names, e.g. ['L1', 'CROSS']. Empty list if nothing is pressed.

        Note:
            In multitask: await pad.buttons()
        """
        return self._get(9, lambda v: button_names(v[4] & 0xFFFF))

    # def pins(self):
        # """
        # Read the 4 input pins (STM32 board only; other boards return 0).

        # Returns:
            # Tuple (PA3, PA2, PA12, PA11). ADC pin 0..100, digital pin 0 or 1.

        # Note:
            # In multitask: await pad.pins()
        # """
        # return self._get(9, lambda v: ((v[5] >> 8) & 0xFF, v[5] & 0xFF, (v[6] >> 8) & 0xFF, v[6] & 0xFF))

    def connected(self):
        """
        Check whether a gamepad is connected to the adapter.

        Returns:
            True if a gamepad is connected and in analog mode.

        Note:
            Switches the sensor to mode 8. Don't call it every loop.
            In multitask: await pad.connected()
        """
        return self._get(8, lambda v: bool(v[1]))

    def firmware(self):
        """
        Read the adapter firmware version.

        Returns:
            Integer, e.g. 103 for v1.0.3.

        Note:
            Switches the sensor to mode 8. Don't call it every loop.
            In multitask: await pad.firmware()
        """
        return self._get(8, lambda v: v[0])


# ---------- Flat functions for Blockly ----------
# Every function below can be used with or without `await`:
# inside run_task() it returns an awaitable, otherwise the value.

_pad = None


async def _noop():
    pass


def ps2_init(multitask=False):
    global _pad
    _pad = AtkPS2()
    return _noop()


def _p():
    if _pad is None:
        raise RuntimeError("Call ps2_init() first")
    return _pad


def ps2_lx():
    return _p()._get(9, lambda v: v[0])


def ps2_ly():
    return _p()._get(9, lambda v: v[1])


def ps2_rx():
    return _p()._get(9, lambda v: v[2])


def ps2_ry():
    return _p()._get(9, lambda v: v[3])


def ps2_buttons():
    return _p()._get(9, lambda v: v[4] & 0xFFFF)


def ps2_button_names():
    return _p().buttons()


def ps2_pressed(btn):
    return _p().pressed(btn)


def ps2_connected():
    return _p().connected()


def ps2_firmware():
    return _p().firmware()


def ps2_pins():
    return _p().pins()