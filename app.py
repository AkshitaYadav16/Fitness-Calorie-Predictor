import streamlit as st
import pickle
with open("calories_predictor.pkl", "rb") as file:
    model = pickle.load(file)

st.title("Fitness Calorie Predictor")

gender=st.selectbox("select gender",["male","female"])

age=st.number_input("select age",min_value=20,max_value=79)

height=st.number_input("select height (cm)",min_value=123.0,max_value=222.0)

weight=st.number_input("select weight (kg)",min_value=36.0,max_value=132.0)



duration = st.number_input(
    "Duration (minutes)",
    min_value=1.0,
    max_value=59.0
)

heart_rate = st.number_input(
    "Heart Rate (bpm)",
    min_value=67.0,
    max_value=128.0
)

body_temp = st.number_input(
    "Body Temperature (°C)",
    min_value=37.1,
    max_value=41.5
)



if st.button("Predict Calories"):

    # Gender conversion
    if gender == "Male":
        gender = 1
    else:
        gender = 0

    # Input data in same order as training
    input_data = [[
        gender,
        age,
        height,
        weight,
        duration,
        heart_rate,
        body_temp
    ]]

    # Prediction
    prediction = model.predict(input_data)

    # Show result
    st.success(
        f"Estimated Calories Burned: {prediction[0]:.2f}"
    )    