"""Read W4 samples without modifying the original data or running a new solver."""
import csv
from pathlib import Path

path = Path(__file__).resolve().parents[2]/'notes/validation/w4_metric_waveform.csv'
with path.open(newline='') as f:
    rows=list(csv.DictReader(f))
print(len(rows),'samples')
for field in ('K','tidal_radial_q','tidal_transverse_q','tidal_radial_total','tidal_transverse_total'):
    peak=max(rows,key=lambda row:abs(float(row[field])))
    print(f"{field:24} t={float(peak['t']):g}   {float(peak[field]):+.8e}")
