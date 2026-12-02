
# Stroop Behavioral Data Analysis

## Project Overview
This project analyzes behavioral data from a Stroop task, focusing on reaction time and accuracy in Neutral and Inconsistent conditions.

## Dataset
The behavioral data are stored in CSV files. Each file contains a 4 × 32 array representing 32 Neutral and 32 Inconsistent stimuli.

- Row 0 (`iloc[0]`): Accuracy for Neutral stimuli
- Row 1 (`iloc[1]`): Reaction time for Neutral stimuli
- Row 2 (`iloc[2]`): Accuracy for Inconsistent stimuli
- Row 3 (`iloc[3]`): Reaction time for Inconsistent stimuli

Accuracy coding:
- 1 = Correct
- 2 = Incorrect
- 0 = No response

Reaction times are recorded in seconds.

## Research Questions
- Does the Stroop task produce a difference in reaction time between Neutral and Inconsistent conditions?
- Does the Stroop task produce a difference in accuracy between Neutral and Inconsistent conditions?

## Data Processing

For each participant, the following measures were calculated:

- Neutral Accuracy
- Inconsistent Accuracy
- Neutral Reaction Time
- Inconsistent Reaction Time
- Stroop RT Effect

Accuracy was calculated as the percentage of correct responses.

Reaction time was calculated as the mean response time across the 32 stimuli.

RT values were analyzed as provided in the raw dataset.

The dataset description does not specify how zero RT values should be interpreted.

The Stroop RT Effect was calculated as:

**Inconsistent RT − Neutral RT**

## Statistical Analysis
A paired-samples t-test was used to compare accuracy between Neutral and Inconsistent conditions.

A one-sample t-test was used to determine whether the Stroop RT Effect differed significantly from zero.

## Results

### Reaction Time

The mean Stroop RT Effect was **31.3 ms**.

A one-sample t-test showed that the Stroop RT Effect was significantly different from zero, *t*(20) = 2.232, *p* = .037.

### Accuracy

Mean accuracy was **90.03%** in the Neutral condition and **88.24%** in the Inconsistent condition.

A paired-samples t-test showed that the difference in accuracy was not statistically significant, *t*(20) = 1.091, *p* = .288.

## Visualizations

### Stroop RT Effect

![Distribution of Stroop RT Effect](stroop_rt_effect_distribution.png)

### Accuracy by Condition

![Accuracy by Condition](accuracy_comparison.png)

### Reaction Time by Condition

![Reaction Time by Condition](reaction_time_comparison.png)

## Tools & Technologies

- Python
- Pandas
- SciPy
- Matplotlib

## How to Run

1. Install the required Python packages: `pip install -r requirements.txt`
2. Place the behavioral CSV files (`S1.csv`–`S21.csv`) in a `data/` folder.
3. Update the `folder` path in `Stroop_Behavioral_Analysis.py` to point to the `data/` folder.
4. Run the Python script.

## Repository Structure

Stroop-Behavioral-Analysis/
│
├── README.md
├── Stroop_Behavioral_Analysis.py
├── Dataset Description.txt
├── requirements.txt
├── stroop_participant_results.csv
├── stroop_rt_effect_distribution.png
├── accuracy_comparison.png
└── reaction_time_comparison.png
