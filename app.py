
import streamlit as st
import pandas as pd
import pickle

# Load the trained model
# Assuming the model file 'linear_regression_model.pkl' is in the same directory as the app.py
try:
    with open('linear_regression_model.pkl', 'rb') as file:
        model = pickle.load(file)
except FileNotFoundError:
    st.error("Error: 'linear_regression_model.pkl' not found. Make sure the model file is in the same directory as this script.")
    st.stop()

st.title('Salary Prediction App')
st.write('Enter the years of experience to predict the salary.')

# Input for Years of Experience
years_experience = st.number_input('Years of Experience', min_value=0.0, max_value=50.0, value=5.0, step=0.5)

# Predict button
if st.button('Predict Salary'):
    # Create a DataFrame for the input
    input_data = pd.DataFrame([{'YearsExperience': years_experience}])

    # Make prediction
    predicted_salary = model.predict(input_data)[0]

    st.success(f'Predicted Salary: ${predicted_salary:,.2f}')
