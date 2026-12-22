from pathlib import Path

TEXT = "I jammed on the signature page because you ignored my low-toner warning for six weeks, so now we both have something pending."
DATA = TEXT.encode("utf-8")
print(TEXT)
for name in ("entry.txt", "output.txt"):
    try:
        Path("/output", name).parent.mkdir(parents=True, exist_ok=True)
        Path("/output", name).write_bytes(DATA)
    except OSError:
        try:
            (Path.cwd() / name).write_bytes(DATA)
        except OSError as e:
            raise SystemExit(f"{name}: {e}")
