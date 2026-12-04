"""Generate independent artificial STACK assessment data.

No institutional data, fitted models or empirical distributions
are used by this generator.
"""

from pathlib import Path
import json
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "data/synthetic/demo"
OUTPUT.mkdir(parents=True, exist_ok=True)

SEED = 42
N_STUDENTS = 500
rng = np.random.default_rng(SEED)

CATEGORIES = [
    "reading_error",
    "comprehension_error",
    "transformation_error",
    "process_skill_error",
    "encoding_error",
]

# Independent, illustrative design parameters.
QUESTIONS = {
    "Q. 1": {
        "topic": "Linear equations",
        "difficulty": -0.8,
        "error_weights": [0.10, 0.35, 0.25, 0.20, 0.10],
    },
    "Q. 2": {
        "topic": "Distance between points",
        "difficulty": -0.3,
        "error_weights": [0.05, 0.20, 0.30, 0.35, 0.10],
    },
    "Q. 3": {
        "topic": "Equation of a circle",
        "difficulty": 0.2,
        "error_weights": [0.05, 0.30, 0.35, 0.20, 0.10],
    },
    "Q. 4": {
        "topic": "Intersection of curves",
        "difficulty": 1.0,
        "error_weights": [0.05, 0.25, 0.40, 0.25, 0.05],
    },
    "Q. 5": {
        "topic": "Parametric equations",
        "difficulty": 0.6,
        "error_weights": [0.10, 0.25, 0.35, 0.15, 0.15],
    },
    "Q. 6": {
        "topic": "Coordinate transformations",
        "difficulty": 0.4,
        "error_weights": [0.05, 0.20, 0.25, 0.25, 0.25],
    },
}


def sigmoid(x):
    return 1.0 / (1.0 + np.exp(-x))


def generate():
    records = []

    for i in range(1, N_STUDENTS + 1):
        student_id = f"DEMO_{i:04d}"

        # Persistent fictional student ability.
        ability = rng.normal(0, 1)

        for question, config in QUESTIONS.items():

            difficulty = config["difficulty"]

            probability = sigmoid(
                ability - difficulty
            )

            # Simulated achievement on four scoring units.
            grade = float(
                rng.binomial(4, probability) / 4
            )

            errors = dict.fromkeys(CATEGORIES, 0)

            if grade < 1.0:

                # Lower grades tend to involve more errors.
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
                "response_id": (
                    f"{student_id}_{question[-1]}"
                ),
                "student_id": student_id,
                "question": question,
                "question_topic": config["topic"],
                "grade": grade,
                **errors,
                "is_artificial": True,
                "dataset_source": "independent_simulation",
            })

    return pd.DataFrame(records)


def validate(df):

    assert len(df) == N_STUDENTS * len(QUESTIONS)

    assert df["student_id"].nunique() == N_STUDENTS

    assert df["question"].nunique() == len(QUESTIONS)

    assert df["response_id"].is_unique

    assert not df.isna().any().any()

    assert df["grade"].between(0, 1).all()

    assert df[CATEGORIES].isin([0, 1]).all().all()

    assert not df.duplicated(
        ["student_id", "question"]
    ).any()

    error_count = df[CATEGORIES].sum(axis=1)

    assert (error_count[df.grade == 1] == 0).all()

    assert (error_count[df.grade < 1] >= 1).all()

    assert df["is_artificial"].all()

    print("All validation checks passed.")


def main():

    df = generate()
    validate(df)

    df.to_parquet(
        OUTPUT / "demo_assessments.parquet",
        index=False,
    )

    df.to_csv(
        OUTPUT / "demo_assessments.csv",
        index=False,
    )

    metadata = {
        "dataset_name": "STACK Artificial Demo Dataset",
        "dataset_type": "independent_artificial_simulation",
        "version": "1.0.0",
        "random_seed": SEED,
        "students": N_STUDENTS,
        "questions": len(QUESTIONS),
        "records": len(df),
        "full_credit_records": int(
            (df.grade == 1).sum()
        ),
        "below_full_credit_records": int(
            (df.grade < 1).sum()
        ),
        "contains_real_student_data": False,
        "trained_on_real_data": False,
        "question_parameters": QUESTIONS,
        "error_categories": CATEGORIES,
        "intended_use": (
            "Databricks architecture demonstration "
            "and conversational analytics evaluation"
        ),
    }

    (OUTPUT / "metadata.json").write_text(
        json.dumps(metadata, indent=2),
        encoding="utf-8",
    )

    print("\nDATASET OVERVIEW")
    print(df.shape)
    print(df.head().to_string(index=False))

    print("\nGRADE DISTRIBUTION")
    print(df.grade.value_counts().sort_index())

    print("\nQUESTION PERFORMANCE")
    print(
        df.groupby("question").grade.agg(
            ["count", "mean", "std", "min", "max"]
        ).round(4)
    )

    print("\nERROR CATEGORY PREVALENCE (%)")
    incorrect = df[df.grade < 1]
    print(
        (incorrect[CATEGORIES].mean() * 100).round(2)
    )

    print("\nMETADATA")
    print(json.dumps(metadata, indent=2))

    print(f"\nFiles saved to: {OUTPUT}")


if __name__ == "__main__":
    main()
