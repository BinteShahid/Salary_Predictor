import streamlit as st
import pickle
st.header("Welcome to the Salary Predictor App")
st.title("Salary Predictor")
st.write("Hello, this is a salary predictor app!")
st.set_page_config(page_title="Salary Predictor", page_icon="💲", layout="wide")
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

Salary_Prediction = model.predict([[0.6]])
st.write(f"The predicted salary for 0.6 years of experience is: {Salary_Prediction[0]}")