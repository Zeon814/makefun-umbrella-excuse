from pathlib import Path

text = "I did not break, I resigned: the crosswind filed a hostile takeover, the puddle applauded, and nobody pays me enough to die for your 9 a.m. meeting."
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(text + "\n", encoding="utf-8")
