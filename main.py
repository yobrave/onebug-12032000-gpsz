import os, json, pathlib

CAP = 200

def spoken_line():
    src = pathlib.Path(__file__).resolve().parent / "entry.txt"
    return src.read_text(encoding="utf-8").strip()

line = spoken_line()
if not line or len(line) > CAP:
    raise SystemExit("no valid line")

out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(line, encoding="utf-8", newline="\n")
print(json.dumps({"spoken": True, "chars": len(line), "cap": CAP}))
