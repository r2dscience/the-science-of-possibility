"""Check this review edition from source, then run the five example programs."""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def check_sources():
    configuration = (ROOT / "_quarto.yml").read_text()
    chapters = sorted(ROOT.glob("part-*/*.md"))
    paths = [p.relative_to(ROOT).as_posix() for p in chapters]
    assert re.findall(r"^\s*-\s+(part-\d+/.+?\.md)$", configuration, re.M) == paths
    assert [int(p.name[:2]) for p in chapters] == list(range(1, 53))
    assert len(set(p.parent for p in chapters)) == 8
    assert (ROOT / "book-style.tex").is_file()
    assert (ROOT / "figures/six-pairs.png").is_file()
    text = "\n".join(p.read_text(encoding="utf-8") for p in chapters)
    labels = re.findall(r"\{#(eq-[\w-]+)\}", text)
    register = (ROOT / "equation-register.md").read_text(encoding="utf-8")
    assert len(labels) == len(set(labels)) == 229
    assert labels == re.findall(r"^@(eq-[\w-]+)", register, re.M)
    assert labels == re.findall(chr(96) + r"(eq-[\w-]+)" + chr(96), register)
    assert set(re.findall(r"@(eq-[\w-]+)", text)).issubset(labels)
    assert re.findall(r"\*\*Postulate (\d)\.", text) == list("123456")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for path in paths:
        assert f"]({path})" in readme, path
    for p in chapters + list(ROOT.glob("*.md")):
        s = p.read_text(encoding="utf-8")
        assert "](@" not in s and "TODO" not in s and "FIXME" not in s, p
        for link in re.findall(r"\]\(([^)]+)\)", s):
            if not link.startswith(("https://", "http://", "#", "mailto:")):
                assert (p.parent / link.split("#")[0]).is_file(), (p, link)
    print(f"Verified {len(paths)} chapters, {len(labels)} labeled displays and local Markdown links.", flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    check_sources()
    for name in ("part01", "replacement", "geometry_gravity", "thermal_mechanics", "quantum_comparison"):
        subprocess.run([sys.executable, str(ROOT / "checks" / (name + ".py"))], check=True, cwd=ROOT)
