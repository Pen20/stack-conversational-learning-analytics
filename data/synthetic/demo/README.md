# STACK Artificial Demonstration Dataset

## Purpose

This dataset supports the implementation and evaluation
of a Databricks-based conversational learning analytics
architecture.

## Data provenance

All records are generated through an independent
probabilistic simulation.

No institutional student records, empirical distributions
or previously fitted synthetic data generators are used.

## Generation methodology

- 500 fictional students
- Six illustrative mathematics questions
- 3,000 assessment responses
- Student-specific latent ability
- Question-specific difficulty parameters
- Binomial scoring mechanism
- Multi-label Newman's Error Analysis categories
- Fixed random seed for reproducibility

## Limitations

The simulated relationships are illustrative assumptions
rather than empirically validated educational mechanisms.

The dataset must not be used to draw conclusions about
actual students, instructional effectiveness or real
mathematical misconceptions.

## Reproduction

python src/generate_demo_dataset.py
