import streamlit as st
from datetime import datetime, timedelta

JORNADA_HORAS = 8
JORNADA_MINUTOS = 48
ALMOCO_MINUTOS = 60
TOTAL_MINUTOS = JORNADA_HORAS * 60 + JORNADA_MINUTOS + ALMOCO_MINUTOS


def calcular_saida(horario_entrada: str) -> str:
    entrada = datetime.strptime(horario_entrada, "%H:%M")
    saida = entrada + timedelta(minutes=TOTAL_MINUTOS)
    return saida.strftime("%H:%M")


st.set_page_config(page_title="Calculadora de horário de saída", page_icon="⏰")

st.title("⏰ Calculadora de horário de saída")
st.write("Digite apenas o horário de entrada. O cálculo considera 8h48 de trabalho + 1h de almoço.")

entrada = st.text_input("Horário de entrada (HH:MM)", value="08:55")

if st.button("Calcular saída"):
    try:
        resultado = calcular_saida(entrada)
        st.success(f"Seu horário de saída é: {resultado}")
        st.info("Dica: mantenha pelo menos 1h completa de almoço para evitar problema de intrajornada.")
    except ValueError:
        st.error("Digite um horário válido no formato HH:MM.")

st.divider()
st.subheader("Resumo do cálculo")
st.write("- Jornada: 8h48")
st.write("- Almoço: 1h00")
st.write("- Total considerado: 9h48")
