"""Reads the provisional issue number from the paper module (the one place it is set: paper_v106_i66.ISSUE)."""
import os, re
_d = os.path.dirname(os.path.abspath(__file__))
_p = os.path.join(_d, "..", "..", "paper_v106_i66.py")
if not os.path.exists(_p): _p = os.path.join(_d, "paper_v106_i66.py")   # copy shipped in the download
ISSUE = int(re.search(r"^ISSUE = (\d+)", open(_p).read(), re.M).group(1)) if os.path.exists(_p) else 0
