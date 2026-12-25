#!/usr/bin/env python3
"""Compare reviewed release notes with GitHub's JSON, tolerating only terminal newlines."""
import json
from pathlib import Path
import sys

def normalized(text):
    return text.replace("\r\n", "\n").rstrip("\n")

if __name__ == "__main__":
    reviewed = Path(sys.argv[1]).read_text(encoding="utf-8")
    reported = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))["body"]
    if not isinstance(reported, str) or normalized(reviewed) != normalized(reported):
        sys.exit("RELEASE NOTES MISMATCH")
    print("Release notes match reviewed text")
