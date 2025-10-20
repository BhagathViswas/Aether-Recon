import json
from typing import List
from ..model.asset import Asset

def write_json(assets: List[Asset], path: str = "report.json"):
    serializable = [a.dict() for a in assets]
    with open(path, "w") as fh:
        json.dump({"assets": serializable}, fh, indent=2)
