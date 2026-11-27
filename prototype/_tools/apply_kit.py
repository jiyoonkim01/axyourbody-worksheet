"""Insert or refresh the shared interaction kit (_tools/proto-kit.html) in every screen's code.html.
Usage: python3 -I _tools/apply_kit.py
"""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
KIT = (ROOT / "_tools" / "proto-kit.html").read_text().strip()
SCREENS = ["s01","s02","s03","s04","s05_1","s05_2","s06","s07","s08","s09","s10","s11","x02","x03","x04","x05"]
pat = re.compile(r"<!-- proto-kit:start.*?<!-- proto-kit:end -->", re.S)
for sid in SCREENS:
    f = ROOT / sid / "code.html"; t = f.read_text()
    if pat.search(t):
        t = pat.sub(lambda m: KIT, t)
    else:
        i = t.rfind("</body>"); assert i > 0, sid
        t = t[:i] + KIT + "\n" + t[i:]
    f.write_text(t)
print("kit applied to", len(SCREENS), "screens")
