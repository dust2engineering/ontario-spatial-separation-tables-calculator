#!/usr/bin/env python3
"""Ontario spatial separation - FULL Tables 3.2.3.1.B/C/D/E (OBC 2024).
Usage:
  python3 spatial_separation_tables.py --group D --sprinklered no --face-area 250 --ld 14 --length 30 --height 3.5
  python3 spatial_separation_tables.py --group E --sprinklered yes --face-area 80 --ld 4
Groups: A-1 A-2 A-3 A-4 B-1 B-2 B-3 C D E F-1 F-2 F-3 (B groups: use Table D when sprinklered;
Table B does not cover Group B unsprinklered - Group B buildings are sprinklered under 3.2.2.)
"""
import argparse, json, os
DATA = json.load(open(os.path.join(os.path.dirname(__file__), "spatial-separation-tables.json")))

def expand(vals, n):
    v = list(vals)
    while len(v) < n: v.append(100)
    return v

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--group", required=True)
    ap.add_argument("--sprinklered", choices=["yes", "no"], required=True)
    ap.add_argument("--face-area", type=float, required=True, help="exposing building face area, m2")
    ap.add_argument("--ld", type=float, required=True, help="limiting distance, m")
    ap.add_argument("--length", type=float, default=None, help="face length, m (Tables B/C ratio)")
    ap.add_argument("--height", type=float, default=None, help="face height, m (Tables B/C ratio)")
    a = ap.parse_args()
    spr = a.sprinklered == "yes"
    g = a.group.upper()
    if g in ("E", "F-1", "F-2"):
        t = "E" if spr else "C"
    elif g.startswith("B"):
        if not spr:
            print("Group B occupancies are required to be sprinklered; Table B does not apply. Use --sprinklered yes (Table D).")
            return
        t = "D"
    else:
        t = "D" if spr else "B"
    cols = DATA["limiting_distance_columns_m"][t]
    if t == "B":
        rows = DATA["table_B_not_sprinklered_groups_A_C_D_F3"]
    elif t == "C":
        rows = DATA["table_C_not_sprinklered_groups_E_F1_F2"]
    elif t == "D":
        rows = DATA["table_D_sprinklered_groups_A_B_C_D_F3"]
    else:
        rows = DATA["table_E_sprinklered_groups_E_F1_F2"]
    if t in ("B", "C"):
        row = next((r for r in rows if a.face_area <= r["max_area_m2"]), rows[-1])
        ratio = max(a.length / a.height, a.height / a.length) if a.length and a.height else 1.0
        key = "ratio_lt_3" if ratio < 3 else ("ratio_3_10" if ratio <= 10 else "ratio_gt_10")
        vals = expand(row[key], len(cols)); band = key
    else:
        row = next((r for r in rows if a.face_area <= r["max_area_m2"]), rows[-1])
        vals = row["values_pct"]; band = "n/a (no ratio bands)"
    ld = a.ld
    idx = 0
    for i, c in enumerate(cols):
        if ld >= c:
            idx = i
    pct = vals[idx]
    print(f"Table 3.2.3.1.{t} | face area row {row['max_area_m2']} m2 | ratio band {band}")
    print(f"Maximum aggregate area of unprotected openings: {pct}% of the exposing building face (at the LD {cols[idx]} m table column)")
    print(f"= {round(pct / 100 * a.face_area, 2)} m2 of openings permitted on a {a.face_area} m2 face")

if __name__ == "__main__":
    main()
