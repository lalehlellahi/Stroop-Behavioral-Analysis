# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 11:07:06 2026

@author: laleh
"""


    
  
# -*- coding: utf-8 -*-
"""
Stroop Behavioral Data Analysis

Behavioral analysis of Neutral and Inconsistent Stroop conditions.
"""

import pandas as pd
import os
from scipy import stats
import matplotlib.pyplot as plt


#%% DATA PATH

# Replace this placeholder with the path to the behavioral dataset.
folder = r"C:/Users/laleh/Downloads/fNIRS-EEG_Stroop/fNIRS-EEG_Stroop/Raw Data/Raw Behavioral Data/Raw Behavioral Data In csv/Raw Behavioral Data In csv"

# Get all participant CSV files.
files = [f for f in os.listdir(folder)
         if f.startswith("S") and f.endswith(".csv")]


#%% CALCULATE NEUTRAL ACCURACY

#iloc[0]=accuracy neutral
#iloc[1]=RT neutral
#iloc[2]=accuracy inconsistent
#iloc[3]=RT inconsistent

neutral_accuracy = []

for file in files:
    df = pd.read_csv(os.path.join(folder, file), header=None)
    correct_neutral = (df.iloc[0] == 1).sum()
    accuracy = correct_neutral / df.shape[1] * 100
    neutral_accuracy.append(accuracy)


#%% CALCULATE INCONSISTENT ACCURACY

inconsistent_accuracy = []

for file in files:
    df = pd.read_csv(os.path.join(folder, file), header=None)
    correct_inconsistent = (df.iloc[2] == 1).sum()
    accuracy = correct_inconsistent / df.shape[1] * 100
    inconsistent_accuracy.append(accuracy)


#%% CALCULATE NEUTRAL RT

neutral_RT = []

for file in files:
    df = pd.read_csv(os.path.join(folder, file), header=None)
    mean_neutral = df.iloc[1].mean()
    neutral_RT.append(mean_neutral)


#%% CALCULATE INCONSISTENT RT

inconsistent_RT = []

for file in files:
    df = pd.read_csv(os.path.join(folder, file), header=None)
    mean_inconsistent = df.iloc[3].mean()
    inconsistent_RT.append(mean_inconsistent)
    


#%% CREATE PARTICIPANT-LEVEL DATAFRAME

participants = []

for file in files:
    participant = int(file[1:-4])
    participants.append(participant)


result = pd.DataFrame({
    'Participant': participants,
    'Neutral_Accuracy': neutral_accuracy,
    'Inconsistent_Accuracy': inconsistent_accuracy,
    'Neutral_RT': neutral_RT,
    'Inconsistent_RT': inconsistent_RT
})


result = result.sort_values('Participant')
result = result.reset_index(drop=True)



#%% CALCULATE STROOP RT EFFECT

result['Stroop_RT_Effect'] = (
    result['Inconsistent_RT'] - result['Neutral_RT']
)

print("Mean Stroop RT Effect:", result['Stroop_RT_Effect'].mean())

#%% SAVE PARTICIPANT-LEVEL RESULTS

result.to_csv('stroop_participant_results.csv', index=False)


#%% ACCURACY ANALYSIS

print("Mean Neutral Accuracy:", result['Neutral_Accuracy'].mean())
print("Mean Inconsistent Accuracy:", result['Inconsistent_Accuracy'].mean())


#%% ACCURACY STATISTICAL TEST

accuracy_test = stats.ttest_rel(
    result['Neutral_Accuracy'],
    result['Inconsistent_Accuracy']
)

print(accuracy_test)


#%% REACTION TIME STATISTICAL TEST

rt_test = stats.ttest_1samp(
    result['Stroop_RT_Effect'], 0
)

print(rt_test)

#%% STROOP RT EFFECT DISTRIBUTION

plt.hist(result['Stroop_RT_Effect'])
plt.xlabel('Stroop RT Effect (s)')
plt.ylabel('Number of Participants')
plt.title('Distribution of Stroop RT Effect')
plt.savefig('stroop_rt_effect_distribution.png', dpi=300, bbox_inches='tight')
plt.show()


#%% ACCURACY COMPARISON

plt.boxplot([
    result['Neutral_Accuracy'],
    result['Inconsistent_Accuracy']
])

plt.xticks([1, 2], ['Neutral', 'Inconsistent'])
plt.ylabel('Accuracy (%)')
plt.title('Accuracy by Condition')
plt.savefig('accuracy_comparison.png', dpi=300, bbox_inches='tight')
plt.show()

