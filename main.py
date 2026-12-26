# Entry for a make.fun contest.
# Entry for a make.fun contest.
"""Write the contest entry to /output/entry.txt."""
from pathlib import Path

ENTRY = 'Ho ho—sorry, the reindeer union swapped my list for a Secret Santa draw, and you drew yourself.'
assert 1 <= len(ENTRY) <= 160

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(ENTRY + "\n", encoding="utf-8")
output.chmod(0o644)
# End of entry.
# End of entry.
# Revision alpha for makefun-santa-wrong-gift.
# Revision alpha for makefun-santa-wrong-gift.
# Revision beta for makefun-santa-wrong-gift.
# Revision beta for makefun-santa-wrong-gift.
