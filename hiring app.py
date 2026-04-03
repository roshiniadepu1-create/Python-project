import streamlit as st
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# -------------------------------
# Sample Training Data
# -------------------------------
data = {
    "experience": [1, 2, 3, 4, 5, 6, 7, 8],
    "test_score": [40, 50, 60, 65, 70, 80, 85, 90],
    "communication": [4, 5, 6, 6, 7, 8, 9, 9],
    "selected": [0, 0, 0, 1, 1, 1, 1, 1]
}

df = pd.DataFrame(data)

X = df[["experience", "test_score", "communication"]]
y = df["selected"]

# Train Model
model = RandomForestClassifier()
model.fit(X, y)

# -------------------------------
# Streamlit UI
# -------------------------------
st.set_page_config(page_title="Hiring Prediction App", layout="centered")

st.title("💼 Employee Hiring Prediction")

st.write("Enter candidate details:")

experience = st.slider("Experience (Years)", 0, 10, 1)
test_score = st.slider("Test Score", 0, 100, 50)
communication = st.slider("Communication Skill (1-10)", 1, 10, 5)

if st.button("Predict"):
    input_data = [[experience, test_score, communication]]
    prediction = model.predict(input_data)[0]

    if prediction == 1:
        st.success("✅ Candidate Selected")
    else:
        st.error("❌ Candidate Not Selected")