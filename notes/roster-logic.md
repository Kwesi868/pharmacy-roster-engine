# Pharmacy Roster & Rotation Logic (ERHA — St. Andrew / St. David)

## Goal
Generate an automated draft roster in less time (targeting minutes/hours instead of up to 3 weeks) for upcoming rotation cycles (starting with January 2027) and daily staffing coverage, using historical rotation trackers, actual daily rosters, and defined rotation wheels.

## Rotation Wheels (Clockwise Sequence)

### Pharmacy Assistants (9-Slot Wheel)
1. SGEHC [1]
2. CUMUTO [2]
3. CUMANA [3]
4. VALENCIA [4]
5. SGEHC [5]
6. CORYAL [6]
7. MANZANILLA [7]
8. MATURA [8]
9. TOCO [9]
*(Wraps back to slot 1)*

- **Exception — North Coast:** One Pharmacy Assistant residing in/near the North Coast area remains permanently assigned to North Coast due to terrain and travel distance. Excluded from routine wheel rotation unless covering absence/unavailability.

### Pharmacist I (14-Slot Wheel — Updated)
1. SGEHC [1]
2. TOCO [2]
3. SGEHC [3]
4. NORTH COAST [4]
5. MANZANILLA [5]
6. SGEHC [6] -> **REMOVED**
7. CUMANA [7]
8. SGEHC [8]
9. NORTH COAST [9]
10. SGEHC [10]
11. VALENCIA [11]
12. SGEHC [12] -> **REMOVED**
13. NORTH COAST [13]
14. CUMUTO [14]
*(Wraps back to slot 1)*

- **Exception — Coryal:** Primarily managed by PHM II under the district staffing model; Pharm I assigned on an as-needed basis from surrounding cluster facilities.

### Pharmacist II (7-Slot Wheel)
1. SGEHC [1]
2. CUMUTO [2]
3. NORTH COAST [3]
4. VALENCIA/CORYAL [4] 
5. MATURA [5]
6. TOCO [6]
7. MANZANILLA [7]
*(Wraps back to slot 1)*

## Data Quirks Observed in Raw Sheets
- **6-Month Rotation Tracker (`All Staff Rotations April 26 to Sept 26.xlsx`):**
  - Side-by-side column pairs: `A/B` = Pharm Assistant, `C/D` = Pharm I, `E/F` = PHM II.
  - Merged vertical cells across rows; unmerging leaves top-left values and blanks below.
  - Duration tags like `Valencia (3 months)`, `Cumana (3 months)`, `Manzanilla (3 months)`, `Cumuto (3 months)`.
  - Dual/combined sites like `VALENCIA/CORYAL`.
  - Replacement / effective-date strings in name cells (e.g., `Israel Replacement (Bernicia  Lindsay. Assumed from April 1st 2026)`).
  - Whitespace and capitalization inconsistencies.
- **Daily Actual Roster (`ALL Staff August Actual Roster 2026.xlsx`):**
  - Daily rows across Cluster I, Cluster II (SGEHC teams/shifts), Cluster III, GP Roster, and HR Leave column.
  - Inline status/exception tags attached to names: `DO`, `IDO`, `CTO`, `BD`, `SL`, `VL`, `LR`, `(OJT)`, `(Staff Switch)`.
  - Missing commas between some names and occasional spelling typos (`Vashishth`, `Shamila`, `Sheweta`).

## Open Questions to Verify for January Draft
- When a slot on a wheel is removed (Pharm I slots 6 and 12), do staff step across the active wheel list in order, or keep original slot numbers for reference?
- When staff headcount doesn't match active wheel slots (e.g., extra staff, relief/OJT, or mid-cycle moves), how should overflow/unmatched staff be prioritized using historical stint data?