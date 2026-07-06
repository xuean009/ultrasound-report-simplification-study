#!/usr/bin/env python
"""Run the public statistical analysis on simulated data.

The simulated data are not real participant data. They are included only to
exercise the analysis workflow and output schema.
"""

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

try:
    import statsmodels.api as sm
    from statsmodels.miscmodels.ordinal_model import OrderedModel
except Exception:  # pragma: no cover
    sm = None
    OrderedModel = None


ITEMS = [
    "mental_demand",
    "frustration",
    "effort",
    "clarity",
    "readability",
    "comprehensibility",
    "helpfulness",
    "informativeness",
    "trust",
]


def cronbach_alpha(frame: pd.DataFrame) -> float:
    values = frame.to_numpy(dtype=float)
    item_variances = values.var(axis=0, ddof=1)
    total_variance = values.sum(axis=1).var(ddof=1)
    if total_variance == 0:
        return float("nan")
    n_items = values.shape[1]
    return float(n_items / (n_items - 1) * (1 - item_variances.sum() / total_variance))


def median_iqr(series: pd.Series) -> str:
    q1, q2, q3 = np.percentile(series.dropna().astype(float), [25, 50, 75])
    return f"{q2:.1f} ({q1:.1f}-{q3:.1f})"


def adjusted_ols(data: pd.DataFrame, outcome: str) -> dict:
    if sm is None:
        return {"outcome": outcome, "error": "statsmodels is not installed"}
    x = pd.DataFrame({
        "AI": (data["group"] == "AI-simplified").astype(float),
        "age": data["age"].astype(float),
        "female": (data["sex"] == "Female").astype(float),
        "higher_education": data["higher_education"].astype(float),
    })
    center_dummies = pd.get_dummies(data["center"], prefix="center", drop_first=True, dtype=float)
    x = pd.concat([x, center_dummies], axis=1).astype(float)
    x = sm.add_constant(x, has_constant="add")
    model = sm.OLS(data[outcome].astype(float), x).fit(cov_type="HC3")
    return {
        "outcome": outcome,
        "estimate": float(model.params["AI"]),
        "ci_low": float(model.conf_int().loc["AI", 0]),
        "ci_high": float(model.conf_int().loc["AI", 1]),
        "p_value": float(model.pvalues["AI"]),
    }


def ordinal_model(data: pd.DataFrame, outcome: str) -> dict:
    if OrderedModel is None:
        return {"outcome": outcome, "error": "statsmodels OrderedModel is not installed"}
    x = pd.DataFrame({
        "AI": (data["group"] == "AI-simplified").astype(float),
        "age": data["age"].astype(float),
        "female": (data["sex"] == "Female").astype(float),
        "higher_education": data["higher_education"].astype(float),
    })
    center_dummies = pd.get_dummies(data["center"], prefix="center", drop_first=True, dtype=float)
    x = pd.concat([x, center_dummies], axis=1).astype(float)
    try:
        model = OrderedModel(data[outcome].astype(int), x, distr="logit")
        result = model.fit(method="bfgs", disp=False)
        beta = float(result.params["AI"])
        se = float(result.bse["AI"])
        return {
            "outcome": outcome,
            "odds_ratio": float(np.exp(beta)),
            "ci_low": float(np.exp(beta - 1.96 * se)),
            "ci_high": float(np.exp(beta + 1.96 * se)),
            "p_value": float(2 * stats.norm.sf(abs(beta / se))),
        }
    except Exception as exc:
        return {"outcome": outcome, "error": str(exc)}


def run(patient_path: Path, expert_path: Path, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    patient = pd.read_csv(patient_path)
    expert = pd.read_csv(expert_path)

    patient["workload"] = patient[["mental_demand", "frustration", "effort"]].mean(axis=1)
    patient["comprehension"] = patient[["clarity", "readability", "comprehensibility"]].mean(axis=1)
    patient["perception"] = patient[["helpfulness", "informativeness", "trust"]].mean(axis=1)

    descriptive_rows = []
    for outcome in ["workload", "comprehension", "perception", "reading_time_min"]:
        ai = patient.loc[patient["group"] == "AI-simplified", outcome]
        standard = patient.loc[patient["group"] == "Standard", outcome]
        descriptive_rows.append({
            "outcome": outcome,
            "AI-simplified": median_iqr(ai),
            "Standard": median_iqr(standard),
            "p_value_mann_whitney": float(stats.mannwhitneyu(ai, standard, alternative="two-sided").pvalue),
        })
    pd.DataFrame(descriptive_rows).to_csv(output_dir / "descriptive_summary.csv", index=False)

    adjusted = [adjusted_ols(patient, outcome) for outcome in ["workload", "comprehension", "perception", "reading_time_min"]]
    pd.DataFrame(adjusted).to_csv(output_dir / "adjusted_hc3_summary.csv", index=False)

    ordinal = [ordinal_model(patient, outcome) for outcome in ITEMS]
    pd.DataFrame(ordinal).to_csv(output_dir / "ordinal_item_summary.csv", index=False)

    expert_rows = []
    for column in ["factual_error_severity", "omission_severity", "unsupported_addition_severity"]:
        any_issue = (expert[column] > 0).sum()
        expert_rows.append({
            "measure": column,
            "reports_with_any_issue": int(any_issue),
            "percentage": float(100 * any_issue / len(expert)),
        })
    pd.DataFrame(expert_rows).to_csv(output_dir / "expert_safety_summary.csv", index=False)

    results = {
        "n_patient_rows": int(len(patient)),
        "n_expert_rows": int(len(expert)),
        "group_counts": patient["group"].value_counts().to_dict(),
        "cronbach_alpha": {
            "workload": cronbach_alpha(patient[["mental_demand", "frustration", "effort"]]),
            "comprehension": cronbach_alpha(patient[["clarity", "readability", "comprehensibility"]]),
            "perception": cronbach_alpha(patient[["helpfulness", "informativeness", "trust"]]),
        },
    }
    (output_dir / "analysis_results.json").write_text(json.dumps(results, indent=2), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--patient-data", type=Path, required=True)
    parser.add_argument("--expert-data", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, default=Path("outputs"))
    args = parser.parse_args()
    run(args.patient_data, args.expert_data, args.output_dir)


if __name__ == "__main__":
    main()
