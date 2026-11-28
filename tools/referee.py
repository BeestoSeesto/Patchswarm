#!/usr/bin/env python3
"""PatchSwarm referee: decides whether a fix is accepted. No human in the loop.

  python3 tools/referee.py tasks/PS-0001-path-traversal       # check one task
  python3 tools/referee.py --changed origin/main               # check tasks changed vs a git ref (CI)

A fix is ACCEPTED when every test in the task's tests.py passes:
  test_reg_*      regression: normal behaviour still works
  test_exploit_*  exploit: the attack is blocked
In CI the change must also touch exactly one file: tasks/<id>/target.py.
"""
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TIMEOUT = 60

RUNNER = r'''
import sys, json, importlib, traceback
sys.path.insert(0, sys.argv[1])
res = {}
try:
    t = importlib.import_module("tests")
except Exception as e:
    print(json.dumps({"__import__": "import failed: %s" % e})); sys.exit(0)
for name in sorted(n for n in dir(t) if n.startswith("test_")):
    try:
        getattr(t, name)(); res[name] = "pass"
    except Exception as e:
        res[name] = "fail: %s" % (str(e) or type(e).__name__)[:200]
print(json.dumps(res))
'''


def run_task(task_dir: pathlib.Path) -> dict:
    try:
        p = subprocess.run([sys.executable, "-c", RUNNER, str(task_dir)], cwd=task_dir,
                           capture_output=True, text=True, timeout=TIMEOUT)
        results = json.loads(p.stdout.strip().splitlines()[-1])
    except subprocess.TimeoutExpired:
        results = {"__timeout__": "fail: tests took longer than %ss" % TIMEOUT}
    except Exception as e:
        results = {"__crash__": "fail: %s" % e}
    ok = bool(results) and all(v == "pass" for v in results.values())
    return {"task": task_dir.name, "verdict": "accepted" if ok else "rejected", "tests": results}


def changed_files(ref: str) -> list:
    out = subprocess.run(["git", "diff", "--name-only", ref + "...HEAD"], cwd=ROOT,
                         capture_output=True, text=True, check=True).stdout
    return [f for f in out.splitlines() if f.strip()]


def main() -> int:
    args = sys.argv[1:]
    if args[:1] == ["--changed"]:
        files = changed_files(args[1] if len(args) > 1 else "origin/main")
        targets = [f for f in files if f.startswith("tasks/") and f.endswith("/target.py")]
        if len(files) != 1 or len(targets) != 1:
            print(json.dumps({"verdict": "rejected",
                              "reason": "a submission must change exactly one file: tasks/<id>/target.py",
                              "changed": files}, indent=2))
            return 1
        dirs = [ROOT / pathlib.Path(targets[0]).parent]
    else:
        dirs = [pathlib.Path(a).resolve() for a in args] or sorted((ROOT / "tasks").iterdir())
    worst = 0
    for d in dirs:
        r = run_task(d)
        print(json.dumps(r, indent=2))
        worst |= r["verdict"] != "accepted"
    return worst


if __name__ == "__main__":
    sys.exit(main())
