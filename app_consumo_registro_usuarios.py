
import streamlit as st
import pandas as pd
import os
import json
from datetime import date, datetime

USERS_FILE = "usuarios.json"
DATA_FILE = "registro_consumo.csv"

# Cargar o inicializar usuarios
def cargar_usuarios():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, "r") as f:
            return json.load(f)
    else:
        return {
            "admin": {"password": "1234", "role": "admin"},
            "juan": {"password": "clave1", "role": "usuario"},
            "ana": {"password": "clave2", "role": "usuario"}
        }

# Guardar usuarios actualizados
def guardar_usuarios(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f)

# Mostrar formulario de registro de usuario
def registrar_usuario(usuarios):
    st.subheader("🆕 Registro de nuevo usuario")
    nuevo_user = st.text_input("Nuevo nombre de usuario")
    nueva_pass = st.text_input("Nueva contraseña", type="password")
    if st.button("Registrar"):
        if nuevo_user in usuarios:
            st.warning("⚠️ Ese nombre de usuario ya existe.")
        elif nuevo_user == "" or nueva_pass == "":
            st.warning("❗ Debes completar ambos campos.")
        else:
            usuarios[nuevo_user] = {"password": nueva_pass, "role": "usuario"}
            guardar_usuarios(usuarios)
            st.success(f"✅ Usuario '{nuevo_user}' registrado con éxito.")

# Login
def login(usuarios):
    st.title("🔐 Ingreso de Usuario")
    username = st.text_input("Usuario")
    password = st.text_input("Contraseña", type="password")
    if st.button("Ingresar"):
        if username in usuarios and usuarios[username]["password"] == password:
            st.session_state["logged_in"] = True
            st.session_state["user"] = username
            st.session_state["role"] = usuarios[username]["role"]
        else:
            st.error("❌ Usuario o contraseña incorrectos")

# Guardar los datos ingresados
def guardar_datos(data):
    df = pd.DataFrame([data])
    if os.path.exists(DATA_FILE):
        df.to_csv(DATA_FILE, mode="a", header=False, index=False)
    else:
        df.to_csv(DATA_FILE, index=False)

# Botón de descarga para admins
def mostrar_descarga():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "rb") as file:
            st.download_button(
                label="📥 Descargar todos los datos",
                data=file,
                file_name="registro_consumo.csv",
                mime="text/csv"
            )

# Formulario principal
def app_formulario():
    st.markdown('<h1 style="color:gold;">📋 Registro de Consumo</h1>', unsafe_allow_html=True)

    fecha = st.date_input("Fecha", value=date.today())
    maestro = st.text_input("Nombre del maestro")
    labor = st.text_input("Labor realizada")

    fulminantes = st.number_input("Fulminantes (Unid.)", min_value=0)
    dinamita = st.number_input("Dinamita (Unid.)", min_value=0)
    emulnor = st.number_input("Emulnor (Unid.)", min_value=0)
    mecha = st.number_input("Mecha de seguridad (m)", min_value=0.0)
    nitrato = st.number_input("Nitrato (kg)", min_value=0.0)
    petroleo = st.number_input("Petróleo (GL)", min_value=0.0)
    observaciones = st.text_area("Observaciones")

    if st.button("Guardar"):
        datos = {
            "Fecha_registro": datetime.now().strftime("%Y-%m-%d"),
            "Hora_registro": datetime.now().strftime("%H:%M:%S"),
            "Fecha": fecha,
            "Maestro": maestro,
            "Labor": labor,
            "Fulminantes_Unid": fulminantes,
            "Dinamita_Unid": dinamita,
            "Emulnor_Unid": emulnor,
            "Mecha_m": mecha,
            "Nitrato_kg": nitrato,
            "Petroleo_GL": petroleo,
            "Observaciones": observaciones,
            "Usuario": st.session_state.get("user", "")
        }
        guardar_datos(datos)
        st.success("✅ Datos guardados correctamente.")

def main():
    usuarios = cargar_usuarios()
    if "logged_in" not in st.session_state:
        login(usuarios)
        st.markdown("---")
        registrar_usuario(usuarios)
    elif st.session_state["logged_in"]:
        st.sidebar.markdown(f"👤 Usuario: **{st.session_state['user']}**")
        st.sidebar.markdown(f"🔑 Rol: **{st.session_state['role']}**")

        app_formulario()

        if st.session_state["role"] == "admin":
            st.markdown("---")
            mostrar_descarga()

if __name__ == "__main__":
    main()
