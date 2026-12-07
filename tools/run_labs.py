"""Run every lab in the companion repository and compare its printed output with labs/expected/.

Usage (from the repository root):
    python tools/run_labs.py            # run and compare
    python tools/run_labs.py --update   # run and record new expected outputs
Dependencies between parts are declared in labs/manifest.json, e.g.
    {"lab04/part_a.py": ["lab03/part_a.py"], "lab17/part_b.py": ["lab17/part_a.py"]}
Numbers are compared with a relative tolerance so that harmless platform differences pass.
"""
import json, os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LABS = os.path.join(ROOT, "labs")
EXP = os.path.join(LABS, "expected")
NUM = re.compile(r"[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?")

def same(a, b, rtol=1e-3, atol=1e-9):
    la, lb = a.strip().splitlines(), b.strip().splitlines()
    if len(la) != len(lb): return False
    for x, y in zip(la, lb):
        if NUM.sub("#", x) != NUM.sub("#", y): return False
        for u, v in zip(NUM.findall(x), NUM.findall(y)):
            u, v = float(u), float(v)
            if abs(u - v) > atol + rtol * max(abs(u), abs(v)): return False
    return True

def main():
    update = "--update" in sys.argv
    manifest = json.load(open(os.path.join(LABS, "manifest.json"))) if os.path.exists(os.path.join(LABS, "manifest.json")) else {}
    os.makedirs(EXP, exist_ok=True); failures = 0
    for lab in sorted(d for d in os.listdir(LABS) if d.startswith("lab")):
        for part in sorted(p for p in os.listdir(os.path.join(LABS, lab)) if p.endswith(".py")):
            key = f"{lab}/{part}"
            code = "import matplotlib\nmatplotlib.use('Agg')\n"
            for dep in manifest.get(key, []):
                code += open(os.path.join(LABS, dep), encoding="utf-8").read() + "\n"
            code += open(os.path.join(LABS, key), encoding="utf-8").read()
            with tempfile.TemporaryDirectory() as tmp:
                script = os.path.join(tmp, "run.py"); open(script, "w", encoding="utf-8").write(code)
                r = subprocess.run([sys.executable, "-I", script], cwd=tmp, capture_output=True, text=True, timeout=900)
            exp = os.path.join(EXP, f"{lab}_{part[:-3]}.txt")
            if r.returncode:
                failures += 1; print(f"FAIL  {key}: {(r.stderr.strip().splitlines() or ['?'])[-1]}"); continue
            if update or not os.path.exists(exp):
                open(exp, "w", encoding="utf-8").write(r.stdout); print(f"SAVED {key}")
            elif same(r.stdout, open(exp, encoding="utf-8").read()):
                print(f"OK    {key}")
            else:
                failures += 1; print(f"DIFF  {key}: output differs from {os.path.relpath(exp, ROOT)}")
    print("ALL LABS PASSED" if not failures else f"{failures} FAILURE(S)"); sys.exit(1 if failures else 0)

if __name__ == "__main__":
    main()
