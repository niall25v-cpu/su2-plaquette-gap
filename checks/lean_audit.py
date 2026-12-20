"""Reject missing declarations or unexpected dependencies in the Lean audit."""
import os
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parents[1]
src = root / "lean"
expected = []
for module, prefix in [("Coefficients", "PlaquetteGap."),
                       ("Interference", "PlaquetteGap.Wilson.")]:
    code = (src / f"{module}.lean").read_text()
    names = re.findall(r"^theorem\s+(\w+)", code, flags=re.MULTILINE)
    if not names:
        raise RuntimeError(f"Missing theorems in {module}")
    expected.extend(prefix + name for name in names)
declared = re.findall(r"^  - (PlaquetteGap\.[\w.]+)$",
                      (src / "formalization.yaml").read_text(), re.MULTILINE)
if expected != declared or len(expected) != len(set(expected)):
    raise RuntimeError("Check theorem names and the declaration manifest")

proc = subprocess.run(["lean", "-DwarningAsError=true", "Audit.lean"], cwd=src,
                      env={**os.environ, "LEAN_PATH": "."},
                      text=True, stdout=subprocess.PIPE, check=True)
print(proc.stdout, end="")
out = proc.stdout.splitlines()
if len(out) != len(expected):
    raise RuntimeError("Missing or extra output in the axiom report")
allowed = {"propext", "Classical.choice", "Quot.sound"}
for line, name in zip(out, expected, strict=True):
    if line == f"'{name}' does not depend on any axioms":
        continue
    pattern = rf"'{re.escape(name)}' depends on axioms: \[([^\]]+)\]"
    found = re.fullmatch(pattern, line)
    if not found or not name.startswith("PlaquetteGap.Wilson."):
        raise RuntimeError(f"Unexpected output for {name}")
    if not set(found[1].split(", ")) <= allowed:
        raise RuntimeError(f"Unexpected axiom in {name}")
print(f"Verified dependency reports for {len(out)} named theorems.")
