# 📊 Tableau de bord IA des campagnes marketing

Application web d'analyse de campagnes **email et SMS**, construite avec **Python, pandas, Streamlit et Plotly**, avec une **analyse automatique par l'IA (Claude d'Anthropic)**.

L'application calcule automatiquement les indicateurs clés des campagnes (taux d'ouverture, taux de clic, taux de désinscription, ROI), compare les versions des **A/B tests**, affiche le tout dans un **tableau de bord interactif**, et demande à **Claude** de résumer les résultats et de proposer des recommandations concrètes.

> ⚠️ **Les données utilisées sont fictives.** Elles imitent les statistiques qu'un outil d'envoi comme Brevo et une base de données de leads pourraient fournir.

![Aperçu de l'application](images/apercu.png)

---

## Sommaire

1. [Contexte du projet](#1-contexte-du-projet)
2. [Fonctionnalités](#2-fonctionnalités)
3. [Technologies utilisées](#3-technologies-utilisées)
4. [Structure du projet](#4-structure-du-projet)
5. [Installation](#5-installation)
6. [Configuration de la clé API Claude](#6-configuration-de-la-clé-api-claude)
7. [Lancer l'application](#7-lancer-lapplication)
8. [Les données](#8-les-données)
9. [Les indicateurs calculés](#9-les-indicateurs-calculés)
10. [Fonctionnement détaillé de l'application](#10-fonctionnement-détaillé-de-lapplication)
11. [L'analyse par l'IA](#11-lanalyse-par-lia)
12. [Ce que montrent les données d'exemple](#12-ce-que-montrent-les-données-dexemple)
13. [Utilisation en conditions réelles](#13-utilisation-en-conditions-réelles)
14. [Limites](#14-limites)
15. [Améliorations possibles](#15-améliorations-possibles)
16. [Auteur](#16-auteur)

---

## 1. Contexte du projet

Dans une entreprise de marketing digital ou de génération de leads, les équipes envoient chaque semaine de nombreuses campagnes email et SMS. Pour chaque campagne, elles testent souvent **deux versions** (un **A/B test**), par exemple deux objets d'email différents, afin de garder celle qui fonctionne le mieux.

Le **reporting** de ces campagnes est souvent fait **à la main** : récupérer les statistiques, les copier dans Excel, calculer les taux et le ROI, puis rédiger une synthèse. C'est long, répétitif et source d'erreurs.

**Objectif du projet :** automatiser ce reporting dans une application unique qui :

- calcule automatiquement tous les indicateurs ;
- désigne la version gagnante de chaque A/B test ;
- affiche les résultats dans un tableau de bord interactif ;
- transforme les chiffres en **recommandations concrètes** grâce à l'IA.

---

## 2. Fonctionnalités

| Fonctionnalité | Description |
|---|---|
| 🔎 **Filtres** | Filtrer les campagnes par **canal** (Email, SMS) et par **secteur** (Habitat, Crédit, Assurances, Immobilier). Tout le tableau de bord se met à jour automatiquement. |
| 🔢 **Chiffres clés (KPI)** | Nombre de messages envoyés, taux de clic moyen, chiffre d'affaires total et ROI global. |
| 📈 **Graphique du ROI** | Comparaison du ROI des versions A et B de chaque campagne, en barres côte à côte. |
| 🍩 **Répartition du chiffre d'affaires** | Part du chiffre d'affaires de chaque secteur, en graphique « donut ». |
| 🆚 **Résultats des A/B tests** | Tableau avec le ROI de chaque version, la version gagnante et l'écart de ROI, plus une phrase de synthèse. |
| 📋 **Détail des campagnes** | Tableau interactif de toutes les campagnes et de leurs indicateurs (triable par colonne). |
| 📥 **Téléchargement** | Bouton pour télécharger les résultats filtrés au format CSV. |
| 🤖 **Analyse par l'IA** | Un bouton « Analyser » : Claude résume les résultats et propose 3 recommandations. |
| 💬 **Questions en français** | Une zone de texte pour poser une question libre sur les campagnes (ex. : « Quelle campagne a le meilleur ROI ? »). |

---

## 3. Technologies utilisées

| Outil | Rôle dans le projet |
|---|---|
| **Python** | Langage du projet |
| **pandas** | Lecture des données, calculs des indicateurs, regroupements et tableau croisé des A/B tests |
| **Streamlit** | Construction de l'application web : page, filtres, chiffres clés, tableaux, boutons |
| **Plotly Express** | Graphiques interactifs (survol, zoom, légende cliquable) |
| **Anthropic (Claude)** | Analyse des résultats et réponses aux questions en langage naturel |

**Pourquoi ces choix ?**

- **Streamlit** permet de créer une application web de données entièrement en Python, sans HTML ni JavaScript.
- **Plotly** produit des graphiques **interactifs**, mieux adaptés à un tableau de bord que des images fixes (comme avec Matplotlib).
- **Claude** transforme des chiffres en **insights exploitables**, c'est-à-dire en conclusions accompagnées d'actions concrètes.

---

## 4. Structure du projet

```
dashboard-campagnes-claude/
├── app.py              # L'application Streamlit (tableau de bord + IA)
├── calculauto.py       # Script de test : calcule les indicateurs et affiche les gagnants dans le terminal
├── campagnes.csv       # Les données fictives des campagnes
├── requirements.txt    # La liste des bibliothèques à installer
├── README.md           # Ce fichier
└── images/
    └── apercu.png      # Capture d'écran de l'application
```

---

## 5. Installation

**Prérequis :** Python 3.10 ou plus récent.

1. **Récupérer le projet** (cloner le dépôt ou télécharger le dossier) :

```bash
git clone https://github.com/issamelmagouri/dashboard-campagnes-claude.git
cd dashboard-campagnes-claude
```

2. **(Conseillé) Créer un environnement virtuel :**

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

3. **Installer les bibliothèques :**

```bash
pip install -r requirements.txt
```

Contenu de `requirements.txt` :

```
streamlit
pandas
plotly
anthropic
```

---

## 6. Configuration de la clé API Claude

La partie IA a besoin d'une **clé API Anthropic**. **Le reste de l'application fonctionne sans clé** : un message indique simplement que l'IA n'est pas activée.

1. Créer un compte sur [console.anthropic.com](https://console.anthropic.com), ajouter un peu de crédit, puis créer une clé dans **API Keys**.
2. Définir la clé dans une **variable d'environnement**, dans le terminal où l'application sera lancée :

```powershell
# Windows (PowerShell)
$env:ANTHROPIC_API_KEY="sk-ant-..."
```

```bash
# macOS / Linux
export ANTHROPIC_API_KEY="sk-ant-..."
```

> 🔒 **Sécurité :** la clé n'est **jamais écrite dans le code**. Elle est lue avec `os.environ.get("ANTHROPIC_API_KEY")`. Ne la publiez jamais sur GitHub.

---

## 7. Lancer l'application

```bash
streamlit run app.py
```

L'application s'ouvre automatiquement dans le navigateur, à l'adresse `http://localhost:8501`.

> Une application Streamlit se lance avec `streamlit run`, et non avec `python app.py`.

Pour tester uniquement les calculs dans le terminal :

```bash
python calculauto.py
```

---

## 8. Les données

Le fichier `campagnes.csv` contient **12 lignes** : **6 campagnes**, chacune avec une **version A** et une **version B**.

Chaque ligne représente **une version d'une campagne** (et non une personne).

| Colonne | Description | Source en conditions réelles |
|---|---|---|
| `date` | Date d'envoi de la campagne | Outil d'envoi (Brevo) |
| `campagne` | Nom de la campagne | Outil d'envoi |
| `secteur` | Secteur : Habitat, Crédit, Assurances, Immobilier | Équipe marketing |
| `canal` | Email ou SMS | Outil d'envoi |
| `version` | Version de l'A/B test : A ou B | Outil d'envoi |
| `envois` | Nombre de messages envoyés | Outil d'envoi |
| `ouvertures` | Nombre d'emails ouverts (**vide pour les SMS**, qui ne permettent pas de mesurer l'ouverture) | Outil d'envoi |
| `clics` | Nombre de clics sur le lien du message | Outil d'envoi |
| `desinscriptions` | Nombre de désinscriptions | Outil d'envoi |
| `cout` | Coût de la campagne, en euros | Outil d'envoi / comptabilité |
| `chiffre_affaires` | Chiffre d'affaires généré par la campagne, en euros | Base de données de l'entreprise |

---

## 9. Les indicateurs calculés

| Indicateur | Formule | Exemple |
|---|---|---|
| **Taux d'ouverture** | ouvertures ÷ envois × 100 | 900 ÷ 5 000 × 100 = **18 %** |
| **Taux de clic** | clics ÷ envois × 100 | 150 ÷ 5 000 × 100 = **3 %** |
| **Taux de désinscription** | désinscriptions ÷ envois × 100 | 10 ÷ 5 000 × 100 = **0,2 %** |
| **ROI** | (chiffre d'affaires − coût) ÷ coût | (1 200 − 200) ÷ 200 = **5** |

**Lecture du ROI :** un ROI de 5 signifie que, pour **1 € dépensé**, la campagne a rapporté **5 € de bénéfice**.

- ROI > 0 : campagne rentable ✅
- ROI = 0 : la campagne rapporte exactement ce qu'elle coûte
- ROI < 0 : campagne qui fait perdre de l'argent ❌

**Indicateurs globaux (chiffres clés) :** ils sont calculés **sur les totaux** de la sélection, et non comme une moyenne des taux de chaque campagne, afin de tenir compte du volume de chaque envoi :

- taux de clic moyen = total des clics ÷ total des envois × 100 ;
- ROI global = (chiffre d'affaires total − coût total) ÷ coût total.

**Version gagnante d'un A/B test :** la version qui a le **meilleur ROI**. Le ROI est préféré au taux de clic, car une version peut obtenir moins de clics tout en rapportant davantage.

---

## 10. Fonctionnement détaillé de l'application

Le fichier `app.py` est organisé en **7 parties**.

### 1. Chargement des données et calculs

```python
@st.cache_data
def charger_donnees():
    df = pd.read_csv("campagnes.csv")
    df["taux_ouverture"] = (df["ouvertures"] / df["envois"] * 100).round(1)
    ...
```

- `pd.read_csv` lit le fichier et le transforme en tableau pandas.
- Les nouvelles colonnes (taux et ROI) sont calculées **pour toutes les lignes en une seule opération**.
- `@st.cache_data` garde les données **en mémoire** : le fichier n'est pas relu à chaque clic sur un filtre.

### 2. Les filtres

```python
canaux = st.sidebar.multiselect("Canal", options=..., default=...)
df_filtre = df[df["canal"].isin(canaux) & df["secteur"].isin(secteurs)]
```

- `st.sidebar.multiselect` crée une liste de choix dans la **barre latérale**.
- `isin()` garde uniquement les lignes qui correspondent aux choix.
- Si aucune campagne ne correspond, un message s'affiche et `st.stop()` arrête la page, pour éviter les erreurs.

### 3. Les chiffres clés

- `st.columns(4)` découpe la page en 4 colonnes.
- `.metric()` affiche un grand chiffre avec son libellé.

### 4. Les graphiques (Plotly)

- **ROI par campagne :** `px.bar(..., color="version", barmode="group")` affiche les barres A et B **côte à côte**.
- **Chiffre d'affaires par secteur :** `groupby("secteur").sum()` additionne le chiffre d'affaires par secteur, puis `px.pie(..., hole=0.4)` dessine un graphique « donut ».
- Les graphiques sont affichés avec `st.plotly_chart`.

### 5. Les A/B tests

```python
ab = df_filtre.pivot_table(index="campagne", columns="version", values="roi")
ab["gagnante"] = ab.apply(lambda ligne: "A" if ligne["A"] > ligne["B"] else "B", axis=1)
```

- `pivot_table` réorganise le tableau : **une ligne par campagne**, avec le ROI de A et celui de B **côte à côte** (comme un tableau croisé dynamique dans Excel).
- `dropna()` retire les campagnes dont une version manque (selon les filtres).
- `apply` désigne la version gagnante ligne par ligne.
- L'**écart de ROI** est la différence absolue entre A et B.
- `st.info` affiche une phrase de synthèse (ex. : « La version B gagne 4 A/B tests sur 6 »).

### 6. Le détail et le téléchargement

- `st.dataframe` affiche un tableau interactif (triable).
- `st.download_button` permet de télécharger les résultats filtrés au format CSV.

### 7. L'analyse par l'IA

Voir la partie suivante.

---

## 11. L'analyse par l'IA

L'application envoie à **Claude** :

- le **détail des campagnes** filtrées ;
- les **résultats des A/B tests** ;
- une **consigne**.

Les tableaux pandas sont convertis en texte avec `to_string()` avant l'envoi.

```python
reponse = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=800,
    system="Tu es un analyste marketing. Tu réponds en français, de façon courte et concrète, "
           "uniquement à partir des données fournies.",
    messages=[{"role": "user", "content": f"{donnees}\n\n{consigne}"}],
)
```

- **`system`** définit le rôle de Claude et lui demande de s'appuyer **uniquement sur les données fournies**.
- **`max_tokens`** limite la longueur de la réponse.

**Deux usages :**

1. **Bouton « ✨ Analyser les campagnes »** : Claude résume ce qui a bien marché et moins bien marché, puis propose **3 recommandations concrètes**.
2. **Zone de question** : l'utilisateur pose une question en français, et Claude y répond à partir des données.

**Exemple d'insight exploitable attendu :**
> « La version B de "Solaire novembre", avec le prénom dans l'objet, a obtenu un ROI de 5 contre 3 pour la version A. → Personnaliser l'objet avec le prénom dans les prochaines campagnes email. »

> Les réponses de l'IA doivent toujours être **vérifiées** par un humain avant toute décision.

---

## 12. Ce que montrent les données d'exemple

Avec l'ensemble des données (aucun filtre) :

| Indicateur | Valeur |
|---|---|
| Messages envoyés | **66 000** |
| Taux de clic moyen | **2,26 %** |
| Chiffre d'affaires | **12 200 €** |
| ROI global | **2,51** |

**Résultats des A/B tests :**

| Campagne | ROI A | ROI B | Gagnante |
|---|---|---|---|
| Crédit express | 1,00 | 2,17 | B |
| Investissement locatif | 1,92 | 4,42 | B |
| Mutuelle santé | 2,44 | 1,81 | A |
| Pompe à chaleur | 2,75 | 1,50 | A |
| Regroupement de crédits | 2,21 | 3,46 | B |
| Solaire novembre | 3,00 | 5,00 | B |

👉 La **version B gagne 4 A/B tests sur 6**. Le secteur **Habitat** génère la plus grande part du chiffre d'affaires (**36,9 %**), devant le **Crédit** (**30,3 %**).

À noter : une version gagnante est comparée **uniquement à sa version adverse**, et non aux autres campagnes. Par exemple, « Mutuelle santé » A gagne avec un ROI de 2,44, même si ce ROI est inférieur à celui d'autres campagnes.

---

## 13. Utilisation en conditions réelles

Dans ce projet, les données proviennent d'un fichier CSV fictif. En entreprise, l'application pourrait être alimentée **automatiquement** :

```
API de l'outil d'envoi (ex. Brevo)  ──►  statistiques : envois, ouvertures, clics, désinscriptions
Base de données (requête SQL)        ──►  chiffre d'affaires par campagne et par version
                    │
                    ▼
        pandas : fusion des deux sources (merge)
                    │
                    ▼
   Application Streamlit  +  analyse par Claude
```

**Exemple de requête SQL** pour calculer le chiffre d'affaires de chaque campagne à partir d'une table de leads :

```sql
SELECT campagne,
       version,
       COUNT(*)        AS nb_leads,
       SUM(prix_vente) AS chiffre_affaires
FROM leads
GROUP BY campagne, version;
```

La récupération pourrait être planifiée chaque matin avec un script Python ou un outil d'automatisation (Make, Zapier ou n8n).

---

## 14. Limites

- Les **données sont fictives** et peu nombreuses (12 lignes).
- La **récupération des données n'est pas automatisée** : l'application lit un fichier CSV.
- La version gagnante est choisie uniquement sur le **ROI**, **sans test statistique** : sur de petits volumes, l'écart entre A et B peut être dû au hasard.
- Le **taux d'ouverture** des emails est un indicateur imparfait (blocage des images, ouvertures automatiques).
- L'analyse par l'IA nécessite une **clé API payante**, et ses réponses doivent être vérifiées.

---

## 15. Améliorations possibles

- 🚨 **Alertes automatiques** quand un indicateur dépasse un seuil (ex. : taux de désinscription anormal).
- 📅 **Filtre par période**.
- 📤 **Import d'un fichier CSV** directement depuis l'application (ex. : un export Brevo).
- 🔌 **Connexion directe** à l'API Brevo et à une base de données SQL.
- 📐 **Test de significativité statistique** des A/B tests (ex. : test du khi-deux sur les taux de clic).
- 💶 Nouveaux indicateurs : **coût par clic**, **coût par lead**.
- 🗂️ **Onglets** pour organiser la page (Vue d'ensemble, A/B tests, Détail).
- ☁️ **Déploiement en ligne** avec Streamlit Community Cloud.

---

## 16. Auteur

**Issam El Magouri**
Étudiant en MSc Big Data & Intelligence Artificielle à l'ESTIAM Paris

- LinkedIn : *Issam El Magouri*
- Email : elmagouriissam803@gmail.com
