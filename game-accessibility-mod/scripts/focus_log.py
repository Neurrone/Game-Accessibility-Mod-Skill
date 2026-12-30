"""Writes a line each time another window gets the focus. It looks about 30 times a second and changes nothing. For checking that a
start or quit of the game leaves the focus where it was. Only for Windows. Needs only Python 3. Copy it into the mod as tools/focus_log.py.

    python tools/focus_log.py --game "Fell Seal" --until build/focus-stop --out test-output/focus.txt

Run it in the background from before the start or quit, and end it by making the --until file (or with --seconds) at least
15 seconds after it. Each change is a line with the time, as in Steam's logs. Titles are only written for Steam and the game
(--game is how the name of its program begins), as those of the user's other windows are private. Changes of Steam's windows (shown, hidden, minimised) are lines as well.
A change by the user is told apart by what switches windows: whether Alt, the Windows key or a mouse button was down in the
second before it. No other key is looked at.
"""
import argparse, ctypes, os, time
from ctypes import wintypes
from datetime import datetime

user, kernel = ctypes.WinDLL("user32"), ctypes.WinDLL("kernel32")
user.GetForegroundWindow.restype = wintypes.HWND
kernel.OpenProcess.restype = wintypes.HANDLE
user.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
user.GetWindowTextW.argtypes = user.GetClassNameW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
user.IsWindowVisible.argtypes = user.IsIconic.argtypes = [wintypes.HWND]
kernel.QueryFullProcessImageNameW.argtypes = [wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR, ctypes.POINTER(wintypes.DWORD)]
kernel.CloseHandle.argtypes = [wintypes.HANDLE]
EnumProc = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
names = {}
SWITCHES = {"Alt": [0x12], "Windows key": [0x5B, 0x5C], "mouse button": [1, 2]}


def process(window):
    pid = wintypes.DWORD()
    user.GetWindowThreadProcessId(window, ctypes.byref(pid))
    if pid.value not in names:
        handle, text, size = kernel.OpenProcess(0x1000, False, pid.value), ctypes.create_unicode_buffer(500), wintypes.DWORD(500)
        known = handle and kernel.QueryFullProcessImageNameW(handle, 0, text, ctypes.byref(size))
        if handle:
            kernel.CloseHandle(handle)
        names[pid.value] = os.path.basename(text.value) if known else "?"
    return names[pid.value], pid.value


def describe(window):
    if not window:
        return "no window"
    text = ctypes.create_unicode_buffer(300)
    user.GetClassNameW(window, text, 300)
    name, pid = process(window)
    kind = text.value
    title = ""
    if name.lower().startswith(("steam", args.game.lower())):
        user.GetWindowTextW(window, text, 300)
        title = f' "{text.value}"'
    return f"{name} {pid}, class {kind}{title}"


def steam_windows():
    found = set()

    def add(window, _):
        if user.IsWindowVisible(window) and process(window)[0].lower().startswith("steam"):
            found.add(describe(window) + (" minimised" if user.IsIconic(window) else ""))
        return True
    user.EnumWindows(EnumProc(add), 0)
    return found


parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("--game", required=True, help="how the name of the game's program begins")
parser.add_argument("--seconds", type=float, default=600, help="the longest time it runs")
parser.add_argument("--until", help="ends when this file exists, and deletes it")
parser.add_argument("--out", required=True)
args = parser.parse_args()
os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
start, last, steam, asked = time.monotonic(), None, None, 0
down = {}
with open(args.out, "a", encoding="utf-8", buffering=1) as out:
    def write(text):
        out.write(f"{datetime.now():%H:%M:%S.%f}"[:-3] + f"  {text}\n")
    write("begins")
    while time.monotonic() - start < args.seconds and not (args.until and os.path.exists(args.until)):
        window = describe(user.GetForegroundWindow())
        for name, keys in SWITCHES.items():
            if any(user.GetAsyncKeyState(key) & 0x8000 for key in keys):
                down[name] = time.monotonic()
        if window != last:
            by = [name for name, when in down.items() if time.monotonic() - when < 1]
            write(f"focus: {window}" + (", " + " and ".join(by) + " just before" if by else ", no key or click before" if last else ""))
            last = window
        if asked % 5 == 0:
            now = steam_windows()
            if now != steam:
                write("Steam's visible windows: " + ("; ".join(sorted(now)) or "none"))
                steam = now
        asked += 1
        time.sleep(0.03)
    write(f"ends, asked {asked} times")
if args.until and os.path.exists(args.until):
    os.remove(args.until)
