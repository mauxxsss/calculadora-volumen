import streamlit as st

st.title("🔥 Calculadora de Volumen (2700 kcal)")

desayuno = st.number_input("Calorías del desayuno:", min_value=0.0, value=500.0)
comida = st.number_input("Calorías de la comida:", min_value=0.0, value=800.0)
merienda = st.number_input("Calorías de la merienda:", min_value=0.0, value=600.0)
cena = st.number_input("Calorías de la cena:", min_value=0.0, value=800.0)

if st.button("Calcular Total"):
    total = desayuno + comida + merienda + cena
    st.write(f"### Total consumido hoy: **{total} kcal**")
    
    if total >= 2700:
        st.success("✅ ¡Objetivo cumplido! Estás en superávit sigue haciendolo asi.")
    else:
        faltan = 2700 - total
        st.warning(f"⚠️ Te faltan {faltan} kcal para llegar a las 2700 hay que comer más hahaha.")
