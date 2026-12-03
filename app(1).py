import streamlit as st
from mqtt_client import datos

st.set_page_config(
    page_title="Invernadero Inteligente",
    page_icon="🌱",
    layout="wide"
)

st.title("Invernadero Inteligente")

st.subheader("Sistema de monitoreo ambiental")

st.write("Monitoreo mediante ESP32 y Arduino UNO Q")

@st.fragment(run_every=2)
def mostrar_sensores():

    st.subheader("Arduino UNO Q")

    col1, col2, col3 = st.columns(3)

    temperatura = datos.get("temperatura")
    humedad = datos.get("humedad")
    movimiento = datos.get("movimiento")

    if temperatura is not None:
        temperatura = f"{temperatura} °C"
    else:
        temperatura = "Sin datos"

    if humedad is not None:
        humedad = f"{humedad} %"
    else:
        humedad = "Sin datos"

    if movimiento == "1":
        movimiento = "Detectado"
    elif movimiento == "0":
        movimiento = "No detectado"
    else:
        movimiento = "Sin datos"

    col1.metric("Temperatura", temperatura)
    col2.metric("Humedad", humedad)
    col3.metric("Movimiento", movimiento)

    st.divider()

    st.subheader("ESP32")

    col4, col5, col6 = st.columns(3)

    luz = datos.get("luz")
    agua = datos.get("agua")
    sonido = datos.get("sonido")

    if luz is not None:
        luz = f"{luz} ADC"
    else:
        luz = "Sin datos"

    if agua is not None:
        agua = f"{agua} ADC"
    else:
        agua = "Sin datos"

    if sonido is not None:
        sonido = f"{sonido} ADC"
    else:
        sonido = "Sin datos"

    col4.metric("Luz", luz)
    col5.metric("Agua", agua)
    col6.metric("Sonido", sonido)

mostrar_sensores()