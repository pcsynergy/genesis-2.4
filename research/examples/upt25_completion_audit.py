"""Print the UPT-25 research closure and evidence audit."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.one_time_field.upt25_completion_audit import completion_audit


def main():
    audit = completion_audit()
    print("UPT-25: research closure and evidence audit")
    for item in audit["milestones"]:
        print(f'{item["id"]}: {item["status"]} — {item["claim"]}')
        print(f'  Evidence: {item["evidence"]}')
        print(f'  Limitation: {item["limitation"]}')
    print("Negative result(s):", ", ".join(audit["negative_results"]))
    print("Empirically validated:", audit["empirically_validated"])
    print("Physical theory complete:", audit["physical_theory_complete"])
    print("Decision:", audit["decision"])
    print("Unresolved requirements:")
    for item in audit["unresolved_physical_requirements"]:
        print(" -", item)


if __name__ == "__main__":
    main()
