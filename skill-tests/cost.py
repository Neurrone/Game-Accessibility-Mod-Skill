"""Prints what subagents have cost so far, or watches one and ends when it reaches a limit.

    python -I cost.py <folder with the agent-<id>.jsonl files> <agent id> ...
    python -I cost.py --limit 7.5 <folder> <agent id>      run it in the background: its end is the signal

With --limit it also ends when the transcript has not grown for 7 minutes, or after 55 minutes.
Prices are in dollars per million tokens, for Opus 5.6: change them for another model.
"""
import glob, json, os, sys, time

INPUT, WRITE_5_MIN, WRITE_1_H, READ, OUTPUT = 4, 5, 8, 0.2, 20


def cost(path):
    usage = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            try:
                d = json.loads(line)
            except ValueError:
                continue  # the last line is still being written
            if d.get("type") == "assistant" and d["message"].get("usage"):
                usage[d["message"]["id"]] = d["message"]["usage"]
    total = 0
    for u in usage.values():
        hour = (u.get("cache_creation") or {}).get("ephemeral_1h_input_tokens", 0)
        total += (u["input_tokens"] * INPUT + (u.get("cache_creation_input_tokens", 0) - hour) * WRITE_5_MIN + hour * WRITE_1_H
                  + u.get("cache_read_input_tokens", 0) * READ + u["output_tokens"] * OUTPUT)
    return total / 1e6


args = sys.argv[1:]
limit = float(args[1]) if args[:1] == ["--limit"] else None
args = args[2:] if limit else args
if len(args) < 2:
    sys.exit(__doc__)
files = [(glob.glob(os.path.join(args[0], "**", f"agent-{i}.jsonl"), recursive=True) or sys.exit(f"no transcript of {i}"))[0] for i in args[1:]]
start = time.time()
while limit:
    now = sum(map(cost, files))
    if now >= limit or time.time() - max(map(os.path.getmtime, files)) > 420 or time.time() - start > 3300:
        print("LIMIT REACHED" if now >= limit else "stopped watching")
        break
    time.sleep(15)
for i, path in zip(args[1:], files):
    print(i, f"${cost(path):.2f}")
print("total", f"${sum(map(cost, files)):.2f}")
