# Modern path handling
# pathlib provides an objecct-oriented way to work with filesystem paths

from pathlib import Path

p = Path("src/files") / "a.txt"
print(p)

# Useful operations
print(p.parent)
print(p.name)
print(p.stem)
print(p.suffix)
print(p.exists())
print(p.is_file())
print(p.is_dir())
print(p.absolute())

# mkdir() create directories
# parents=True creates missing parent directories
# exist_ok=True prevents an error if the directory already exists.

p.parent.mkdir(parents=True, exist_ok=True)
p.write_text("hi", encoding="utf-8")
print(p.read_text(encoding="utf-8"))