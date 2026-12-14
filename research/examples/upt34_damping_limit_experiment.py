from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.one_time_field.upt34_damping_limit import compare_at_state


def main():
    result = compare_at_state()
    print("UPT-34 — High-Damping Approximation Audit")
    print("alpha | precession/damping | residual/full | direction error (rad)")
    for row in result["rows"]:
        print(f"{row['alpha']:6g} | {row['precession_to_damping_ratio']:18.8g} | "
              f"{row['relative_residual_to_full']:13.8g} | "
              f"{row['direction_error_rad']:20.8g}")
    print(result["interpretation"])
    print("No empirical validation is claimed.")


if __name__ == "__main__":
    main()
