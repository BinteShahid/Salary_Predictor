import streamlit as st
import pickle
st.header("Welcome to the Salary Predictor App")
st.title("Salary Predictor")
st.write("Hello, this is a salary predictor app!")
st.set_page_config(page_title="Salary Predictor", page_icon="💲", layout="wide")
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)
YOE= st.number_input("Years of Experience", min_value=0.0, max_value=10.0, step=0.5, value=2.0)
if st.button("Predict Salary"):
    Prediction = model.predict([[YOE]])
    st.write("Predicted Salary: $", round(Prediction[0], 2))
