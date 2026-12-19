
import streamlit as st

st.set_page_config(page_title="PrivyScan Test")

st.title("Welcome to PrivyScan!")

st.subheader("Your application is working.")

st.success("Streamlit is running successfully!")

st.write("We are ready to build our DPDP Compliance Checker.")

name = st.text_input("Enter your name")

if name:
    st.write(f"Hello, {name}!")
