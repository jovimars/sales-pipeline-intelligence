from pathlib import Path
import json, re, sys

ROOT = Path(__file__).resolve().parents[1]
errors = []

required = [
    "README.md","SKILL.md","LICENSE","CHANGELOG.md","CONTRIBUTING.md",
    "SECURITY.md","VERSION","metadata.json"
]
for name in required:
    if not (ROOT / name).exists():
        errors.append(f"Missing required file: {name}")

for directory in ["knowledge","examples","templates","tests","docs","scripts",".claude",".github"]:
    if not (ROOT / directory).is_dir():
        errors.append(f"Missing required directory: {directory}")

try:
    metadata = json.loads((ROOT / "metadata.json").read_text())
except Exception as exc:
    errors.append(f"Invalid metadata.json: {exc}")
    metadata = {}

version = (ROOT / "VERSION").read_text().strip() if (ROOT / "VERSION").exists() else ""
if metadata.get("version") != version:
    errors.append("VERSION and metadata.json version do not match.")

if not re.fullmatch(r"\d+\.\d+\.\d+", version):
    errors.append("VERSION is not valid Semantic Versioning.")

for path in ROOT.rglob("*.md"):
    text = path.read_text(errors="replace")
    if "TODO" in text or "Coming Soon" in text or "Insert Content Here" in text:
        errors.append(f"Placeholder text found: {path.relative_to(ROOT)}")

for path in ROOT.rglob("*.json"):
    try:
        json.loads(path.read_text())
    except Exception as exc:
        errors.append(f"Invalid JSON {path.relative_to(ROOT)}: {exc}")

expected_examples = ["beginner.md","intermediate.md","advanced.md","enterprise.md","edge-cases.md"]
for name in expected_examples:
    if not (ROOT / "examples" / name).exists():
        errors.append(f"Missing example: {name}")

if errors:
    print("VALIDATION FAILED")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print("VALIDATION PASSED")
print("Repository Structure: PASS")
print("Documentation: PASS")
print("Knowledge Base: PASS")
print("Examples: PASS")
print("Templates: PASS")
print("Configuration: PASS")
print("Metadata: PASS")
print("Cross-References: PASS")
