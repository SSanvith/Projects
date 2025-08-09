import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier

# Set page config
st.set_page_config(page_title="Diabetes Risk App", layout="wide")

# Dummy synthetic data generator
def generate_fake_data(n=200):
    data = {
        "Gender": np.random.choice(["Male", "Female"], size=n),
        "Age": np.random.randint(18, 80, size=n),
        "Glucose": np.random.randint(70, 200, size=n),
        "BMI": np.round(np.random.uniform(18, 40, size=n), 1),
        "BP": np.random.randint(90, 180, size=n),
        "Cholesterol": np.random.choice(["Normal", "High", "Very High"], size=n),
        "Activity": np.random.choice(["Sedentary", "Moderate", "Active"], size=n),
        "Family History": np.random.choice(["Yes", "No"], size=n),
        "Diabetes Risk": np.random.choice(["High", "Low"], size=n, p=[0.4, 0.6])
    }
    return pd.DataFrame(data)

df = generate_fake_data()

# Sidebar navigation
st.sidebar.title("🔎 Navigation")
option = st.sidebar.radio("Go to", ["Dashboard", "Prediction"])

# ---------------- Dashboard ----------------
if option == "Dashboard":
    st.title("📊 Diabetes Dashboard (Synthetic Data)")
    
    st.subheader("🧾 Sample Data")
    st.dataframe(df.head())

    st.subheader("📌 Risk Distribution")
    st.bar_chart(df["Diabetes Risk"].value_counts())

    st.subheader("📈 Glucose vs Age")
    fig1, ax1 = plt.subplots()
    sns.scatterplot(data=df, x="Age", y="Glucose", hue="Diabetes Risk", style="Gender", ax=ax1)
    st.pyplot(fig1)

    st.subheader("📉 BMI Distribution")
    fig2, ax2 = plt.subplots()
    sns.histplot(df["BMI"], kde=True, color="skyblue", ax=ax2)
    st.pyplot(fig2)

    st.subheader("📊 Correlation Heatmap (Numerics)")
    numeric_df = df.copy()
    numeric_df["Gender"] = numeric_df["Gender"].map({"Male": 1, "Female": 0})
    numeric_df["Cholesterol"] = numeric_df["Cholesterol"].map({"Normal": 0, "High": 1, "Very High": 2})
    numeric_df["Activity"] = numeric_df["Activity"].map({"Sedentary": 0, "Moderate": 1, "Active": 2})
    numeric_df["Family History"] = numeric_df["Family History"].map({"Yes": 1, "No": 0})
    numeric_df["Diabetes Risk"] = numeric_df["Diabetes Risk"].map({"High": 1, "Low": 0})

    fig3, ax3 = plt.subplots()
    sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm", ax=ax3)
    st.pyplot(fig3)

# ---------------- Prediction ----------------
elif option == "Prediction":
    st.title("🩺 Diabetes Risk Predictor (General Population)")

    # Inputs
    gender = st.selectbox("Gender", ["Male", "Female"])
    age = st.slider("Age", 10, 100, 30)
    glucose = st.slider("Glucose Level (mg/dL)", 50, 200, 100)
    bmi = st.slider("Body Mass Index (BMI)", 10.0, 50.0, 25.0)
    bp = st.slider("Blood Pressure (mmHg)", 60, 180, 120)
    cholesterol = st.selectbox("Cholesterol Level", ["Normal", "High", "Very High"])
    activity = st.selectbox("Physical Activity", ["Sedentary", "Moderate", "Active"])
    family_history = st.radio("Family History of Diabetes?", ["Yes", "No"])

    # Encoding
    gender_val = 1 if gender == "Male" else 0
    cholesterol_val = {"Normal": 0, "High": 1, "Very High": 2}[cholesterol]
    activity_val = {"Sedentary": 0, "Moderate": 1, "Active": 2}[activity]
    family_val = 1 if family_history == "Yes" else 0

    # Dummy model
    model = RandomForestClassifier()
    X_dummy = pd.DataFrame(np.random.rand(200, 7), columns=[
        "Gender", "Age", "Glucose", "BMI", "BP", "Cholesterol", "Activity"])
    y_dummy = np.random.randint(0, 2, 200)
    model.fit(X_dummy, y_dummy)

    input_data = pd.DataFrame([[gender_val, age, glucose, bmi, bp, cholesterol_val, activity_val]],
                              columns=["Gender", "Age", "Glucose", "BMI", "BP", "Cholesterol", "Activity"])

    if st.button("Predict"):
        prediction = model.predict(input_data)
        if prediction[0] == 1:
            st.error("⚠️ High Risk of Diabetes Detected")
        else:
            st.success("✅ Low Risk of Diabetes Detected")

