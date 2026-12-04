import pandas as pd

from services.synthetic_service import (
    generate_dataset,
    load_demo_dataset,
    validate_dataset,
    error_profile,
)


def main():

    original = load_demo_dataset()

    generated = generate_dataset(
        n_students=500,
        seed=42,
    )

    pd.testing.assert_frame_equal(
        original.reset_index(drop=True),
        generated.reset_index(drop=True),
        check_dtype=False,
    )

    print("Original dataset reproduced successfully.")

    for n_students in [100, 500, 1000]:

        df = generate_dataset(n_students, seed=42)

        checks = validate_dataset(df)

        assert len(df) == n_students * 6
        assert checks["Passed"].all()

        print(
            f"{n_students} students: "
            f"{len(df)} records - ALL CHECKS PASSED"
        )

    print("\nERROR PROFILE")
    print(error_profile(generated).to_string(index=False))

    print("\nAll synthetic service tests passed.")


if __name__ == "__main__":
    main()
