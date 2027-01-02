import json
import glob
import os

for file in glob.glob("*.ipynb"):
    try:
        with open(file, encoding="utf-8") as f:
            json.load(f)
        print(file, "VALID")
    except Exception as e:
        print(file, "INVALID:", e)