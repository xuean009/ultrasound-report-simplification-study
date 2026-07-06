#!/usr/bin/env python
"""Generate synthetic test data for the public repository."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd


def bounded_round(values, low=1, high=7):
    return np.clip(np.rint(values), low, high).astype(int)


def generate(output_dir: Path, seed: int = 20260706) -> None:
    rng = np.random.default_rng(seed)
    output_dir.mkdir(parents=True, exist_ok=True)

    n_ai, n_standard = 335, 285
    groups = np.array(["AI-simplified"] * n_ai + ["Standard"] * n_standard)
    n = len(groups)
    centers = rng.choice(["Sichuan Cancer", "Integrative Medicine", "Liangshan"], size=n, p=[175/620, 191/620, 254/620])
    age = np.clip(rng.normal(43, 13, size=n).round(), 3, 83).astype(int)
    sex = rng.choice(["Female", "Male"], size=n, p=[0.62, 0.38])
    education = rng.choice([
        "Middle school or lower",
        "High school or vocational school",
        "Associate degree",
        "Bachelor's degree",
        "Master's degree or higher",
    ], size=n, p=[0.30, 0.21, 0.21, 0.24, 0.04])
    higher = np.isin(education, ["Associate degree", "Bachelor's degree", "Master's degree or higher"]).astype(int)

    ai = groups == "AI-simplified"
    workload_base = np.where(ai, 1.8, 4.8) + rng.normal(0, 0.8, size=n)
    comp_base = np.where(ai, 6.0, 3.5) + rng.normal(0, 0.8, size=n)
    perc_base = np.where(ai, 6.0, 3.4) + rng.normal(0, 0.9, size=n)
    reading_time = np.clip(np.where(ai, 2.3, 2.1) + rng.normal(0, 0.9, size=n), 0.5, 8.0)

    data = pd.DataFrame({
        "record_id": [f"P{i+1:04d}" for i in range(n)],
        "report_code": [f"{10000+i:05d}" for i in range(n)],
        "group": groups,
        "center": centers,
        "age": age,
        "sex": sex,
        "education": education,
        "higher_education": higher,
        "head_neck": rng.binomial(1, 0.21, size=n),
        "chest": rng.binomial(1, 0.16, size=n),
        "upper_abdomen": rng.binomial(1, 0.30, size=n),
        "gastrointestinal": rng.binomial(1, 0.01, size=n),
        "urinary": rng.binomial(1, 0.22, size=n),
        "gynecologic": rng.binomial(1, 0.16, size=n),
        "cardiac": rng.binomial(1, 0.13, size=n),
        "vascular": rng.binomial(1, 0.06, size=n),
        "musculoskeletal": rng.binomial(1, 0.01, size=n),
        "other_site": rng.binomial(1, 0.05, size=n),
        "mental_demand": bounded_round(workload_base + rng.normal(0, 0.35, size=n)),
        "frustration": bounded_round(workload_base + rng.normal(0, 0.35, size=n)),
        "effort": bounded_round(workload_base + rng.normal(0, 0.35, size=n)),
        "clarity": bounded_round(comp_base + rng.normal(0, 0.35, size=n)),
        "readability": bounded_round(comp_base + rng.normal(0, 0.35, size=n)),
        "comprehensibility": bounded_round(comp_base + rng.normal(0, 0.35, size=n)),
        "helpfulness": bounded_round(perc_base + rng.normal(0, 0.35, size=n)),
        "informativeness": bounded_round(perc_base + rng.normal(0, 0.35, size=n)),
        "trust": bounded_round(perc_base + rng.normal(0, 0.45, size=n)),
        "reading_time_min": reading_time.round(1),
    })
    data.to_csv(output_dir / "patient_evaluations_simulated.csv", index=False)

    n_reports = 356
    expert = pd.DataFrame({
        "expert_report_id": [f"E{i+1:04d}" for i in range(n_reports)],
        "factual_error_severity": rng.choice([0, 1, 2, 3], size=n_reports, p=[0.978, 0.012, 0.008, 0.002]),
        "omission_severity": rng.choice([0, 1, 2, 3], size=n_reports, p=[0.994, 0.003, 0.002, 0.001]),
        "unsupported_addition_severity": rng.choice([0, 1, 2, 3], size=n_reports, p=[0.829, 0.110, 0.050, 0.011]),
        "terminology_simplification": np.clip(np.rint(rng.normal(6.8, 0.4, size=n_reports)), 1, 7).astype(int),
        "clinical_usefulness": rng.choice([1, 2, 3, 4, 5], size=n_reports, p=[0.01, 0.03, 0.09, 0.32, 0.55]),
        "overall_quality": rng.choice([1, 2, 3, 4, 5], size=n_reports, p=[0.01, 0.04, 0.10, 0.35, 0.50]),
    })
    expert.to_csv(output_dir / "expert_consensus_simulated.csv", index=False)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, default=Path("data/simulated"))
    parser.add_argument("--seed", type=int, default=20260706)
    args = parser.parse_args()
    generate(args.output_dir, args.seed)


if __name__ == "__main__":
    main()
