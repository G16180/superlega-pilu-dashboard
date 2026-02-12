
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

# --- Panoramica Lega (Key Metrics) ---
st.markdown("### ✨ Panoramica Lega")

crediti_per_squadra = df.drop_duplicates(subset=["Squadra"])[["Squadra", "Crediti Residui"]]
num_squadre = df["Squadra"].nunique()
num_giocatori = len(df)
crediti_totali = crediti_per_squadra["Crediti Residui"].sum()
media_crediti = crediti_per_squadra["Crediti Residui"].mean()

m1, m2, m3, m4 = st.columns(4)
m1.metric("Squadre", num_squadre)
m2.metric("Giocatori", num_giocatori)
m3.metric("Crediti Totali", crediti_totali)
m4.metric("Media Crediti", f"{media_crediti:.1f}")

st.markdown("---")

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

st.markdown("---")

# --- Grafici ---
st.markdown("### 📊 Analisi Visiva")

chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.markdown("#### 💰 Crediti residui per squadra")
    crediti_chart = crediti_per_squadra.set_index("Squadra").sort_values(
        by="Crediti Residui", ascending=True
    )
    st.bar_chart(crediti_chart)

with chart_col2:
    st.markdown("#### 🎭 Distribuzione ruoli nella lega")
    ruolo_primario = df["Ruolo Mantra"].apply(lambda x: x.split(";")[0])
    ruolo_counts = ruolo_primario.value_counts()
    st.bar_chart(ruolo_counts)

st.markdown("---")

# --- Rosa per squadra ---
st.markdown("### 🏟️ Composizione rose")

giocatori_per_squadra = df.groupby("Squadra").size().reset_index(name="Giocatori")
giocatori_per_squadra = giocatori_per_squadra.sort_values(by="Giocatori", ascending=False)
st.bar_chart(giocatori_per_squadra.set_index("Squadra"))

st.markdown("---")

# --- Distribuzione ruoli per squadra selezionata ---
if squadra_sel != "Tutte":
    st.markdown(f"### 🔍 Dettaglio ruoli: {squadra_sel}")
    squadra_df = df[df["Squadra"] == squadra_sel]
    ruoli_squadra = squadra_df["Ruolo Mantra"].apply(lambda x: x.split(";")[0]).value_counts()
    st.bar_chart(ruoli_squadra)
    st.markdown("---")

# Crediti residui per squadra (tabella)
st.markdown("### 💰 Crediti residui per squadra")
crediti_df = crediti_per_squadra.sort_values(by="Crediti Residui", ascending=False)
st.table(crediti_df.reset_index(drop=True))
