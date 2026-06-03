import streamlit as st
import pandas as pd

# Page Configuration
st.set_page_config(
    page_title="Student Dashboard",
    page_icon="🎓",
    layout="wide"
)

# Title
st.title("🎓 Student Dashboard")

st.markdown("---")

# Sidebar
st.sidebar.header("Student Information")

name = st.sidebar.text_input("Student Name", "Dnyaneshwari Mane")
course = st.sidebar.text_input("Course", "AIPA")
roll_no = st.sidebar.text_input("Roll Number", "AIPA001")

# Student Details
st.subheader("Student Profile")

col1, col2, col3 = st.columns(3)

col1.metric("Attendance", "92%")
col2.metric("Assignments", "8/10")
col3.metric("Projects", "3")

st.markdown("---")

# Student Data
data = {
    "Subject": ["Python", "SQL", "Power BI", "AI/ML", "Deep Learning"],
    "Marks": [85, 90, 88, 92, 87]
}

df = pd.DataFrame(data)

st.subheader("📊 Student Marks")
st.dataframe(df, use_container_width=True)

st.markdown("---")

# Performance Chart
st.subheader("📈 Performance Analysis")

st.bar_chart(df.set_index("Subject"))

st.markdown("---")

# Student Summary
st.subheader("📋 Student Summary")

st.success(f"""
Name: {name}

Course: {course}

Roll Number: {roll_no}

Status: Active Student
""")

st.markdown("---")

st.info("Dashboard Developed Using Streamlit")