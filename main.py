import os, json, pathlib

def emit():
    line = (pathlib.Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8").strip()
    if not line:
        return None
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8", newline="\n")
    return {"chars": len(line), "line": True}

r = emit()
assert r is not None and r["chars"] <= 200
print(json.dumps({"chars": r["chars"], "spoken": True}))
