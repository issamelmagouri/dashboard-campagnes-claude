import pandas as pd

# Afficher toutes les colonnes dans le terminal
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

# 1. Lire les données
df = pd.read_csv("campagnes.csv")

# 2. Calculer les indicateurs (en %)
df["taux_ouverture"] = (df["ouvertures"] / df["envois"] * 100).round(1)
df["taux_clic"] = (df["clics"] / df["envois"] * 100).round(2)
df["taux_desinscription"] = (df["desinscriptions"] / df["envois"] * 100).round(2)

# 3. Calculer le ROI : (ce que ça rapporte - ce que ça coûte) / ce que ça coûte
df["roi"] = ((df["chiffre_affaires"] - df["cout"]) / df["cout"]).round(2)

# 4. Trouver la version gagnante de chaque A/B test (celle qui a le meilleur ROI)
idx_gagnants = df.groupby("campagne")["roi"].idxmax()
gagnants = df.loc[idx_gagnants, ["campagne", "canal", "version", "taux_clic", "roi"]]

# 5. Afficher les résultats
print(df[["campagne", "version", "taux_ouverture", "taux_clic", "taux_desinscription", "roi"]])
print()
print("Versions gagnantes :")
print(gagnants)