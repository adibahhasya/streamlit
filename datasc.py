import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import io

st.set_page_config(page_title="Analyze your data", layout="wide", page_icon="🐼")

st.title("Analyze Your Data")
st.write("Upload a **CSV** File And Explore Your Data Interactively")

# File uploader for CSV file
uploaded_file = st.file_uploader("Upload your CSV File", type=["csv"])

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file, dtype={'state': str})
        bool_cols = df.select_dtypes(include=['bool']).columns
        df[bool_cols] = df[bool_cols].astype(str)

    except Exception as e:
        st.error("Could not read the file. Please upload a CSV file again")
        st.exception(e)
        st.stop()

    st.success("✅ File Uploaded Successfully!")
    st.write("**Preview Of Data**")
    st.dataframe(df.head())

    # Display data overview
    st.write("**Data Overview**")
    st.write("Number Of Rows:", df.shape[0])
    st.write("Number Of Columns:", df.shape[1])
    st.write("Number Of Missing Values:", df.isnull().sum())
    st.write("Number Of Duplicate Records:", df.duplicated().sum())

    st.write("**Complete Summary of Dataset**")
    buffer = io.StringIO()
    df.info(buf=buffer)
    st.text(buffer.getvalue())

    st.write("**Statistical Summary of Dataset**")
    st.dataframe(df.describe())

    st.write("**Statistical Summary for Non-Numerical Features**")
    st.dataframe(df.describe(include='object'))

    st.write("**Select Your Desired Columns**")
    column = st.multiselect("Choose columns", df.columns.tolist())

    st.write("**Preview**")
    if column:
        st.dataframe(df[column].head())
    else:
        st.info("No Columns Selected. Showing Full Dataset")
        st.dataframe(df.head())

    st.write("**Data Visualization**")
    columns = df.columns.tolist()
    x_axis = st.selectbox("Select Column For the X-Axis", options=columns)
    y_axis = st.selectbox("Select Column For The Y-Axis", options=columns)

    # TWO columns for buttons
    col1, col2 = st.columns(2)

    with col1:
        lin_btn = st.button("Click Here To Generate A Line Graph")
    with col2:
        bar_btn = st.button("Click Here To Generate A Bar Graph")

    # Plot Line Chart
    if lin_btn:
        st.write("Line Graph")
        fig, ax = plt.subplots()
        ax.plot(df[x_axis], df[y_axis], marker='o')
        ax.set_xlabel(x_axis)
        ax.set_ylabel(y_axis)
        ax.set_title(f"Line Graph of {y_axis} vs {x_axis}")
        st.pyplot(fig)

    # Plot Bar Chart
    if bar_btn:
        st.write("Bar Graph")
        fig, ax = plt.subplots()
        ax.bar(df[x_axis], df[y_axis], color='skyblue')
        ax.set_xlabel(x_axis)
        ax.set_ylabel(y_axis)
        ax.set_title(f"Bar Chart of {y_axis} vs {x_axis}")
        st.pyplot(fig)
