import pandas as pd
import streamlit as st
import plotly.express as px
import os
import anthropic

# ---------- Configuration de la page ----------
st.set_page_config(page_title="Tableau de bord des campagnes", page_icon="📊", layout="wide")
st.title("📊 Tableau de bord des campagnes marketing")
st.caption("Analyse des campagnes email et SMS, avec leurs A/B tests (données fictives)")


# ---------- 1. Charger les données et calculer les indicateurs ----------
@st.cache_data
def charger_donnees():
    df = pd.read_csv("campagnes.csv")
    df["taux_ouverture"] = (df["ouvertures"] / df["envois"] * 100).round(1)
    df["taux_clic"] = (df["clics"] / df["envois"] * 100).round(2)
    df["taux_desinscription"] = (df["desinscriptions"] / df["envois"] * 100).round(2)
    df["roi"] = ((df["chiffre_affaires"] - df["cout"]) / df["cout"]).round(2)
    return df

df = charger_donnees()


# ---------- 2. Les filtres (dans la barre latérale) ----------
st.sidebar.header("🔎 Filtres")
canaux = st.sidebar.multiselect("Canal", options=df["canal"].unique(), default=df["canal"].unique())
secteurs = st.sidebar.multiselect("Secteur", options=df["secteur"].unique(), default=df["secteur"].unique())

df_filtre = df[df["canal"].isin(canaux) & df["secteur"].isin(secteurs)]

if df_filtre.empty:
    st.warning("Aucune campagne ne correspond à ces filtres.")
    st.stop()


# ---------- 3. Les chiffres clés (KPI) ----------
total_envois = df_filtre["envois"].sum()
total_clics = df_filtre["clics"].sum()
total_cout = df_filtre["cout"].sum()
total_ca = df_filtre["chiffre_affaires"].sum()

taux_clic_global = total_clics / total_envois * 100
roi_global = (total_ca - total_cout) / total_cout

col1, col2, col3, col4 = st.columns(4)
col1.metric("Messages envoyés", f"{total_envois:,}".replace(",", " "))
col2.metric("Taux de clic moyen", f"{taux_clic_global:.2f} %")
col3.metric("Chiffre d'affaires", f"{total_ca:,} €".replace(",", " "))
col4.metric("ROI global", f"{roi_global:.2f}")
# ---------- 4. Les graphiques ----------
st.subheader("📈 Performance des campagnes")
g1, g2 = st.columns(2)

# Graphique 1 : le ROI de chaque campagne, version A et version B côte à côte
fig_roi = px.bar(
    df_filtre, x="campagne", y="roi", color="version", barmode="group",
    title="ROI par campagne (A vs B)",
    labels={"campagne": "Campagne", "roi": "ROI", "version": "Version"},
    text="roi",
)
g1.plotly_chart(fig_roi, width="stretch")

# Graphique 2 : le chiffre d'affaires par secteur
ca_secteur = df_filtre.groupby("secteur", as_index=False)["chiffre_affaires"].sum()
fig_secteur = px.pie(
    ca_secteur, names="secteur", values="chiffre_affaires",
    title="Chiffre d'affaires par secteur", hole=0.4,
)
g2.plotly_chart(fig_secteur, width="stretch")




# ---------- 5. Les A/B tests ----------
st.subheader("🆚 Résultats des A/B tests")

# Pour chaque campagne, on met la version A et la version B sur la même ligne
ab = df_filtre.pivot_table(index="campagne", columns="version", values="roi")
ab = ab.dropna()  # on garde seulement les campagnes qui ont bien une version A et une version B
ab["gagnante"] = ab.apply(lambda ligne: "A" if ligne["A"] > ligne["B"] else "B", axis=1)
ab["écart de ROI"] = (ab["A"] - ab["B"]).abs().round(2)
ab = ab.rename(columns={"A": "ROI version A", "B": "ROI version B"}).reset_index()

st.dataframe(ab, width="stretch", hide_index=True)

nb_b = (ab["gagnante"] == "B").sum()
st.info(f"La version B gagne {nb_b} A/B tests sur {len(ab)}.")


# ---------- 4. Le tableau détaillé ----------
st.subheader("📋 Détail des campagnes")
st.dataframe(
    df_filtre[["date", "campagne", "secteur", "canal", "version", "envois",
               "taux_ouverture", "taux_clic", "taux_desinscription", "cout", "chiffre_affaires", "roi"]],
    width="stretch",
    hide_index=True,
)


st.download_button("📥 Télécharger les résultats", df_filtre.to_csv(index=False),
                   file_name="resultats_campagnes.csv", mime="text/csv")



# ---------- 7. L'analyse par l'IA (Claude) ----------
st.subheader("🤖 Analyse par l'IA")

# La clé API est lue dans une variable d'environnement (jamais écrite dans le code)
cle_api = os.environ.get("ANTHROPIC_API_KEY")

if not cle_api:
    st.warning("Pour activer l'IA, ajoute ta clé API Anthropic dans la variable d'environnement ANTHROPIC_API_KEY.")
else:
    client = anthropic.Anthropic(api_key=cle_api)

    # Les données envoyées à Claude : le détail des campagnes et les A/B tests
    donnees = (
        "Détail des campagnes :\n"
        + df_filtre.drop(columns=["date"]).to_string(index=False)
        + "\n\nRésultats des A/B tests :\n"
        + ab.to_string(index=False)
    )

    def demander_a_claude(consigne):
        reponse = client.messages.create(
            model="claude-sonnet-5-5",
            max_tokens=800,
            system="Tu es un analyste marketing. Tu réponds en français, de façon courte et concrète, "
                   "uniquement à partir des données fournies.",
            messages=[{"role": "user", "content": f"{donnees}\n\n{consigne}"}],
        )
        return reponse.content[0].text

    # Bouton 1 : un résumé automatique avec des recommandations
    if st.button("✨ Analyser les campagnes"):
        with st.spinner("Claude analyse les résultats..."):
            st.markdown(demander_a_claude(
                "Résume en 3 points ce qui a bien marché, ce qui a moins bien marché, "
                "et donne 3 recommandations concrètes pour les prochaines campagnes."
            ))

    # Zone 2 : poser une question en français
    question = st.text_input("Pose une question sur les campagnes", placeholder="Ex. : Quelle campagne a le meilleur ROI ?")
    if question:
        with st.spinner("Claude réfléchit..."):
            st.markdown(demander_a_claude(question))