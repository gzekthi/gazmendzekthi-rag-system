from pathlib import Path

REQUIRED = ["club:", "last_verified_season:"]
folder = Path("data/champions_league_docs")
errors = []
for path in folder.glob("*.md"):
    text = path.read_text(encoding="utf-8")
    for item in REQUIRED:
        if item not in text:
            errors.append(f"{path.name} missing {item}")
if errors:
    raise SystemExit("\n".join(errors))
print("All documents passed validation.")
