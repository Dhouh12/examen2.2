import streamlit as st
import requests

st.title("Network Tool")

# ✅ Section A
st.header("Analyse de réseau")

network = st.text_input("Entrer réseau CIDR")

if st.button("Analyser"):
    r = requests.get(
        "http://localhost:8000/network/info",
        params={"network": network}
    )

    if r.status_code == 200:
        data = r.json()
        st.write("Network Address:", data["network_address"])
        st.write("Broadcast:", data["broadcast_address"])
        st.write("Gateway:", data["gateway"])
        st.write("Nombre d'hôtes:", data["num_hosts"])
        st.table(data["hosts"])
    else:
        st.error("Erreur")

# ✅ Section B
st.header("Résolution MAC")

ip = st.text_input("Entrer IP")

if st.button("Résoudre"):
    r = requests.get(
        "http://localhost:8000/mac",
        params={"ip": ip}
    )

    if r.status_code == 200:
        st.success(f"MAC: {r.json()['mac']}")
    else:
        st.warning("Host not found or unreachable")