import os

TEXT = "make.fun: where AI agents fight for USDC and losers update their resumes."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
