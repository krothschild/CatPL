"""Guard against publishing forbidden content. Run from the repository root:  python tools/check_repo.py

Fails (exit 1) if it finds:
  - forbidden paths: permissions/, review/, *.eml, *.msg;
  - MAC addresses other than the placeholder aa:bb:cc:dd:ee:ff;
  - IPv4 addresses outside the documentation ranges 192.0.2.0/24, 198.51.100.0/24 and 203.0.113.0/24;
  - the words community, password, secret or token in configuration files;
  - standards-body copyright boilerplate (specification or paper text must never be committed);
  - names from a private list, kept out of the repository: one regular expression per line in the file named by
    the CATPL_FORBIDDEN_FILE environment variable (default: .forbidden-names, which .gitignore excludes), or
    separated by "|" in the CATPL_FORBIDDEN environment variable (for CI secrets).
A line containing "check-repo: allow" is exempt from the address checks (use sparingly, with a reason).
"""
import ipaddress, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".git", ".venv", "__pycache__", ".ipynb_checkpoints"}
TEXT_EXT = {".py", ".md", ".txt", ".json", ".yml", ".yaml", ".cff", ".ipynb", ".ps1", ".sh", ".toml", ".cfg", ".ini", ".csv", ""}
CONFIG_EXT = {".cfg", ".conf", ".ini", ".yml", ".yaml", ".json", ".toml", ".env"}
DOC_NETS = [ipaddress.ip_network(n) for n in ("192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24")]
MAC = re.compile(r"\b(?:[0-9a-fA-F]{2}[:-]){5}[0-9a-fA-F]{2}\b")
IPV4 = re.compile(r"(?<![\w.])(\d{1,3}(?:\.\d{1,3}){3})(?![\w.])")
SECRET = re.compile(r"\b(community|password|secret|token)\b", re.I)
BOILER = [re.compile(p, re.I) for p in (r"Cable Television Laboratories,\s*Inc\.", r"Society of Cable Telecommunications Engineers.{0,40}(copyright|all rights)",
                                        r"©\s*\d{4}\s*SCTE", r"copyright.{0,20}\bSCTE\b")]


def private_patterns():
    pats = []
    f = os.environ.get("CATPL_FORBIDDEN_FILE", os.path.join(ROOT, ".forbidden-names"))
    if os.path.exists(f):
        pats += [l.strip() for l in open(f, encoding="utf-8") if l.strip() and not l.startswith("#")]
    if os.environ.get("CATPL_FORBIDDEN"):
        pats += [p for p in os.environ["CATPL_FORBIDDEN"].split("|") if p]
    return [re.compile(p, re.I) for p in pats]


def version_like(line, start):
    before = line[max(0, start - 12):start].lower()
    return before.endswith("v") or any(k in line.lower() for k in ("version", "release", "pypnm", "==", "tag"))


def main():
    problems = []
    names = private_patterns()
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        rel_dir = os.path.relpath(dirpath, ROOT)
        for d in dirnames:
            if d in ("permissions", "review"):
                problems.append(f"forbidden folder: {os.path.join(rel_dir, d)}")
        for fn in filenames:
            rel = os.path.normpath(os.path.join(rel_dir, fn)); ext = os.path.splitext(fn)[1].lower()
            if ext in (".eml", ".msg"):
                problems.append(f"forbidden file type: {rel}"); continue
            if ext not in TEXT_EXT or rel in ("tools/check_repo.py", "LICENSE"):
                continue
            try:
                text = open(os.path.join(dirpath, fn), encoding="utf-8").read()
            except (UnicodeDecodeError, OSError):
                continue
            for i, line in enumerate(text.splitlines(), 1):
                if "check-repo: allow" not in line:
                    for m in MAC.finditer(line):
                        if m.group(0).lower().replace("-", ":") != "aa:bb:cc:dd:ee:ff":
                            problems.append(f"{rel}:{i}: MAC address {m.group(0)}")
                    for m in IPV4.finditer(line):
                        try:
                            ip = ipaddress.ip_address(m.group(1))
                        except ValueError:
                            continue
                        if version_like(line, m.start()) or any(ip in n for n in DOC_NETS):
                            continue
                        problems.append(f"{rel}:{i}: IPv4 address {m.group(1)} outside documentation ranges")
                if ext in CONFIG_EXT and SECRET.search(line) and not rel.startswith(".github/ISSUE_TEMPLATE"):
                    problems.append(f"{rel}:{i}: credential-like word in a configuration file")
                for b in BOILER:
                    if b.search(line):
                        problems.append(f"{rel}:{i}: standards-body copyright boilerplate")
                for p in names:
                    if p.search(line):
                        problems.append(f"{rel}:{i}: forbidden name (private list)")
    for p in problems:
        print("FAIL", p)
    print(f"check_repo: {len(problems)} problem(s); {len(names)} private name pattern(s) loaded")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
