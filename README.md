# Resume Matcher AI

Synthetic, reproducible dataset for a resume-to-job matching system. No paid API keys are required.

## Setup
1. Create and activate a Python virtual environment.
2. Install dependencies: `pip install -r requirements.txt`
3. Generate data: `python -m src.matcher.data_gen`

## Test
Run `pytest` to verify seed 42 produces identical data and the required counts: 300 candidates, 60 jobs and 1,200 outcomes.
