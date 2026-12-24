"""A small reader for the SNBT dialect FTB Quests 1.12 writes (unquoted keys, typed number suffixes)."""
import re

_NUM = re.compile(r"^[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?[bBsSlLfFdD]?$")


class _P:
    def __init__(self, text):
        self.s = text
        self.i = 0

    def ws(self):
        while self.i < len(self.s) and self.s[self.i] in " \t\r\n":
            self.i += 1

    def value(self):
        self.ws()
        c = self.s[self.i]
        if c == "{":
            return self.compound()
        if c == "[":
            return self.array()
        if c == '"':
            return self.string()
        j = self.i
        while j < len(self.s) and self.s[j] not in ",]}\r\n":
            j += 1
        tok = self.s[self.i:j].strip()
        self.i = j
        if tok in ("true", "false"):
            return tok == "true"
        if _NUM.match(tok):
            body = tok.rstrip("bBsSlLfFdD")
            return float(body) if ("." in body or "e" in body.lower() or tok[-1] in "fFdD") else int(body)
        return tok

    def string(self):
        self.i += 1
        out = []
        while self.s[self.i] != '"':
            if self.s[self.i] == "\\":
                self.i += 1
            out.append(self.s[self.i])
            self.i += 1
        self.i += 1
        return "".join(out)

    def compound(self):
        self.i += 1
        d = {}
        while True:
            self.ws()
            if self.s[self.i] == "}":
                self.i += 1
                return d
            if self.s[self.i] == ",":
                self.i += 1
                continue
            if self.s[self.i] == '"':
                k = self.string()
            else:
                j = self.s.index(":", self.i)
                k = self.s[self.i:j].strip()
                self.i = j
            self.ws()
            self.i += 1  # ':'
            d[k] = self.value()

    def array(self):
        self.i += 1
        m = re.match(r"\s*[BIL];", self.s[self.i:])
        if m:
            self.i += m.end()
        a = []
        while True:
            self.ws()
            if self.s[self.i] == "]":
                self.i += 1
                return a
            if self.s[self.i] == ",":
                self.i += 1
                continue
            a.append(self.value())


def loads(text):
    return _P(text).value()


def load(path):
    with open(path, encoding="utf-8") as f:
        return loads(f.read())
