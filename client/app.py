import streamlit as st
import pandas as pd
import requests
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from user import user_input

st.set_page_config(page_title="Qualité de l'air")

URL_TRAIN   = "http://127.0.0.1:5000/train"
URL_MODELS  = "http://127.0.0.1:5000/models"
URL_PREDICT = "http://127.0.0.1:5000/predict"

page = st.sidebar.radio("Navigation", ["Accueil", "Apprentissage", "Prédiction"])


if page == "Accueil":

    st.title("Qualité de l'air")

    st.write("""
Application de classification :
Bonne / Modérée / Mauvaise / Dangereuse
""")

    st.sidebar.header("Charger le dataset")

    csv_file = st.sidebar.file_uploader("pollution.csv", type=["csv"])

    if csv_file is not None:
        data = pd.read_csv(csv_file)
        data = data.fillna(data.median(numeric_only=True))

        st.write(data.head())

        st.write("Distribution des classes :")
        st.write(
            data.iloc[:, -1].value_counts().rename({
                0: 'Bonne',
                1: 'Modérée',
                2: 'Mauvaise',
                3: 'Dangereuse'
            })
        )

elif page == "Apprentissage":

    st.title("Apprentissage et comparaison")

    modeles_dispo = ['DTree','LR','NaiveBayes','KNN','SVM','RandomForest']

    modeles_choisis = st.multiselect(
        "Choisir les modèles à entraîner",
        modeles_dispo,
        default=modeles_dispo
    )

    if st.button("Lancer apprentissage"):
        try:
            rep = requests.post(URL_TRAIN, timeout=120)
            data = rep.json()

            if data["status"] == "success":

                resultats = data["resultats"]
                matrices  = data["matrices"]

                df = pd.DataFrame(resultats)
                df = df[df["Modele"].isin(modeles_choisis)]
                st.success("Apprentissage terminé")
                st.write(df)

                metrics = ["Accuracy", "Precision", "Recall", "F1-Score"]

                for metric in metrics:
                    st.subheader(metric)

                    fig, ax = plt.subplots(figsize=(8, 4))
                    ax.bar(df["Modele"], df[metric], color='skyblue')
                    ax.set_ylim(0, 1)

                    st.pyplot(fig)
                    plt.close(fig)

                st.subheader("Matrices de confusion")

                labels = ['Bonne', 'Modérée', 'Mauvaise', 'Dangereuse']

                for nom in modeles_choisis:
                    if nom in matrices:
                        st.write(f"**{nom}**")

                        mat = np.array(matrices[nom])

                        fig, ax = plt.subplots(figsize=(5, 4))
                        sns.heatmap(
                            mat,
                            annot=True,
                            fmt='d',
                            cmap='Blues',
                            xticklabels=labels,
                            yticklabels=labels,
                            ax=ax
                        )
                        ax.set_xlabel("Prédit")
                        ax.set_ylabel("Réel")

                        st.pyplot(fig)
                        plt.close(fig)

            else:
                st.error("Erreur apprentissage")

        except:
            st.error("Erreur serveur Flask")

elif page == "Prédiction":

    st.title("Prédiction")

    try:
        rep = requests.get(URL_MODELS, timeout=3)
        modeles = rep.json()["modeles"]
    except:
        modeles = []
        st.error("Erreur connexion serveur — Flask est-il lancé ?")

    if modeles:

        st.sidebar.header("Entrer les valeurs")

        modele = st.sidebar.selectbox("Choisir un modèle", modeles)

        valeurs = user_input()

        analyse = {
            "modele": modele,
            "valeurs": valeurs
        }

        st.write("Données :", analyse)

        if st.button("Prédire"):
            try:
                rep = requests.post(URL_PREDICT, json=analyse, timeout=10)
                res = rep.json()

                st.subheader("Résultat")
                st.write("Classe :", res["label"])
                st.write("Probabilité :", round(res["proba"] * 100, 2), "%")

            except:
                st.error("Erreur prédiction")

    else:
        st.warning("Aucun modèle disponible")