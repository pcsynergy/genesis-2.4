"""UPT-30: independent-measurement dataset contract and validation gate.

This module validates externally acquired node trajectories before any UPT fit.
It deliberately does not infer physical meaning from column names or generate
observations. A dataset passing this gate is structurally admissible, not
evidence that UPT is physically correct.
"""
import csv
import math
from collections import defaultdict
from pathlib import Path

REQUIRED_COLUMNS = (
    "time_s", "node_id", "damage", "coherence",
    "sigma_damage", "sigma_coherence", "split", "session_id",
)
REQUIRED_METADATA = (
    "source_description", "instrument", "calibration_procedure",
    "state_mapping", "topology_source", "units",
    "preregistration_id", "independent_acquisition",
)


def validate_records(records, metadata):
    """Validate long-form repeated measurements and their provenance metadata.

    Expected state variables are dimensionless and bounded in [0, 1].
    Uncertainties are positive one-standard-deviation values in the same units.
    Split labels must be time-ordered (train before test) to prevent leakage.
    """
    if metadata.get("independent_acquisition") is False:
        raise ValueError("data must be independently acquired, not model-generated")
    missing_meta = [key for key in REQUIRED_METADATA
                    if key not in metadata or metadata.get(key) is None or metadata.get(key) == ""]
    if missing_meta:
        raise ValueError("missing provenance metadata: " + ", ".join(missing_meta))
    if metadata.get("independent_acquisition") is not True:
        raise ValueError("data must be independently acquired, not model-generated")
    if metadata.get("units") != {
        "time_s": "s", "damage": "dimensionless",
        "coherence": "dimensionless",
    }:
        raise ValueError("units must explicitly declare seconds and dimensionless states")
    if not records:
        raise ValueError("dataset contains no measurement rows")

    seen = set()
    times_by_split = defaultdict(set)
    nodes_by_time = defaultdict(set)
    sessions = set()
    parsed = []
    for index, row in enumerate(records, start=2):
        missing = [key for key in REQUIRED_COLUMNS if key not in row]
        if missing:
            raise ValueError(f"row {index} missing columns: {', '.join(missing)}")
        try:
            time_s = float(row["time_s"])
            damage = float(row["damage"])
            coherence = float(row["coherence"])
            sigma_damage = float(row["sigma_damage"])
            sigma_coherence = float(row["sigma_coherence"])
        except (TypeError, ValueError):
            raise ValueError(f"row {index} contains a nonnumeric measurement")
        values = (time_s, damage, coherence, sigma_damage, sigma_coherence)
        if not all(math.isfinite(value) for value in values):
            raise ValueError(f"row {index} contains a non-finite value")
        if time_s < 0 or not 0 <= damage <= 1 or not 0 <= coherence <= 1:
            raise ValueError(f"row {index} violates time or state bounds")
        if sigma_damage <= 0 or sigma_coherence <= 0:
            raise ValueError(f"row {index} uncertainties must be positive")
        node = str(row["node_id"]).strip()
        session = str(row["session_id"]).strip()
        split = str(row["split"]).strip().lower()
        if not node or not session or split not in ("train", "test"):
            raise ValueError(f"row {index} has invalid node, session, or split")
        key = (session, time_s, node)
        if key in seen:
            raise ValueError(f"duplicate measurement for session/time/node: {key}")
        seen.add(key)
        nodes_by_time[(session, time_s)].add(node)
        times_by_split[split].add(time_s)
        sessions.add(session)
        parsed.append({
            "time_s": time_s, "node_id": node, "damage": damage,
            "coherence": coherence, "sigma_damage": sigma_damage,
            "sigma_coherence": sigma_coherence, "split": split,
            "session_id": session,
        })

    if len(sessions) != 1:
        raise ValueError("one session per validation dataset is required")
    node_sets = list(nodes_by_time.values())
    if not node_sets or len(set(frozenset(nodes) for nodes in node_sets)) != 1:
        raise ValueError("every sampled time must contain the same complete node set")
    node_count = len(node_sets[0])
    if node_count < 3:
        raise ValueError("at least three observed nodes are required")
    train_times = sorted(times_by_split["train"])
    test_times = sorted(times_by_split["test"])
    if len(train_times) < 2 or len(test_times) < 2:
        raise ValueError("at least two distinct time points are required in each split")
    if max(train_times) >= min(test_times):
        raise ValueError("test observations must occur strictly after training observations")
    if len(times_by_split["train"] | times_by_split["test"]) != (
        len(times_by_split["train"]) + len(times_by_split["test"])
    ):
        raise ValueError("a timestamp cannot appear in both train and test")

    parsed.sort(key=lambda item: (item["time_s"], item["node_id"]))
    return {
        "valid": True,
        "row_count": len(parsed),
        "node_count": node_count,
        "train_time_points": len(train_times),
        "test_time_points": len(test_times),
        "session_id": next(iter(sessions)),
        "time_range_s": (parsed[0]["time_s"], parsed[-1]["time_s"]),
        "independent_acquisition": True,
        "fit_authorized": True,
        "physical_validation": False,
        "limitations": (
            "Structural data-quality gate only; state mapping, topology, "
            "model adequacy, and independent replication require separate review."
        ),
    }


def load_and_validate_csv(path, metadata):
    """Read a CSV file and apply the UPT-30 structural/provenance gate."""
    with Path(path).open("r", newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames is None or any(
            name not in reader.fieldnames for name in REQUIRED_COLUMNS
        ):
            raise ValueError("CSV header does not contain all required columns")
        return validate_records(list(reader), metadata)
