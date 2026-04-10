import streamlit as st
from model import predict_hours
from planner import generate_schedule

st.title("AI Study Planner")

num_subjects = st.number_input("Number of Subjects", 1, 5, 1)

subjects = []
hours_list = []

for i in range(num_subjects):
    st.subheader(f"Subject {i+1}")
    name = st.text_input(f"Name {i}", key=f"name{i}")
    difficulty = st.slider(f"Difficulty {i}", 1, 5, key=f"diff{i}")
    marks = st.slider(f"Past Marks {i}", 0, 100, key=f"marks{i}")

    if name:
        subjects.append(name)
        predicted = predict_hours(difficulty, marks)
        hours_list.append(predicted)
        st.write(f"Recommended Study Time: {predicted} hrs")

if st.button("Generate Schedule"):
    schedule = generate_schedule(subjects, hours_list)
    st.subheader("Your Study Plan")
    for item in schedule:
        st.write(item)