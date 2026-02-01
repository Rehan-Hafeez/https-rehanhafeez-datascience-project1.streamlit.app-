import streamlit as st

# Title
st.title("Assignment 07 - Streamlit Portal")

# Text Input
name = st.text_input("Enter your name")

# Number Input
age = st.number_input("Enter your age", min_value=1, max_value=100)

# Selectbox
course = st.selectbox(
    "Select your course",
    ["Data Science", "AI", "Web Development", "Cyber Security"]
)

# Slider
experience = st.slider("Years of Experience", 0, 20)

# Button
if st.button("Submit"):
    st.success("Form Submitted Successfully!")
    st.write("### User Details")
    st.write(f"**Name:** {name}")
    st.write(f"**Age:** {age}")
    st.write(f"**Course:** {course}")
    st.write(f"**Experience:** {experience} years")
