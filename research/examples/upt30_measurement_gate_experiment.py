"""Demonstrate UPT-30 validation on a clearly labeled fixture, not real data."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.one_time_field.upt30_measurement_gate import validate_records

metadata = {
    "source_description": "synthetic software fixture used only to test the validator",
    "instrument": "not applicable — fixture only",
    "calibration_procedure": "not applicable — fixture only",
    "state_mapping": "test values only; no physical interpretation",
    "topology_source": "test fixture adjacency",
    "units": {
        "time_s": "s", "damage": "dimensionless",
        "coherence": "dimensionless",
    },
    "preregistration_id": "UPT-30-software-fixture",
    "independent_acquisition": False,
}

records = []
for time_s, split in ((0, "train"), (1, "train"), (2, "test"), (3, "test")):
    for node_id in ("A", "B", "C"):
        records.append({
            "time_s": time_s, "node_id": node_id,
            "damage": 0.4, "coherence": 0.6,
            "sigma_damage": 0.02, "sigma_coherence": 0.03,
            "split": split, "session_id": "fixture-session",
        })

if __name__ == "__main__":
    print("UPT-30 — Independent Measurement Gate")
    try:
        print(validate_records(records, metadata))
    except ValueError as error:
        print("Expected rejection of synthetic fixture:", error)
    print("No synthetic fixture is admitted as independent physical data.")
