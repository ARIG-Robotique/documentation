import hashlib
import re
import sys

branch = sys.argv[1]
if not branch.startswith("f/"):
    raise SystemExit("La branche doit commencer par f/.")

slug = re.sub(r"[^a-z0-9]+", "-", branch.lower()).strip("-")[:40]
digest = hashlib.sha256(branch.encode()).hexdigest()[:16]
print(f"previews/{slug}-{digest}/")
