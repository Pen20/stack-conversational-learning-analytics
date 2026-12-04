from pathlib import Path
import pandas as pd
import json

OUTPUT_DIR = Path("data/synthetic/demo/diagnostics")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

QUESTIONS = {
    "Q. 1": {
        "topic": "Linear equations",
        "text": "Solve 3x - 5 = 10 for x.",
        "answer": "x = 5"
    },
    "Q. 2": {
        "topic": "Distance between points",
        "text": "Calculate the Euclidean distance between A(1,2) and B(4,6).",
        "answer": "d = sqrt(3^2 + 4^2) = 5"
    },
    "Q. 3": {
        "topic": "Equation of a circle",
        "text": "Find the equation of a circle with centre (2,-3) and radius 4.",
        "answer": "(x-2)^2 + (y+3)^2 = 16"
    },
    "Q. 4": {
        "topic": "Intersection of curves",
        "text": "Find all intersection points of y=x^2 and y=x+2.",
        "answer": "(-1,1) and (2,4)"
    },
    "Q. 5": {
        "topic": "Parametric equations",
        "text": "Eliminate t from x=2t+1 and y=t-3.",
        "answer": "y=(x-7)/2"
    },
    "Q. 6": {
        "topic": "Coordinate transformations",
        "text": "Rotate P(3,2) anticlockwise by 90 degrees about the origin.",
        "answer": "P'=(-2,3)"
    }
}

# Each case contains:
# category, response, summary, explanation,
# possible misconception, pedagogical recommendation.

CASES = {
    "Q. 1": [
        (
            "Reading",
            "3x + 5 = 10; x = 5/3",
            "Misreading the subtraction sign",
            "The original minus sign is replaced by a plus sign. "
            "The subsequent algebra solves a different equation.",
            "Difficulty distinguishing mathematical signs",
            "Ask learners to read and transcribe equations before solving."
        ),
        (
            "Comprehension",
            "3x - 5 = 10",
            "Restating the equation without solving",
            "The response repeats the given equation without identifying "
            "the value of x. This may indicate misunderstanding of the task.",
            "Unclear meaning of solving an equation",
            "Explain what a solution represents and verify it by substitution."
        ),
        (
            "Transformation",
            "3x = 10 - 5; x = 5/3",
            "Incorrect inverse operation",
            "Removing -5 requires adding 5 to both sides, "
            "rather than subtracting 5 from the right-hand side.",
            "Incorrect understanding of equation equivalence",
            "Use balance-scale representations of inverse operations."
        ),
        (
            "Process Skill",
            "3x = 15; x = 6",
            "Incorrect division",
            "The equation is correctly transformed to 3x=15, "
            "but 15 divided by 3 is 5, not 6.",
            "Possible arithmetic calculation difficulty",
            "Practise division and verify solutions by substitution."
        ),
        (
            "Encoding",
            "3x=15; x=5; final answer: 15",
            "Incorrect reporting of the final answer",
            "The working identifies x=5, but the reported answer "
            "is the intermediate value 15.",
            "Difficulty distinguishing intermediate and final results",
            "Require learners to identify and check the requested variable."
        )
    ],

    "Q. 2": [
        (
            "Reading",
            "A(1,2), B(4,5); d=sqrt(18)",
            "Incorrect transcription of coordinates",
            "The second coordinate of B is read as 5 instead of 6, "
            "leading to a distance for a different pair of points.",
            "Difficulty accurately reading coordinate pairs",
            "Use coordinate-reading and transcription exercises."
        ),
        (
            "Comprehension",
            "B-A=(3,4)",
            "Confusing displacement with distance",
            "The displacement vector is correct, but the requested "
            "Euclidean distance is a scalar.",
            "Confusion between vectors and scalar magnitudes",
            "Compare displacement vectors with their lengths graphically."
        ),
        (
            "Transformation",
            "d=3+4=7",
            "Using Manhattan instead of Euclidean distance",
            "The response adds coordinate differences rather than "
            "using the square root of their squared sum.",
            "Confusion between different distance metrics",
            "Derive the Euclidean distance formula using Pythagoras."
        ),
        (
            "Process Skill",
            "d=sqrt(9+16)=sqrt(24)",
            "Incorrect arithmetic",
            "The formula and squared differences are correct, "
            "but 9+16 equals 25, not 24.",
            "Possible arithmetic calculation difficulty",
            "Use stepwise calculations and numerical verification."
        ),
        (
            "Encoding",
            "d=sqrt(25)=5; final answer: 25",
            "Reporting squared distance",
            "The correct distance appears in the working, "
            "but the final answer reports its square.",
            "Confusion between intermediate and final quantities",
            "Ask learners to label the squared distance and distance."
        )
    ],

    "Q. 3": [
        (
            "Reading",
            "(x-2)^2+(y-3)^2=16; centre=(2,3)",
            "Misreading the negative centre coordinate",
            "The centre is transcribed as (2,3) instead of (2,-3).",
            "Difficulty reading signed coordinates",
            "Practise identifying signed coordinates on a Cartesian plane."
        ),
        (
            "Comprehension",
            "Centre=(2,-3); radius=4",
            "Reporting parameters instead of an equation",
            "The response identifies the given parameters but does "
            "not construct the requested circle equation.",
            "Unclear distinction between parameters and equations",
            "Connect geometric descriptions to algebraic representations."
        ),
        (
            "Transformation",
            "(x-2)^2+(y+3)^2=4",
            "Using radius instead of squared radius",
            "The standard circle equation requires r squared "
            "on the right-hand side.",
            "Misunderstanding the standard circle equation",
            "Derive the circle equation from the distance formula."
        ),
        (
            "Process Skill",
            "(x-2)^2+(y+3)^2=8; 4^2=8",
            "Incorrect squaring",
            "The equation structure is correct, but 4 squared "
            "equals 16 rather than 8.",
            "Possible confusion between squaring and doubling",
            "Practise powers and compare squaring with multiplication by two."
        ),
        (
            "Encoding",
            "Correct working: (x-2)^2+(y+3)^2=16; "
            "final answer: (x-2)^2+(y+3)^2",
            "Omitting equality in the final equation",
            "The final expression omits the equality and right-hand "
            "side required to define the circle.",
            "Difficulty communicating complete mathematical equations",
            "Use a final-answer checklist for mathematical notation."
        )
    ],

    "Q. 4": [
        (
            "Reading",
            "y=x^2 and y=x-2; x^2=x-2",
            "Misreading the constant sign",
            "The second curve is transcribed with -2 rather than +2.",
            "Difficulty accurately reading algebraic expressions",
            "Require accurate transcription before solving simultaneous equations."
        ),
        (
            "Comprehension",
            "x=-1 or x=2",
            "Providing only horizontal coordinates",
            "The x-values are correct, but intersection points "
            "require both x and y coordinates.",
            "Incomplete understanding of intersection points",
            "Use graphs to connect solutions with ordered coordinate pairs."
        ),
        (
            "Transformation",
            "x^2+x+2=0",
            "Incorrect rearrangement of the intersection equation",
            "Equating the curves gives x^2=x+2, which rearranges "
            "to x^2-x-2=0.",
            "Difficulty maintaining equation equivalence",
            "Practise moving terms while preserving equality."
        ),
        (
            "Process Skill",
            "x^2-x-2=0; (x-1)(x+2)=0",
            "Incorrect quadratic factorisation",
            "The proposed factors expand to x^2+x-2. "
            "The correct factors are (x-2)(x+1).",
            "Difficulty checking quadratic factors",
            "Verify factorisations by expanding the resulting product."
        ),
        (
            "Encoding",
            "x=-1,y=1; x=2,y=4; "
            "final answer: (1,-1),(4,2)",
            "Reversing coordinate order",
            "The working identifies the correct coordinates, "
            "but the final ordered pairs reverse x and y.",
            "Difficulty encoding ordered pairs",
            "Practise reporting points consistently in (x,y) order."
        )
    ],

    "Q. 5": [
        (
            "Reading",
            "x=2t-1; y=t-3; y=(x-5)/2",
            "Misreading the constant in the parametric equation",
            "The first equation is transcribed with -1 rather than +1.",
            "Difficulty reading signed constants",
            "Practise transcribing parametric equations before manipulation."
        ),
        (
            "Comprehension",
            "t=0 gives (1,-3); t=1 gives (3,-2)",
            "Generating points instead of eliminating the parameter",
            "The points are valid, but the task requires an equation "
            "relating x and y without t.",
            "Unclear meaning of parameter elimination",
            "Compare parametric representations with Cartesian equations."
        ),
        (
            "Transformation",
            "t=x-1; y=x-4",
            "Incorrect isolation of the parameter",
            "Solving x=2t+1 requires dividing x-1 by 2.",
            "Difficulty applying inverse operations",
            "Practise isolating variables before substitution."
        ),
        (
            "Process Skill",
            "t=(x-1)/2; y=(x-1)/2-3=(x-4)/2",
            "Incorrect fraction simplification",
            "Subtracting 3 requires subtracting 6 from the numerator, "
            "giving (x-7)/2.",
            "Difficulty combining fractions and integers",
            "Practise common-denominator calculations."
        ),
        (
            "Encoding",
            "Working: y=(x-7)/2; final answer: (x-7)/2",
            "Omitting the dependent variable",
            "The working establishes the Cartesian equation, "
            "but the final answer is only an expression.",
            "Difficulty reporting complete equations",
            "Require final answers to include both related variables."
        )
    ],

    "Q. 6": [
        (
            "Reading",
            "Rotate P(3,2) clockwise; P'=(2,-3)",
            "Misreading the rotation direction",
            "The response performs a clockwise rotation, "
            "although the question specifies anticlockwise rotation.",
            "Difficulty distinguishing directional terminology",
            "Use diagrams showing clockwise and anticlockwise rotations."
        ),
        (
            "Comprehension",
            "P'=(-3,-2)",
            "Applying a half-turn instead of a quarter-turn",
            "The resulting point corresponds to a 180-degree rotation "
            "rather than a 90-degree rotation.",
            "Confusion between rotation angles",
            "Visualise quarter-turns and half-turns on coordinate grids."
        ),
        (
            "Transformation",
            "Rule: (x,y)->(y,x); P'=(2,3)",
            "Using reflection instead of rotation",
            "Swapping coordinates without changing a sign represents "
            "reflection across y=x, not a 90-degree rotation.",
            "Confusion between reflection and rotation",
            "Compare transformation rules and their geometric effects."
        ),
        (
            "Process Skill",
            "Rule: (x,y)->(-y,x); P'=(-3,2)",
            "Incorrect substitution into the rotation rule",
            "The stated rule is correct, but substituting x=3 and y=2 "
            "should produce (-2,3).",
            "Difficulty substituting coordinates into a transformation rule",
            "Use labelled coordinate substitution exercises."
        ),
        (
            "Encoding",
            "x'=-2; y'=3; final answer: (3,-2)",
            "Incorrect ordering of transformed coordinates",
            "The working obtains the correct transformed coordinates, "
            "but the final ordered pair reverses them.",
            "Difficulty reporting ordered coordinate pairs",
            "Check the coordinate order against the transformed point."
        )
    ]
}

records = []

for question, cases in CASES.items():
    question_info = QUESTIONS[question]

    for index, case in enumerate(cases, start=1):
        category, response, summary, explanation, misconception, recommendation = case

        records.append({
            "diagnostic_id": f"DIAG_Q{question[-1]}_{index:02d}",
            "question": question,
            "question_topic": question_info["topic"],
            "question_text": question_info["text"],
            "response": response,
            "right_answer": question_info["answer"],
            "error_category": category,
            "error_summary": summary,
            "llm_response": explanation,
            "misconception": misconception,
            "pedagogical_recommendation": recommendation,
            "annotation_source": "llm_authored_illustrative_case",
            "validation_status": "pending_expert_review",
            "is_artificial": True,
            "dataset_source": "independent_illustrative_diagnostics"
        })

df = pd.DataFrame(records)

# Structural validation
assert len(df) == 30
assert df["diagnostic_id"].is_unique
assert not df.isna().any().any()
assert df["question"].nunique() == 6
assert df["error_category"].nunique() == 5
assert df.groupby("question").size().eq(5).all()
assert df.groupby("error_category").size().eq(6).all()
assert df.is_artificial.all()

# Validate alignment with existing assessment topics
assessments = pd.read_parquet(
    "data/synthetic/demo/demo_assessments.parquet"
)

expected_topics = set(
    assessments[["question", "question_topic"]]
    .drop_duplicates()
    .itertuples(index=False, name=None)
)

actual_topics = set(
    df[["question", "question_topic"]]
    .drop_duplicates()
    .itertuples(index=False, name=None)
)

assert actual_topics == expected_topics

# Export
df.to_csv(
    OUTPUT_DIR / "demo_diagnostics.csv",
    index=False
)

df.to_parquet(
    OUTPUT_DIR / "demo_diagnostics.parquet",
    index=False
)

metadata = {
    "dataset_name": "STACK Illustrative Mathematical Diagnostics",
    "total_cases": len(df),
    "total_questions": df["question"].nunique(),
    "total_categories": df["error_category"].nunique(),
    "contains_real_student_data": False,
    "trained_on_confidential_data": False,
    "linked_to_assessment_responses": False,
    "annotation_source": "LLM-authored illustrative cases",
    "expert_validation": "pending",
    "purpose": "Conversational diagnostic analytics demonstration",
    "limitations": [
        "Cases are fictional and independently authored.",
        "Newman categories are illustrative hypotheses.",
        "Cases are not linked to simulated student responses.",
        "Cases cannot establish real student misconceptions.",
        "Expert mathematical and pedagogical review is pending."
    ]
}

with open(OUTPUT_DIR / "metadata.json", "w") as f:
    json.dump(metadata, f, indent=4)

print("\n=== DIAGNOSTIC DATASET ===")
print(f"Total cases: {len(df)}")
print(f"Total columns: {len(df.columns)}")

print("\n=== QUESTION-CATEGORY COVERAGE ===")
print(pd.crosstab(df.question, df.error_category))

print("\n=== SAMPLE DIAGNOSTIC CASE ===")
print(df.iloc[0].to_string())

print("\nAll structural validation checks passed.")
print(f"Files saved to: {OUTPUT_DIR}")
