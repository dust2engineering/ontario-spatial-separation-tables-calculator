# Ontario Spatial Separation Calculator — Full Tables B/C/D/E (OBC 3.2.3.1)

The complete spatial-separation tables of the Ontario Building Code: given the occupancy group, sprinkler status, exposing building face area, face proportions and limiting distance, this tool returns the maximum permitted aggregate area of unprotected openings from Tables 3.2.3.1.B, .C, .D and .E — the full-size-face companion to the small-face Table A calculator.

**Live web tool:** https://dust2engineering.github.io/ontario-spatial-separation-tables-calculator/web/

## How it works

- Pick the table by group and sprinkler status: B (not sprinklered, Groups A/C/D/F-3), C (not sprinklered, Groups E/F-1/F-2), D (sprinklered, Groups A/B/C/D/F-3), E (sprinklered, Groups E/F-1/F-2).
- Use the first face-area row not less than the actual exposing building face area; in Tables B and C pick the ratio band from the greater of length/height and height/length.
- Read the percentage at the largest printed limiting-distance column not exceeding your actual limiting distance — the conservative table method (a City of Brockville staff report applies it exactly this way: LD 13.22 m uses the 13 m column). Once a row reaches 100%, all larger limiting distances are also 100%.
- Check the companion rules: individual-opening limits at LD ≤ 2 m (3.2.3.1.(5)), the fire-response doubling rule (3.2.3.1.(8)), and limiting-distance agreements (3.2.3.1.(11)-(12)).

## Data in this repository

- `spatial-separation-tables.json` — all four tables as machine-readable JSON, with the limiting-distance columns and the governing sentence rules.
- Tables extracted from the official BC Publications full text of the harmonized tables Ontario adopts; table titles and group coverage confirmed against OBC 2024 (O. Reg. 163/24) sources, and the table method spot-checked against City of Brockville staff report SR2023-221: face 198 m², LD 13.22 m, ratio 3:1–10:1 → 63% per the report, matching the LD 13 m column of Table B's 250 m² row in this data.

## Command line

```bash
python3 spatial_separation_tables.py --group D --sprinklered no --face-area 250 --ld 14 --length 30 --height 3.5
```

## Worked examples

- [example-brockville-check.txt](examples/example-brockville-check.txt)
- [example-retail-face.txt](examples/example-retail-face.txt)

## Scope and limits

Preliminary design aid only. It does not replace the current Ontario Building Code, the Canadian Electrical Code or CSA B149.1, or the judgement of the designer of record. Verify all values against the Code in force for your project before submitting drawings for permit.

## About

Maintained by **Dust 2 Engineering Inc.** (Mississauga, Ontario) — building permit drawings
(architectural, HVAC, plumbing, sprinkler, electrical) for restaurants and small commercial
projects across the Greater Toronto Area, stamped by an Ontario P.Eng. Flat rate $3,500–$5,000.

Category: Fire and life safety. More free Ontario code tools: see the full index at
https://github.com/dust2engineering
