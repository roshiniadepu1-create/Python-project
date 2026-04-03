import pandas as pd
from sklearn.ensemble import RandomForestClassifier
data = {
    "Rating": [3, 5, 7, 8, 9, 6, 4],
    "Knowledge": [4, 6, 8, 9, 9, 7, 5],
    "Punctuality": [5, 6, 7, 9, 10, 7, 6],
    "Hire": [0, 0, 1, 1, 1, 1, 0]   # 0 = No, 1 = Yes
}
df = pd.DataFrame(data)
X = df[["Rating", "Knowledge", "Punctuality"]]
y = df["Hire"]
model = RandomForestClassifier(random_state=42)
model.fit(X, y)
new_trainer = pd.DataFrame([[8, 9, 9]], 
                           columns=["Rating", "Knowledge", "Punctuality"])

result = model.predict(new_trainer)
if result[0] == 1:
    print("Hire Trainer ")
else:
    print("Do NOT Hire Trainer")
