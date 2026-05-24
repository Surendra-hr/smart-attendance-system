import streamlit as st
import pandas as pd
import sqlite3

conn = sqlite3.connect("attendance.db")

df = pd.read_sql("SELECT * FROM attendance", conn)

st.title("Smart Attendance Dashboard")

st.subheader("Attendance Records")
st.dataframe(df)

st.subheader("Person-wise Attendance")
st.bar_chart(df["name"].value_counts())