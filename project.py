import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier

data = {
    "mood": ["tired", "tired", "motivated", "motivated", "stressed", "stressed", "tired", "motivated", "stressed", "tired"],
    "energy": ["low", "medium", "high", "medium", "low", "medium", "low", "high", "high", "medium"],
    "time_available": ["short", "long", "long", "short", "short", "long", "short", "long", "short", "long"],
    "recommendation": [
        "revise_easy",
        "practice_medium",
        "learn_new",
        "quick_revision",
        "take_break",
        "practice_easy",
        "take_break",
        "learn_new",
        "deep_breathing",
        "practice_easy"
    ]
}

df = pd.DataFrame(data)

le = LabelEncoder()
for column in df.columns:
    df[column] = le.fit_transform(df[column])

X = df.drop("recommendation", axis=1)
y = df["recommendation"]

model = DecisionTreeClassifier()
model.fit(X, y)

mood = input("Enter mood (tired/motivated/stressed): ")
energy = input("Enter energy (low/medium/high): ")
time = input("Enter time (short/long): ")

input_data = pd.DataFrame([[mood, energy, time]], columns=["mood", "energy", "time_available"])

for column in input_data.columns:
    input_data[column] = le.fit_transform(input_data[column])

prediction = model.predict(input_data)

print("Recommended Study Plan:", prediction)