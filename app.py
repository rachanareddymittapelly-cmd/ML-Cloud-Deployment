
import streamlit as st
from model import predict_marks

st.title("Student Marks Prediction")

st.write("Predict your marks using Machine Learning!")

hours = st.slider(
    "How many hours do you study daily?",
    1, 8, 2
)

if st.button("Predict Marks"):
    result = predict_marks(hours)

    st.success(f"Predicted Marks: {result}/100")
