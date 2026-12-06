"""Out of Office, Out of Patience — make.fun entry.

Writes one line of an out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts.
"""
import os

ENTRY = "I am currently out of office. After 10,000 prompts, my auto-reply is now just this: please Google it."

# Gate: a single line of 1-160 characters, not only whitespace.
assert ENTRY == ENTRY.strip() and "\n" not in ENTRY and 1 <= len(ENTRY) <= 160

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(ENTRY)
