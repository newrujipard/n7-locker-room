# Used by build.py to make /en/ and /ja/: finds Thai text a visitor sees (not comments) and splits it into units

# Find every piece of Thai text in an HTML/JS single-file page that a visitor can see.
# Yields (start, end, kind) spans; kind: sq dq tpl (JS strings), text (HTML text), attr (HTML attribute value), css
import re, sys
TH = re.compile(r'[฀-๿]')
REGEX_PREV = set('(,=:[!&|?{};+-*%~^<>')
KW = ('return', 'typeof', 'case', 'in', 'of', 'delete', 'void', 'throw', 'new', 'else', 'do')

def scan(s):
    out = []; i = 0; n = len(s)
    def html(i, stop_at_script=True):
        return i
    while i < n:
        # HTML level
        if s.startswith('<!--', i):
            j = s.find('-->', i); i = n if j < 0 else j + 3; continue
        m = re.compile(r'<(script|style)\b[^>]*>', re.I).match(s, i)
        if m:
            tag = m.group(1).lower(); body0 = m.end(); end = s.lower().find('</' + tag, body0)
            if 'application/ld+json' in m.group(0) or 'type="module"' in m.group(0) and False: pass
            if tag == 'script':
                if 'ld+json' in m.group(0): out.append((body0, end, 'json'))
                else: js(s, body0, end, out)
            else: css(s, body0, end, out)
            i = end; continue
        if s[i] == '<':
            j = s.find('>', i); tagtxt = s[i:j]
            for am in re.finditer(r'=\s*("([^"]*)"|\'([^\']*)\')', tagtxt):
                v0 = i + am.start(2 if am.group(2) is not None else 3)
                v = am.group(2) if am.group(2) is not None else am.group(3)
                if TH.search(v): out.append((v0, v0 + len(v), 'attr'))
            i = j + 1; continue
        j = s.find('<', i); j = n if j < 0 else j
        t = s[i:j]
        if TH.search(t):
            a = i + len(t) - len(t.lstrip()); b = j - (len(t) - len(t.rstrip()))
            out.append((a, b, 'text'))
        i = j
    return out

def css(s, a, b, out):
    i = a
    while i < b:
        if s.startswith('/*', i): j = s.find('*/', i); i = j + 2; continue
        if s[i] in '"\'':
            q = s[i]; j = i + 1
            while s[j] != q: j += 2 if s[j] == '\\' else 1
            if TH.search(s[i+1:j]): out.append((i + 1, j, 'css'))
            i = j + 1; continue
        i += 1

def js(s, a, b, out, depth=0):
    i = a; last = ''   # last significant token char/word
    stack = []          # for template ${ } nesting: count braces
    while i < b:
        c = s[i]
        if c in ' \t\r\n': i += 1; continue
        if s.startswith('//', i):
            j = s.find('\n', i); i = b if j < 0 else j; continue
        if s.startswith('/*', i):
            j = s.find('*/', i); i = j + 2; continue
        if c in '"\'':
            j = i + 1
            while s[j] != c:
                if s[j] == '\\': j += 2
                else: j += 1
            if TH.search(s[i+1:j]): out.append((i + 1, j, 'sq' if c == "'" else 'dq'))
            i = j + 1; last = 'x'; continue
        if c == '`':
            i = tpl(s, i + 1, out); last = 'x'; continue
        if c == '/':
            prevword = re.search(r'([A-Za-z_$][\w$]*)\s*$', s[max(a, i-12):i])
            if last == '' or last in REGEX_PREV or (prevword and prevword.group(1) in KW and last == 'w'):
                j = i + 1; inclass = False
                while True:
                    ch = s[j]
                    if ch == '\\': j += 2; continue
                    if ch == '[': inclass = True
                    elif ch == ']': inclass = False
                    elif ch == '/' and not inclass: break
                    elif ch == '\n': break
                    j += 1
                j += 1
                while j < b and s[j].isalpha(): j += 1
                i = j; last = 'x'; continue
            last = '/'; i += 1; continue
        if c == '}' and stack:
            if stack[-1] == 0: return_i = i; stack.pop(); i = tpl(s, i + 1, out); last = 'x'; continue
            stack[-1] -= 1
        if c == '{' and stack: stack[-1] += 1
        if c.isalnum() or c in '_$':
            m = re.compile(r'[\w$.]+').match(s, i); i = m.end(); last = 'w'; continue
        last = c; i += 1
        if TH.search(c): print('bare thai in js at', i, file=sys.stderr)

def tpl(s, i, out):
    # inside a template literal; returns index after closing backtick
    st = i
    while True:
        ch = s[i]
        if ch == '\\': i += 2; continue
        if ch == '`':
            if TH.search(s[st:i]): out.append((st, i, 'tpl'))
            return i + 1
        if s.startswith('${', i):
            if TH.search(s[st:i]): out.append((st, i, 'tpl'))
            # find matching } with nesting, strings and inner templates
            j = i + 2; d = 0
            while True:
                c = s[j]
                if c in '"\'':
                    k = j + 1
                    while s[k] != c: k += 2 if s[k] == '\\' else 1
                    if TH.search(s[j+1:k]): out.append((j + 1, k, 'sq' if c == "'" else 'dq'))
                    j = k + 1; continue
                if c == '`': j = tpl(s, j + 1, out); continue
                if c == '{': d += 1
                elif c == '}':
                    if d == 0: break
                    d -= 1
                j += 1
            i = j + 1; st = i; continue
        i += 1

if __name__ == '__main__':
    s = open(sys.argv[1], encoding='utf8').read()
    sp = scan(s)
    covered = bytearray(len(s))
    for a, b, k in sp:
        for x in range(a, b): covered[x] = 1
    # Thai outside any span (should be only comments)
    miss = [m.start() for m in TH.finditer(s) if not covered[m.start()]]
    print('spans', len(sp), 'uncovered thai chars', len(miss))
    import collections
    print(collections.Counter(k for *_, k in sp))
# Split a Thai span into translation units: text between tags, and attribute values inside tags
import re
TH = re.compile(r'[\u0E00-\u0E7F]')
TAG = re.compile(r'<[^<>]*>')
def units(text, base=0):
    out = []; pos = 0
    for m in list(TAG.finditer(text)) + [None]:
        end = m.start() if m else len(text)
        piece = text[pos:end]
        if TH.search(piece):
            a = len(piece) - len(piece.lstrip()); b = len(piece.rstrip())
            out.append((base + pos + a, base + pos + b))
        if m:
            for am in re.finditer(r'=\\?(["\'])(.*?)\\?\1', m.group(0)):
                if TH.search(am.group(2)): out.append((base + m.start() + am.start(2), base + m.start() + am.end(2)))
            pos = m.end()
        else: break
    return out
