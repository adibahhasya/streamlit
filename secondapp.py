import streamlit as st
# Page Setup
st.set_page_config(page_title="My Streamlit App - Hasya")

st.title("Layout And Sidebar")
col1, col2 = st.columns(2)

with col1:
    st.header("Left Side")
    name = st.text_input('Enter Your Name :')
    if name:
        st.success(f'Welcome User {name} !')

with col2:
    st.header("Odd Even Checker")
    num = st.slider("Select A Number", 1, 100, 3)
    if num % 2 == 0:
        st.write("Even Number")
    else:
        st.write("Odd Number")

with st.sidebar:
    st.header("Control Panel")
    user_color = st.color_picker("Pick Your Favorite Color", "#000000")
    st.write("You have selected : ", user_color)

# in sidebar provide 2 options to user
# select dark or light theme 
#if user selects dark change the theme of streamlit app
# using python, and using streamlit 