
import streamlit as st
import pandas as pd

# Titolo
st.title("🏆 Superlega Pilu - Dashboard Fantacalcio Mantra")

# Introduzione
st.markdown("""
Benvenuto nella **Dashboard ufficiale della Superlega Pilu**!  
Questa dashboard ti permette di esplorare le rose, i ruoli Mantra e i crediti residui delle squadre partecipanti.

### 📚 Regolamenti Fantacalcio:
- [Sistema Mantra](https://www.fantacalcio.it/regolamenti/sistema-mantra)
- [Regolamento Generale](https://www.fantacalcio.it/regolamenti/fantacalcio)
- [Regole Assist](https://www.fantacalcio.it/regolamenti/assist)
- [Regole Autogol](https://www.fantacalcio.it/regolamenti/gol-autogol)
- [Algoritmo Quotazioni](https://www.fantacalcio.it/regolamenti/algoritmo-quotazioni)
""")
st.markdown("---")

# Caricamento dati
@st.cache_data
def load_data():
    data = pd.read_csv("superlega_pilu_dashboard.csv")
    return data

df = load_data()

# Filtri
squadre = sorted(df["Squadra"].unique())
ruoli = sorted(df["Ruolo Mantra"].unique())

col1, col2 = st.columns(2)

with col1:
    squadra_sel = st.selectbox("📌 Seleziona una squadra", ["Tutte"] + squadre)
with col2:
    ruolo_sel = st.selectbox("🎯 Seleziona un ruolo Mantra", ["Tutti"] + ruoli)

# Filtro dati
filtered_df = df.copy()
if squadra_sel != "Tutte":
    filtered_df = filtered_df[filtered_df["Squadra"] == squadra_sel]
if ruolo_sel != "Tutti":
    filtered_df = filtered_df[filtered_df["Ruolo Mantra"] == ruolo_sel]

# Mostra tabella
st.dataframe(filtered_df, use_container_width=True)

# Crediti residui per squadra
st.markdown("### 💰 Crediti residui per squadra")
crediti_df = df.drop_duplicates(subset=["Squadra"])[["Squadra", "Crediti Residui"]].sort_values(by="Crediti Residui", ascending=False)
st.table(crediti_df.reset_index(drop=True))
