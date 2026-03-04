import streamlit as st

st.title("Mon Application Streamlit")

nom = st.text_input("Entrez votre nom")

if nom:
    st.success(f"Bonjour {nom} ")

age = st.number_input("Votre âge", min_value=0, max_value=120)

if nom:
    st.write(f"Bonjour {nom}, tu as {age} ans.")
