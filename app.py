import streamlit as st
import pandas as pd

st.set_page_config(page_title="Pilotage IA - TPE", layout="wide", page_icon="🤖")
st.title("🤖 Tableau de bord - Agents IA")
st.markdown("Bienvenue sur votre espace de pilotage. Voici l'activité de vos agents aujourd'hui.")

# URL directe du Google Sheet au format CSV
SHEET_URL = "https://docs.google.com/spreadsheets/d/1NeWjHINxLxcgsXPaGg5pv1LA2Ui-2xlEUBAuL3qZJVY/export?format=csv&gid=0"

@st.cache_data(ttl=60)
def fetch_data():
    try:
        df = pd.read_csv(SHEET_URL)
        return df
    except Exception as e:
        st.error(f"Erreur de lecture du Google Sheet : {e}")
        return pd.DataFrame()

with st.spinner("Récupération des données..."):
    df = fetch_data()

if not df.empty:
    # Conversion des colonnes numériques pour éviter les erreurs
    df['Minutes gagnées'] = pd.to_numeric(df['Minutes gagnées'], errors='coerce').fillna(0)
    df['Volume'] = pd.to_numeric(df['Volume'], errors='coerce').fillna(0)

    # Métriques
    col1, col2, col3 = st.columns(3)
    col1.metric("⏱️ Temps gagné (Total)", f"{df['Minutes gagnées'].sum():.0f} min")
    col2.metric("📧 Éléments traités", f"{df['Volume'].sum():.0f}")
    col3.metric("🚨 Urgents détectés", f"{df['Urgents'].sum() if 'Urgents' in df else 0}")

    st.divider()

    # Tableau
    st.subheader("📋 Dernières actions des agents")
    st.dataframe(df[['Date', 'Agent', 'Statut', 'Volume', 'Minutes gagnées']], use_container_width=True, hide_index=True)

    # Graphique
    st.subheader("📊 Temps gagné par Agent")
    chart_data = df.groupby('Agent')['Minutes gagnées'].sum().reset_index()
    st.bar_chart(data=chart_data, x='Agent', y='Minutes gagnées', color="#FF4B4B")
else:
    st.info("Aucune donnée à afficher pour le moment.")