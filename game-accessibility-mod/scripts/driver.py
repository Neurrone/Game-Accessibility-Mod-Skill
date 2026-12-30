"""Drives the running game through the mod's dev server: brings it into a state, moves the focus, presses keys, waits,
checks, and prints what was spoken. Needs only Python 3. Copy it into the mod as tools/driver.py, set PORT and GAME,
and adapt ALIASES, the waiting times and, if the mod answers in another form, the functions under "The mod's dev server".

    python tools/driver.py state:shop "focus:name=Long Sword" press:Enter gui
    python tools/driver.py --log test-output/shop.txt --file build/tmp/shop-cases.txt

Write many cases into one file, with one step on each line. This also avoids trouble with quotes in the shell.

Steps, done in order:
    press:Down            presses a key. Prints the control it was pressed on, what was spoken, and the focus if it moved
    press:Down*3          presses it three times
    text:abc              types abc
    focus:id=shop.buy     moves the focus directly to the control with exactly this id
    focus:name=Buy        the same for the control with exactly this name. If several have it, stops and lists their ids
    expect-focus:id=...   stops unless this control has the focus already. Also with name=
    expect-screen:id=...  stops unless this is the screen. Also with name=
    expect-text:Sold out  stops unless this text is anywhere on the screen, also as part of a longer one
    wait-ready            waits until the game is ready. Every state: step does this at its end
    wait-screen:id=...    waits for this screen. Also with name=
    wait-text:Sold out    waits for this text, as in expect-text
    wait-speech:Victory   waits until something with this text is spoken. What the step before said counts too
    wait-code:<condition> waits until this code gives true in the game
    state:shop gold=100   brings the game into a state of states.txt beside this script, here with a changed value
    gui                   prints the screen. After the first time only what changed; gui:full prints everything
    screenshot:path.png   saves a screenshot
    eval:<code>           runs code in the game. evalfile:<path> runs a file
    run:<command>         runs a program, such as the launch script
    #text                 begins a group of steps, and is its heading in the output

The wait- steps give up after 20 seconds and say what was missing. For something that takes longer: wait-text/60s:Victory.
Upper and lower case matter everywhere. A name is the label alone, without type, value or position.

If a step stops, the run goes on at the next "state:" step, as only that does not depend on what came before. So begin each
group with one. The end lists the groups that stopped or were left out, and the exit code is then 1.

states.txt has the states of this game. The lines under a name are steps as above, and may use other states. Values after
the name are defaults for {value}, and {instance} is the number from --instance. Each state ends with checks that fail if it is the wrong one:

    state load save=veterans
        eval:Dev.Load("{save}");
        wait-screen:id=town
    state shop save=veterans gold=5000
        state:load save={save}
        eval:Dev.SetGold({gold});
        focus:name=Trading Post
        press:Enter
        expect-screen:id=shop
        expect-text:{gold} G.P.

"(late)" is speech that came after the wait for the key before it. The last line gives the next cursor, the number of the
next spoken line: pass it to the next call as --speech-since, to also get what was spoken in between.

The dev server has these routes. Each runs on the game's thread and answers when it is done. Anything unknown or impossible
is an error with an HTTP status of 400 or more, and so is a command that is not done after 8 seconds:
    GET  /health          has a line "game: <GAME>". Read before anything else, so that no key goes to another game
    GET  /gui             {"screen": {"id", "name"}, "focus": id, "controls": [{"id", "name", "text", "stop", "region"}]}
                          with every control, also of a long list. text is what is spoken for it. No screen or focus: null
    GET  /ready           "ready", or what the game is still doing, such as "loading: map"
    GET  /speech?since=N  "cursor: <next>", then a line "<number>: <text>" for each thing spoken from N on
    GET  /screenshot      the path of the picture
    POST /key             the name of a key, or "text abc" for typing
    POST /focus           the id of a control. Says it like any other move
    POST /eval            code. Answers with its value
"""
import argparse, difflib, json, os, re, shutil, subprocess, sys, tempfile, time, urllib.error, urllib.request

PORT = None    # of the first instance of the game. The second has the next one, as in the launch script. Several games run at
               # the same time, so there is no default: choose one as onboarding.md says
GAME = ""      # the name that this mod's /health gives, such as "Fell Seal Access"
SERVER = ""    # set from --instance
INSTANCE = 1
ALIASES = {"Enter": "Return", "Up": "UpArrow", "Down": "DownArrow", "Left": "LeftArrow", "Right": "RightArrow",
           "Shift+Tab": "LeftShift+Tab", **{str(n): f"Alpha{n}" for n in range(10)}}  # Unity's names
SILENT = 0.6   # a key that has said nothing after this many seconds counts as silent
QUIET = 0.2    # speech is complete when nothing was added for this long
QUICK = {"Up", "Down", "Home", "End"}  # keys that only move and say one thing,
QUIET_QUICK = 0.05                     # so that less waiting is enough. Raise it if "(late)" appears
EVAL_FAILED = re.compile(r"error CS\d|exception|^(=> )?\[", re.I)  # an answer of /eval that stops the group
WAIT = 20      # seconds that the wait- steps wait, if the step does not say it
STARTING = 90  # seconds that they wait for a game that does not answer yet
LIMIT = 28000  # characters printed if there is a log. Claude Code cuts off longer output
STATES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "states.txt")
PLAIN = {"gui", "wait-ready"}  # steps without a value
STEPS = {"press", "text", "focus", "expect-focus", "expect-screen", "expect-text", "wait-screen", "wait-text", "wait-speech",
         "wait-code", "state", "gui", "screenshot", "eval", "evalfile", "run"}


class Stopped(Exception):
    pass


class NoAnswer(Stopped):
    """The game is not running, or still starting."""


def stop(message):
    raise Stopped(message)


# The mod's dev server

checked = False  # whether the server is that of this game


def check_game():
    global checked
    try:
        answer = call("/health")
    except NoAnswer:
        raise
    except Stopped as e:
        answer = str(e)
    if f"game: {GAME}" not in answer.splitlines():
        sys.exit(f'WRONG GAME: {SERVER}/health does not say "game: {GAME}". No key or command was sent to it. It answered: {answer[:200]}')
    checked = True


def call(route, body=None):
    global checked
    if route != "/health" and (body is not None or not checked):  # each time before something is sent, as another game may
        check_game()                                              # have taken the port meanwhile
    data = None if body is None else body.encode("utf-8")
    try:
        with urllib.request.urlopen(urllib.request.Request(SERVER + route, data=data), timeout=40) as reply:
            return reply.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        stop(f"{route} failed: {e.code} {e.read().decode('utf-8', 'replace').strip()}")
    except OSError as e:
        checked = False  # another game may answer next
        raise NoAnswer(f"no answer from {SERVER}{route}: {e}")


def press(key):
    answer = call("/key", ALIASES.get(key, key))
    if re.search(r"unknown|error", answer, re.I):
        stop(f"{key} was not pressed: {answer.strip()}")


def speech_since(start):
    """The next cursor and the new lines."""
    head, _, lines = call(f"/speech?since={start}").partition("\n")
    after = int(head.split()[1])
    if after < start:  # the game was started again and counts from 0
        return speech_since(0)
    return after, [re.sub(r"^\d+: ", "", line) for line in lines.splitlines() if line.strip()]


def read_gui():
    answer = call("/gui")
    try:
        found = json.loads(answer)
        found["screen"], found["controls"], found["focus"]
        return found
    except (ValueError, KeyError, TypeError):
        stop(f"/gui does not answer in the form that the first lines of this script describe: {answer[:200]}")


def ready():
    return call("/ready").strip()


# Output

log = None
cursor = 0
printed = 0
recent = []    # what the last step said
shown = None   # the lines that the last gui step printed
hidden = None  # output of a state, printed only if it was not reached


def show(text, always=False):
    global printed
    if log is None or always or printed + len(text) < LIMIT:
        print(text, flush=True)
        printed += len(text) + 1
    elif printed < LIMIT:
        print(f"OUTPUT TOO LONG: the rest is only in {log.name}", flush=True)
        printed = LIMIT


def out(text, always=False):
    if hidden is not None:
        hidden.append(text)
    else:
        show(text, always)
    if log:
        log.write(text + "\n")
        log.flush()


def spoken(said):
    return "spoken: " + (" | ".join(f'"{line}"' for line in said) or "(nothing)")


def listen(wanted=None, seconds=SILENT, quiet=QUIET):
    global cursor
    said, start, last = [], time.monotonic(), None
    while True:
        cursor, lines = speech_since(cursor)
        now = time.monotonic()
        if lines:
            said += lines
            last = now
        found = wanted is None or any(wanted in line for line in said)
        if last and found and now - last >= quiet:
            return said, True
        if now - start >= seconds and not (last and now - last < quiet):
            return said, wanted is None
        time.sleep(0.02)


def late():
    """Prints what was still spoken after the last wait, so that it is not taken for the answer to the next key."""
    global cursor, recent
    cursor, lines = speech_since(cursor)
    if lines:
        recent = lines
        out("(late) " + spoken(lines))


def quietly(action):
    """Prints what the action says only if it stops. The log has it in any case."""
    global hidden
    outer, hidden = hidden, []
    try:
        action()
        kept = [text for text in hidden if text.startswith("(")]
    except Exception:
        kept = hidden
        raise
    finally:
        hidden = outer
        for text in kept:
            show(text) if hidden is None else hidden.append(text)


# Controls and screens

def label(thing):
    return f'"{thing["name"]}" [{thing["id"]}]' if thing else "(none)"


def focused(gui):
    return next((c for c in gui["controls"] if c["id"] == gui["focus"]), None)


def selector(value):
    kind, _, wanted = value.partition("=")
    if kind not in ("id", "name") or not wanted:
        stop(f'say how to find it, as "id={value}" or "name={value}"')
    return kind, wanted


def is_it(thing, value):
    kind, wanted = selector(value)
    return bool(thing) and thing[kind] == wanted


def find(gui, value):
    kind, wanted = selector(value)
    found = [c for c in gui["controls"] if c[kind] == wanted]
    if len(found) == 1:
        return found[0]
    if found:
        stop(f"{len(found)} controls have this {kind}: " + ", ".join(f'{label(c)} in {c.get("stop")}' for c in found[:20]))
    close = set(difflib.get_close_matches(wanted, [str(c[kind]) for c in gui["controls"]], 8, 0.5))
    similar = [label(c) for c in gui["controls"] if c[kind] in close or wanted.lower() in str(c[kind]).lower()][:8]
    stop(f"no control has this {kind}. " + (f"Similar: {', '.join(similar)}" if similar else "None is similar")
         + f". The screen is {label(gui['screen'])}")


def has_text(gui, wanted):
    texts = [gui["screen"]["name"]] if gui["screen"] else []
    for c in gui["controls"]:
        texts += [c["name"], c.get("text"), c.get("region")]
    return any(wanted in text for text in texts if text)


def lines_of(gui):
    lines, stop_, region = [f"screen: {label(gui['screen'])}"], None, None
    for c in gui["controls"]:
        if c.get("stop") != stop_:
            stop_, region = c.get("stop"), None
            lines.append(f"-- stop: {stop_}")
        if c.get("region") != region:
            region = c.get("region")
            lines.append(f"   -- region: {region}" if region else "   -- end of the region")
        text = c.get("text") or ""
        text = text if (c["name"] or "") in text else f'{text} (name: {c["name"]})'
        lines.append(f"  {text}  [{c['id']}]")
    return lines


def print_gui(full):
    global shown
    gui = read_gui()
    new, focus = lines_of(gui), "focus: " + label(focused(gui))
    if full or shown is None or difflib.SequenceMatcher(None, shown, new, False).ratio() < 0.4:
        out("\n".join(new + [focus]))
    elif shown == new:
        out("gui as before, " + focus)
    else:
        text = []
        for kind, a, b, c, d in difflib.SequenceMatcher(None, shown, new, False).get_opcodes():
            if kind == "equal":
                text.append(f"  ({d - c} lines as before)")
            else:
                text += ["gone: " + line.strip() for line in shown[a:b]] + ["new:  " + line.strip() for line in new[c:d]]
        out("\n".join(text + [focus]))
    shown = new


# Steps

def press_and_report(key, times):
    global recent
    before = focused(read_gui())
    out(f"press:{key} on {label(before)}")
    for _ in range(times):
        press(key)
        recent = listen(quiet=QUIET_QUICK if key in QUICK else QUIET)[0]
        out("  " + spoken(recent))
        after = focused(read_gui())
        if (after and after["id"]) != (before and before["id"]):
            out(f"  focus now: {label(after)}")
        before = after


def go_to(value):
    global recent
    gui = read_gui()
    control = find(gui, value)
    if control["id"] == gui["focus"]:
        out(f"focus:{value} has the focus already")
        return
    call("/focus", control["id"])
    recent = listen()[0]
    now = focused(read_gui())
    if not now or now["id"] != control["id"]:
        stop(f"the focus is on {label(now)} instead, {spoken(recent)}")
    out(f"focus:{value} {spoken(recent)}")


def wait(step, reached, seconds):
    """Waits until reached() gives None. Otherwise it gives what is missing."""
    start = answered = time.monotonic()
    while True:
        try:
            missing = reached()
            if missing is None:
                return
        except NoAnswer:  # the game is still starting: the seconds count from its first answer
            answered = time.monotonic()
            if answered - start > STARTING:
                stop(f"the game did not answer within {STARTING} s")
        if time.monotonic() - answered >= seconds:
            break
        time.sleep(0.1)
    if step != "wait-ready":
        try:
            print_gui(True)
            out(f"the game: {ready()}")
        except Stopped as e:
            out(str(e))
    stop(f"not reached within {seconds} s: {missing}")


def not_ready():
    answer = ready()
    return None if answer == "ready" else answer or "no reason given"


def not_true(code):
    answer = call("/eval", code).strip()
    value = re.sub(r"^=> ", "", answer).lower()
    if value not in ("true", "false"):
        stop(f"the code gave neither true nor false: {answer}")
    return None if value == "true" else "the condition is still false"


def not_on_screen(value):
    screen = read_gui()["screen"]
    return None if is_it(screen, value) else f"the screen is {label(screen)}"


def split(step):
    """The name of a step, its value and its seconds, or an error."""
    name, colon, value = step.partition(":")
    seconds = WAIT
    if timed := re.fullmatch(r"(wait-[a-z]+)/(\d+)s", name):
        name, seconds = timed[1], int(timed[2])
    if name not in STEPS | PLAIN:
        stop(f'there is no step "{name}", see --help')
    if name == "gui" and value not in ("", "full") or name == "wait-ready" and colon:
        stop(f'"{name}" does not take "{value}"')
    if not value and name not in PLAIN:
        stop(f'"{name}:" needs a value')
    if name in ("focus", "expect-focus", "expect-screen", "wait-screen"):
        selector(value)
    return name, value, seconds


def states():
    found, name = {}, None
    if not os.path.exists(STATES):
        stop(f"there is no {STATES}")
    with open(STATES, encoding="utf-8") as f:
        for line in f.read().splitlines():
            if not line.strip() or line.strip().startswith("#"):
                continue
            if not line[0].isspace():
                kind, name, *values = line.split()
                if kind != "state":
                    stop(f'states.txt: "{line}" should begin with "state", or be indented')
                found[name] = dict(v.split("=", 1) for v in values), []
            else:
                found[name][1].append(line.strip())
    return found


def go_to_state(value, inside=()):
    name, *given = value.split()
    known = states()
    if name not in known or name in inside:
        stop(f'state {name} is not in states.txt, or uses itself. There are: {", ".join(known)}')
    values, steps = known[name]
    given = dict(v.partition("=")[::2] for v in given)
    if wrong := [v for v in given if v not in values]:
        stop(f'state {name} has no value {", ".join(wrong)}. It has: {", ".join(values) or "none"}')
    values = {**values, **given, "instance": str(INSTANCE)}
    for step in steps:
        for key, v in values.items():
            step = step.replace("{" + key + "}", v)
        if step.startswith("state:"):
            go_to_state(step[6:], (*inside, name))
        else:
            try:
                run(step)
            except NoAnswer:
                raise
            except Stopped as e:
                stop(f"{step} in state {name}: {e}")
    try:
        ready()
    except NoAnswer:
        pass
    except Stopped:
        out("(the mod has no /ready: it is not known whether the game is ready)")
        return
    wait("wait-ready", not_ready, WAIT)


def run(step):
    global recent
    name, value, seconds = split(step)
    if name not in ("wait-ready", "wait-screen", "wait-text", "wait-speech", "wait-code", "run", "state"):
        late()
    if name == "press":
        many = re.fullmatch(r"(.+)\*(\d+)", value)
        press_and_report(*((many[1], int(many[2])) if many else (value, 1)))
    elif name == "text":
        press("text " + value)
        recent = listen()[0]
        out(f"{step} {spoken(recent)}")
    elif name == "focus":
        go_to(value)
    elif name == "expect-focus":
        now = focused(read_gui())
        if not is_it(now, value):
            stop(f"the focus is on {label(now)}")
        out(f"{step} is right")
    elif name == "expect-screen":
        if missing := not_on_screen(value):
            stop(missing)
        out(f"{step} is right")
    elif name == "expect-text":
        gui = read_gui()
        if not has_text(gui, value):
            stop(f"this text is not on the screen {label(gui['screen'])}")
        out(f"{step} is there")
    elif name == "wait-speech":
        if any(value in line for line in recent):
            out(f"{step} was spoken by the step before")
            return
        recent, found = listen(value, seconds)
        out(f"{step} {spoken(recent)}")
        if not found:
            print_gui(True)
            stop(f"not spoken within {seconds} s")
    elif name.startswith("wait-"):
        wait(name, {"wait-ready": not_ready,
                    "wait-screen": lambda: not_on_screen(value),
                    "wait-text": lambda: None if has_text(read_gui(), value) else "this text is not on the screen",
                    "wait-code": lambda: not_true(value)}[name], seconds)
        out(f"{step} reached")
    elif name == "state":
        quietly(lambda: go_to_state(value))
        gui = read_gui()
        out(f"{step} reached, screen: {label(gui['screen'])}, focus: {label(focused(gui))}")
    elif name == "gui":
        print_gui(value == "full")
    elif name == "screenshot":
        os.makedirs(os.path.dirname(os.path.abspath(value)), exist_ok=True)
        shutil.copy(call("/screenshot").strip(), value)
        out(f"{step} saved")
    elif name in ("eval", "evalfile"):
        if name == "evalfile":
            with open(value, encoding="utf-8") as f:
                value = f.read()
        answer = call("/eval", value).strip()
        out(f"{name} => {answer}")
        if EVAL_FAILED.search(answer):
            stop("the code failed")
        recent = listen()[0]
        if recent:
            out("  " + spoken(recent))
    elif name == "run":
        with tempfile.TemporaryFile() as f:  # a pipe would wait until the started game closes as well
            done = subprocess.run(value, shell=True, stdin=subprocess.DEVNULL, stdout=f, stderr=f, timeout=200)
            f.seek(0)
            said = f.read().decode("utf-8", "replace").strip()
        out(f"{step} => {said[-600:]}")
        if done.returncode:
            stop(f"it ended with exit code {done.returncode}")


def main():
    global SERVER, INSTANCE, log
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--instance", type=int, default=1, metavar="N", help="which copy of the game, as in the launch script")
    parser.add_argument("--log", help="also adds the output to this file. Use another one for each instance")
    parser.add_argument("--speech-since", type=int, metavar="CURSOR", help="first prints what was spoken from this cursor on")
    parser.add_argument("--file", help="a file with one step on each line")
    parser.add_argument("steps", nargs="*")
    args = parser.parse_args()
    if not PORT or not GAME:
        parser.exit(2, "NOTHING WAS DONE: set PORT and GAME for this game at the top of driver.py\n")
    if args.instance < 1:
        parser.error("--instance begins with 1")
    SERVER = f"http://127.0.0.1:{PORT + args.instance - 1}"
    INSTANCE = args.instance
    sys.stdout.reconfigure(encoding="utf-8")
    steps = args.steps
    if args.file:
        with open(args.file, encoding="utf-8") as f:
            steps = [line.strip() for line in f if line.strip()] + steps
    if not steps:
        parser.error("no steps")
    wrong = []
    for step in steps:
        try:
            step.startswith("#") or split(step)
        except Stopped as e:
            wrong.append(f"{step}: {e}")
    if wrong:
        parser.exit(2, "NOTHING WAS DONE, as these steps are wrong:\n" + "\n".join(wrong) + "\n")
    if args.log:
        os.makedirs(os.path.dirname(os.path.abspath(args.log)), exist_ok=True)
        log = open(args.log, "a", encoding="utf-8")
    out(f"game: instance {args.instance}, {SERVER}")
    sys.exit(run_all(steps, args.speech_since))


def run_all(steps, since):
    global cursor
    group, bad, left, skipping, groups = "(start)", [], [], False, 0
    try:
        cursor, before = speech_since(since or 0)
        if since is not None and before:
            out("(before) " + spoken(before))
    except NoAnswer as e:
        first = next((step for step in steps if not step.startswith("#")), "")
        if not first.startswith(("state:", "run:", "wait-")):
            out(f"STOPPED: {e}", always=True)
            return 1
    for n, step in enumerate(steps):
        if step.startswith("#"):
            group, groups = step, groups + 1
            if skipping and not (n + 1 < len(steps) and steps[n + 1].startswith("state:")):
                left.append(step)
                continue
        if skipping and not step.startswith(("#", "state:")):
            continue
        skipping = False
        if step.startswith("#"):
            out(step)
            continue
        try:
            if step.startswith("state:") and n:
                try:
                    said = listen(seconds=SILENT - QUIET)[0]  # not to be taken for speech of the state
                    if said:
                        out("(late) " + spoken(said))
                except NoAnswer:
                    pass  # a state may start the game
            run(step)
        except (Stopped, subprocess.TimeoutExpired, OSError) as e:
            out(f"STOPPED at {step}: {e}", always=True)
            bad.append(f"{group}, at {step}")
            skipping = True
    if bad:
        out(f"STOPPED in: {'; '.join(bad)}", always=True)
    if left:
        out(f"NOT RUN, as they did not begin with a state: {'; '.join(left)}", always=True)
    try:
        late()
    except Stopped:
        pass
    out(f"{groups} groups. next cursor: {cursor}", always=True)
    return 1 if bad else 0


if __name__ == "__main__":
    main()
