import streamlit as st

st.title("DoctorTalk")
st.write("Namaste! Apni problem likho.")

name = st.text_input("Apna Naam Likho")
problem = st.text_area("Apni Problem Likho")

if st.button("Bhejo"):
    st.success(f"Dhanyavaad {name}! Aapki problem mil gayi.")
