import streamlit as st
st.title("proekt za vuvezhdane na tekst i chislo")
st.text_input()
st.number_input()
st.selectbox()
st.button()
st.sucess()
st.warning()
st.error()
name=st.text_input("Enter your name: ")
grade=st.number_input("Enter your grade")
if st.button("check your grade"):
  if grade>6:
     st.warning("The grade is larger than 6!")
