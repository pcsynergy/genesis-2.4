"""UPT-30 independent-data contract tests."""
import unittest
from research.one_time_field.upt30_measurement_gate import validate_records

META = {
    "source_description": "independently acquired laboratory trajectory",
    "instrument": "calibrated optical tracker",
    "calibration_procedure": "reference-grid calibration before acquisition",
    "state_mapping": "predefined normalized damage and coherence proxies",
    "topology_source": "physical adjacency recorded before analysis",
    "units": {
        "time_s": "s", "damage": "dimensionless",
        "coherence": "dimensionless",
    },
    "preregistration_id": "protocol-v1",
    "independent_acquisition": True,
}


def rows():
    output = []
    for t, split in ((0, "train"), (1, "train"), (2, "test"), (3, "test")):
        for node in ("A", "B", "C"):
            output.append({
                "time_s": str(t), "node_id": node,
                "damage": "0.4", "coherence": "0.6",
                "sigma_damage": "0.02", "sigma_coherence": "0.03",
                "split": split, "session_id": "session-01",
            })
    return output


class UPT30MeasurementGateTests(unittest.TestCase):
    def test_accepts_well_formed_independent_dataset(self):
        result = validate_records(rows(), META)
        self.assertTrue(result["valid"])
        self.assertEqual(result["node_count"], 3)
        self.assertEqual(result["train_time_points"], 2)
        self.assertEqual(result["test_time_points"], 2)
        self.assertFalse(result["physical_validation"])

    def test_rejects_model_generated_data(self):
        metadata = dict(META, independent_acquisition=False)
        with self.assertRaisesRegex(ValueError, "independently acquired"):
            validate_records(rows(), metadata)

    def test_rejects_missing_provenance(self):
        metadata = dict(META)
        metadata.pop("calibration_procedure")
        with self.assertRaisesRegex(ValueError, "calibration_procedure"):
            validate_records(rows(), metadata)

    def test_rejects_time_leakage(self):
        data = rows()
        for row in data:
            if row["time_s"] == "2" and row["node_id"] == "A":
                row["split"] = "train"
        with self.assertRaisesRegex(ValueError, "strictly after"):
            validate_records(data, META)

    def test_rejects_incomplete_node_sampling(self):
        data = rows()
        data = [r for r in data if not (r["time_s"] == "1" and r["node_id"] == "C")]
        with self.assertRaisesRegex(ValueError, "same complete node set"):
            validate_records(data, META)

    def test_rejects_invalid_uncertainty_and_state(self):
        data = rows()
        data[0]["sigma_damage"] = "0"
        with self.assertRaisesRegex(ValueError, "uncertainties"):
            validate_records(data, META)
        data = rows()
        data[0]["coherence"] = "1.2"
        with self.assertRaisesRegex(ValueError, "state bounds"):
            validate_records(data, META)

    def test_rejects_too_few_nodes_and_no_holdout(self):
        data = [r for r in rows() if r["node_id"] != "C"]
        with self.assertRaisesRegex(ValueError, "at least three"):
            validate_records(data, META)
        data = rows()
        for row in data:
            row["split"] = "train"
        with self.assertRaisesRegex(ValueError, "each split"):
            validate_records(data, META)


if __name__ == "__main__":
    unittest.main()
