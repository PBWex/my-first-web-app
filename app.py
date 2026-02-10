import streamlit as st
import datetime

# Page title
st.title("📱 My First Web App")
st.write("Built on a Samsung tablet!")

# Input widget
name = st.text_input("What's your name?")

# Button
if st.button("Say Hello"):
    if name:
        st.success(f"👋 Hello, {name}! Welcome to your web app!")
    else:
        st.warning("Please enter your name first!")

# Show current time
st.subheader("Current Time:")
st.write(datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

# Simple calculator
st.subheader("🔢 Simple Calculator")
num1 = st.number_input("Number 1", value=0)
num2 = st.number_input("Number 2", value=0)
if st.button("Add Numbers"):
    st.info(f"Result: {num1} + {num2} = {num1 + num2}")
