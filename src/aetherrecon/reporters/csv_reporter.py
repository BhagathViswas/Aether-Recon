import csv
from typing import List
from ..model.asset import Asset

def write_csv(assets: List[Asset], path: str = "report.csv"):
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["identifier","asset_type","score","discovered_by","metadata"])
        for a in assets:
            w.writerow([a.identifier, a.asset_type, a.score, ",".join(a.discovered_by), str(a.metadata or "")])
