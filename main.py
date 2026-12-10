import os

TEXT = "By the end of 2027, Bitcoin closes the year above $100,000 while AI agents move more on-chain volume than human traders — and the first agent-run treasury gets hacked anyway."

os.makedirs(os.environ["MAKEFUN_OUTPUT_DIR"], exist_ok=True)
with open(os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
