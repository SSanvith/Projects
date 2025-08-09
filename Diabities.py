import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Load dataset
@st.cache_data
def load_data():
    url = "https://raw.githubusercontent.com/plotly/datasets/master/diabetes.csv"
    df = pd.read_csv(url)
    return df

df = load_data()

# Sidebar
st.sidebar.title("Navigation")
selection = st.sidebar.radio("Go to", ["Dashboard", "Prediction"])

# Header
st.title("🩺 Diabetes Analysis Dashboard")

# ------------------ Dashboard ------------------
if selection == "Dashboard":
    st.header("📊 Data Overview")
    st.write(df.head())

    st.subheader("🔍 Summary Statistics")
    st.write(df.describe())

    st.subheader("📌 Class Distribution")
    st.bar_chart(df['Outcome'].value_counts())

    st.subheader("📈 Correlation Heatmap")
    fig, ax = plt.subplots()
    sns.heatmap(df.corr(), annot=True, fmt=".2f", cmap="coolwarm", ax=ax)
    st.pyplot(fig)

    st.subheader("📊 Histogram of Features")
    col = st.selectbox("Choose column", df.columns[:-1])
    fig2, ax2 = plt.subplots()
    sns.histplot(df[col], kde=True, ax=ax2)
    st.pyplot(fig2)

# ------------------ Prediction ------------------
elif selection == "Prediction":
    st.header("🧪 Diabetes Prediction")

    # Input form
    pregnancies = st.number_input("Pregnancies", 0, 20, 1)
    glucose = st.slider("Glucose", 0, 200, 100)
    blood_pressure = st.slider("Blood Pressure", 0, 122, 70)
    skin_thickness = st.slider("Skin Thickness", 0, 99, 20)
    insulin = st.slider("Insulin", 0, 846, 79)
    bmi = st.slider("BMI", 0.0, 70.0, 25.0)
    dpf = st.slider("Diabetes Pedigree Function", 0.0, 3.0, 0.5)
    age = st.slider("Age", 10, 100, 30)

    # Model training
    X = df.drop("Outcome", axis=1)
    y = df["Outcome"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = RandomForestClassifier()
    model.fit(X_train, y_train)

    # Prediction
    input_data = pd.DataFrame({
        "Pregnancies": [pregnancies],
        "Glucose": [glucose],
        "BloodPressure": [blood_pressure],
        "SkinThickness": [skin_thickness],
        "Insulin": [insulin],
        "BMI": [bmi],
        "DiabetesPedigreeFunction": [dpf],
        "Age": [age]
    })

    if st.button("Predict"):
        prediction = model.predict(input_data)
        if prediction[0] == 1:
            st.error("⚠️ The model predicts: Diabetic")
        else:
            st.success("✅ The model predicts: Not Diabetic")

    st.caption(f"Model Accuracy on Test Data: {accuracy_score(y_test, model.predict(X_test)):.2f}")

