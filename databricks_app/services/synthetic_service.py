import json
from pathlib import Path

import numpy as np
import pandas as pd


DATA_DIR = Path(__file__).resolve().parents[1] / "assets/data"


def load_metadata():
    with open(DATA_DIR / "assessment_metadata.json") as f:
        return json.load(f)


METADATA = load_metadata()
QUESTIONS = METADATA["question_parameters"]
CATEGORIES = METADATA["error_categories"]


def load_demo_dataset():
    return pd.read_parquet(
        DATA_DIR / "demo_assessments.parquet"
    )


def load_diagnostics():
    return pd.read_parquet(
        DATA_DIR / "demo_diagnostics.parquet"
    )


def generate_dataset(n_students=500, seed=42):

    if not 1 <= n_students <= 5000:
        raise ValueError("Student count must be between 1 and 5000.")

    rng = np.random.default_rng(seed)
    records = []

    for i in range(1, n_students + 1):

        student_id = f"DEMO_{i:04d}"
        ability = rng.normal(0, 1)

        for question, config in QUESTIONS.items():

            probability = 1.0 / (
                1.0 + np.exp(
                    -(ability - config["difficulty"])
                )
            )

            grade = float(
                rng.binomial(4, probability) / 4
            )

            errors = dict.fromkeys(CATEGORIES, 0)

            if grade < 1.0:

                n_errors = int(
                    np.clip(
                        1 + rng.binomial(
                            3, 0.65 * (1 - grade)
                        ),
                        1,
                        5,
                    )
                )

                selected = rng.choice(
                    CATEGORIES,
                    size=n_errors,
                    replace=False,
                    p=config["error_weights"],
                )

                for category in selected:
                    errors[category] = 1

            records.append({
                "response_id": f"{student_id}_{question[-1]}",
                "student_id": student_id,
                "question": question,
                "question_topic": config["topic"],
                "grade": grade,
                **errors,
                "is_artificial": True,
                "dataset_source": "independent_simulation",
            })

    return pd.DataFrame(records)


def validate_dataset(df):

    error_count = df[CATEGORIES].sum(axis=1)

    checks = {
        "No missing values":
            not df.isna().any().any(),

        "Unique response identifiers":
            df["response_id"].is_unique,

        "Valid grade range":
            df["grade"].between(0, 1).all(),

        "Valid scoring increments":
            df["grade"].isin(
                [0, 0.25, 0.5, 0.75, 1]
            ).all(),

        "Binary error indicators":
            df[CATEGORIES].isin([0, 1]).all().all(),

        "No duplicate student-question pairs":
            not df.duplicated(
                ["student_id", "question"]
            ).any(),

        "Full-credit consistency":
            (error_count[df.grade == 1] == 0).all(),

        "Below-full-credit consistency":
            (error_count[df.grade < 1] >= 1).all(),

        "Complete question coverage":
            (
                df.groupby("student_id")["question"]
                .apply(lambda q: set(q) == set(QUESTIONS))
                .all()
            ),

        "Artificial provenance flags":
            df["is_artificial"].eq(True).all()
            and df["dataset_source"].eq(
                "independent_simulation"
            ).all(),
    }

    return pd.DataFrame([
        {
            "Validation check": name,
            "Passed": bool(passed),
            "Status": "PASS" if passed else "FAIL",
        }
        for name, passed in checks.items()
    ])


def error_profile(df):

    subset = df[df.grade < 1]
    counts = subset[CATEGORIES].sum()

    return pd.DataFrame({
        "Error category": [
            c.replace("_error", "")
             .replace("_", " ")
             .title()
            for c in CATEGORIES
        ],
        "Occurrences": counts.values,
        "Prevalence (%)": (
            counts.values / len(subset) * 100
            if len(subset)
            else np.full(len(CATEGORIES), np.nan)
        ),
    }).sort_values(
        "Prevalence (%)",
        ascending=False,
    )


def question_profile(df):

    result = (
        df.groupby(
            ["question", "question_topic"]
        )["grade"]
        .agg(["count", "mean", "std"])
        .reset_index()
    )

    result["difficulty_index"] = 1 - result["mean"]

    return result
