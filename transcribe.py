"""Optional helper: transcribe sheets 'Fig 3b', 'Fig 3c', 'Fig 3d' of the Source Data workbook
(41467_2022_30901_MOESM5_ESM.xlsx, kept in sources/) into the repo's CSV. Needs openpyxl.
The sheets have no header row: every row is data (201 rows x 31 columns per sheet)."""
import csv
import sys
from pathlib import Path

import openpyxl

HERE = Path(__file__).resolve().parent
XLSX = HERE / "sources" / "41467_2022_30901_MOESM5_ESM.xlsx"
OUT = HERE / (HERE.name + ".csv")

wb = openpyxl.load_workbook(XLSX, data_only=True, read_only=True)
with open(OUT, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["sheet", "row"] + [f"col{j:02d}" for j in range(1, 32)])
    for sheet in ("Fig 3b", "Fig 3c", "Fig 3d"):
        for i, row in enumerate(wb[sheet].iter_rows(values_only=True), start=1):
            assert len(row) == 31 and all(isinstance(x, (int, float)) for x in row), (sheet, i)
            w.writerow([sheet, i] + [repr(float(x)) for x in row])
print("wrote", OUT)
