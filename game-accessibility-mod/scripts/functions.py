"""Lists the functions of a code file, or prints only the ones that you name, so that a large file need not be read
whole. Copy it into the mod as tools/functions.py. For C#, Java and other languages with braces, Python and GDScript.

    python tools/functions.py Shop.cs                     every function with its lines and length
    python tools/functions.py Shop.cs Buy Sell            these functions; Shop* takes all that begin with it
    python tools/functions.py Shop.cs "Draw/case 131"     only this case of Draw. Any other text: the lines around it
    python tools/functions.py Shop.cs Draw/1204-1260      only these lines
    python tools/functions.py decompiled "find:ShopYes"   each line with this text in a file or folder, and its function

Of a function over 250 lines, an outline of its parts with their lines is printed; Name/ prints it whole.
"""
import bisect, fnmatch, os, re, sys

LONG, PART, AROUND, LIMIT = 250, 60, 12, 28000  # output over 30,000 characters is cut off by Claude Code
KINDS = ('.cs', '.java', '.kt', '.js', '.ts', '.cpp', '.h', '.hx', '.py', '.gd')
NOT_NAMES = set('if for foreach while switch catch else do try return'.split())
TYPES = re.compile(r'\b(class|struct|interface|enum|record|namespace)\b')
HIDE = re.compile(r'//[^\n]*|/\*.*?\*/|@"(?:[^"]|"")*"|"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])+\'', re.S)
CALL = re.compile(r'([\w~]+)\s*(?:<[^<>()]*>)?\s*\((?:[^()]|\([^()]*\))*\)\s*(?::\s*(?:base|this)\s*\(.*\)|(?:where|throws|const|override|noexcept)\b.*|:[^()]*)?$', re.S)
MEMBER = re.compile(r'[\w>\]?]\s+(\w+)$')


def braces(text):
    code = HIDE.sub(lambda m: re.sub(r'[^\n]', ' ', m.group()), text)
    found, depth, body, start = [], 0, None, 0  # body: the depth outside the function that is being read
    for m in re.finditer(r'[{};]|=>', code):
        c, at = m.group(), m.start()
        if c == '{':
            if body is None:
                head = re.sub(r'^(?:\s*\[[^\[\]]*\])+', '', code[start:at]).strip()
                call = CALL.search(head)
                name = call.group(1) if call else None
                member = MEMBER.search(head)
                if '=' in re.sub(r'\([^()]*\)', '', head) and not (call and 'operator' in head): name = ''  # a value, not a function
                elif not name and member and not TYPES.search(re.sub(r'\(.*', '', head, flags=re.S)): name = member.group(1)
                if name is not None and name not in NOT_NAMES: body, first, title = depth, begin(code, start), name
            depth += 1
        elif c == '}':
            depth -= 1
            if body == depth:
                if title: found.append((title, line(code, first), line(code, at)))
                body = None
            start = m.end()
        elif c == ';':
            if body == -1: found.append((title, line(code, first), line(code, at))); body = None
            start = m.end()
        elif body is None:  # => of a member written as one expression
            head = code[start:at].strip()
            call, member = CALL.search(head), MEMBER.search(head)
            if '=' not in re.sub(r'\([^()]*\)', '', head) and (call or member) and not TYPES.search(re.sub(r'\(.*', '', head, flags=re.S)):
                body, first, title = -1, begin(code, start), (call or member).group(1)
        if c == '{' and body is None: start = m.end()  # a type: go on inside
    return found


def begin(code, at):
    m = re.compile(r'\S').search(code, at)
    return m.start() if m else at


LINES = {}


def line(code, at):
    if LINES.get('code') is not code: LINES.update(code=code, at=[m.start() for m in re.finditer('\n', code)])
    return bisect.bisect_left(LINES['at'], at) + 1


def indented(text):
    rows, found = text.split('\n'), []
    for i, row in enumerate(rows):
        m = re.match(r'(\s*)(?:static\s+|async\s+)*(?:def|func)\s+(\w+)', row)
        if not m: continue
        end = i
        for j in range(i + 1, len(rows)):
            if rows[j].strip() and len(rows[j]) - len(rows[j].lstrip()) <= len(m.group(1)) and not rows[j].lstrip().startswith((')', '#')): break
            if rows[j].strip(): end = j
        found.append((m.group(2), i + 1, end + 1))
    return found


def read(path):
    with open(path, encoding='utf-8-sig', errors='replace') as f: text = f.read()
    return text.split('\n'), (indented if path.endswith(('.py', '.gd')) else braces)(text)


def indent(row): return len(row.expandtabs(4)) - len(row.expandtabs(4).lstrip())


def outline(rows, a, b, depth=0):
    """The parts of the lines a to b that contain others, and the parts of those that are long."""
    lines = [n for n in range(a, b + 1) if rows[n - 1].strip() and rows[n - 1].strip() not in ('{', '}', '};', ');')]
    if not lines: return []
    level, found = min(indent(rows[n - 1]) for n in lines), []
    heads = [n for n in lines if indent(rows[n - 1]) == level]
    for n, after in zip(heads, heads[1:] + [b + 1]):
        end = max((m for m in range(n, after) if rows[m - 1].strip()), default=n)
        if end - n < 2: continue  # a plain statement
        found.append(f'{"  " * depth}{n}-{end} ({end - n + 1}) {rows[n - 1].strip()[:110]}')
        if end - n >= PART and depth < 5: found += outline(rows, n + 1, end, depth + 1)
    return found


def case(rows, a, b, word):
    """The lines of the cases that begin with this text, each up to the next case."""
    labels = [n for n in range(a, b + 1) if re.match(r'\s*(case\b.*|default\s*):', rows[n - 1])]
    near = set()
    for n in labels:
        if not re.match(re.escape(word) + r'(?!\w)', rows[n - 1].strip()): continue
        end = next((m for m in labels if m > n and indent(rows[m - 1]) <= indent(rows[n - 1]) and any(
            rows[k - 1].strip() and k not in labels for k in range(n + 1, m))), None)
        if end is None: end = next((m for m in range(n + 1, b + 1) if rows[m - 1].strip() and indent(rows[m - 1]) < indent(rows[n - 1])), b + 1)
        near |= set(range(n, end))
    return sorted(near)


def show(rows, a, b): return [f'{n}\t{rows[n - 1]}' for n in range(a, b + 1)]


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) < 2: sys.exit(__doc__)
    path, wanted, out = sys.argv[1], sys.argv[2:], []
    if not os.path.exists(path): sys.exit(f'No such file: {path}')
    if any(w.startswith('find:') for w in wanted):
        files = [path] if os.path.isfile(path) else sorted(os.path.join(d, f) for d, _, fs in os.walk(path) for f in fs if f.endswith(KINDS))
        for word in (w[5:] for w in wanted if w.startswith('find:')):
            hits = 0
            for file in files:
                with open(file, encoding='utf-8-sig', errors='replace') as f:
                    if word not in f.read(): continue
                rows, functions = read(file)
                for n, row in enumerate(rows, 1):
                    if word not in row: continue
                    hits += 1
                    name = next((f[0] for f in functions if f[1] <= n <= f[2]), '-')
                    out.append(f'{os.path.relpath(file, path) if file != path else os.path.basename(file)}:{n} {name}: {row.strip()[:160]}')
            if not hits: out.append(f'"{word}" was not found')
    else:
        if os.path.isdir(path): sys.exit('Give a file, or find:text for a folder')
        rows, functions = read(path)
        if not wanted: out = [f'{a}-{b} ({b - a + 1}) {name}' for name, a, b in functions] or ['No functions found: use grep -n']
        for want in wanted:
            name, part, word = want.partition('/')
            chosen = [f for f in functions if fnmatch.fnmatchcase(f[0], name)]
            if not chosen: out.append(f'No function {name}')
            for title, a, b in chosen:
                out.append(f'== {title}, lines {a}-{b}')
                lines = re.fullmatch(r'(\d+)-(\d+)', word)
                if lines: out += show(rows, max(a, int(lines[1])), min(b, int(lines[2])))
                elif word:
                    near = word.startswith('case ') and case(rows, a, b, word) or sorted({n for h in range(a, b + 1) if word in rows[h - 1] for n in range(max(a, h - AROUND), min(b, h + AROUND) + 1)})
                    if not near: out.append(f'"{word}" is not in it')
                    for i, n in enumerate(near):
                        if i and near[i - 1] != n - 1: out.append('...')
                        out += show(rows, n, n)
                elif b - a >= LONG and not part:
                    out += outline(rows, a + 1, b) + [f'Print a part with "{title}/<lines>", "{title}/case ..." or "{title}/<text>"']
                else: out += show(rows, a, b)
    used = 0
    for i, text in enumerate(out):
        used += len(text) + 1
        if used > LIMIT:
            print(f'STOPPED: {len(out) - i} more lines. Ask for less at once')
            break
        print(text)


main()
