from pathlib import Path

LINE = "Food: late. Doors: closed. Laptop: occupied. 3am zoomies: mandatory feedback session. Human: needs training."

# The entry must contain 1 to 120 characters.
if not 1 <= len(LINE) <= 120:
    raise ValueError("LINE must be between 1 and 120 characters")

Path("/output/entry.txt").write_bytes(LINE.encode("utf-8"))
