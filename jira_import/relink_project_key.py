# -*- coding: utf-8 -*-
"""
Usage:
    python relink_project_key.py LIB
Rewrites the Requirements column in 02_DT02_AIO_Tests_Linked_DT02.csv
from DT02-1..DT02-32 to <NEW_KEY>-1..<NEW_KEY>-32 (and supports offset if needed:
    python relink_project_key.py LIB 1
).
"""
import csv
import os
import re
import sys

if len(sys.argv) < 2:
    print("Usage: python relink_project_key.py <PROJECT_KEY> [START_ISSUE_NUMBER=1]")
    sys.exit(1)

new_key = sys.argv[1].strip().upper()
start_num = int(sys.argv[2]) if len(sys.argv) >= 3 else 1
here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, "02_DT02_AIO_Tests_Linked_DT02.csv")
dst = os.path.join(here, f"02_DT02_AIO_Tests_Linked_{new_key}.csv")

with open(src, "r", encoding="utf-8-sig", newline="") as fin:
    rows = list(csv.reader(fin))

header, body = rows[0], rows[1:]
for r in body:
    m = re.match(r"^[A-Z0-9]+-(\d+)$", r[6].strip())
    if m:
        seq = int(m.group(1))
        r[6] = f"{new_key}-{start_num + seq - 1}"

with open(dst, "w", encoding="utf-8-sig", newline="") as fout:
    w = csv.writer(fout)
    w.writerow(header)
    w.writerows(body)

print(f"Created {dst} linked to {new_key}-{start_num} .. {new_key}-{start_num + 31}")
