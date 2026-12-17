import os
ENTRY = "Just one more dependency: I could write the date formatter myself, but then we'd have two bugs and no maintainer to blame."
def validate(entry):
    assert 1 <= len(entry) <= 200, "gate 1-200 chars"
    assert entry.strip(), "not blank"

validate(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
