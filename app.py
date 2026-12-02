"""Application Streamlit : convertisseur de températures."""
import streamlit as st

from conversions import celsius_vers_fahrenheit, celsius_vers_kelvin, fahrenheit_vers_celsius

st.set_page_config(page_title="Convertisseur de températures", page_icon="🌡️")
st.title("🌡️ Convertisseur de températures — v2")
st.caption("Déploiement automatisé via Jenkins & Docker Hub")

unite = st.radio("Unité de départ", ["Celsius", "Fahrenheit"], horizontal=True)
valeur = st.number_input("Température", value=20.0, step=0.5)

try:
    if unite == "Celsius":
        c = valeur
        f = celsius_vers_fahrenheit(c)
    else:
        f = valeur
        c = fahrenheit_vers_celsius(f)
    col1, col2, col3 = st.columns(3)
    col1.metric("Celsius", f"{c} °C")
    col2.metric("Fahrenheit", f"{f} °F")
    col3.metric("Kelvin", f"{celsius_vers_kelvin(c)} K")
except ValueError as e:
    st.error(str(e))
