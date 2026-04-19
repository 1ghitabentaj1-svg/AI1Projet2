
---

## C'est quoi ce projet

c'est une application client-serveur qui predit la qualite de l'air en 4 categories :
**Bonne**, **Moderee**, **Mauvaise**, **Dangereuse**

le backend c'est Flask qui gere les modeles et les predictions
le frontend c'est Streamlit qui affiche tout et permet a l'utilisateur d'interagir

---

## Structure


IA1Projet2/
│
├── client/
│   ├── app.py       # les 3 pages fusionnees (Accueil, Apprentissage, Prediction)
│   └── user.py      # les sliders de saisie (pattern du prof cours 9)
│
├── serveur/
│   ├── serveur.py   # serveur Flask avec les 3 routes
│   ├── model.py     # entrainement, prediction, sauvegarde
│   ├── pollution.csv
│   └── models/      # les .pkl sauvegardes
│
└── README.md

---

## Comment lancer ca

### 1. installer les librairies


pip install flask streamlit scikit-learn pandas matplotlib seaborn numpy requests

### 2. lancer le serveur Flask


cd serveur
python serveur.py


Running on http://127.0.0.1:5000

### 3. lancer Streamlit

dans un **deuxieme terminal** :

cd client
streamlit run app.py

ca ouvre sur `http://localhost:8501`

---

## Les routes API

| Route | Methode | ca fait quoi |
|---|---|---|
| `/train` | POST | entraine les 6 modeles et retourne les metriques + matrices de confusion |
| `/predict` | POST | prend les valeurs des capteurs et retourne la prediction |
| `/models` | GET | liste les modeles disponibles dans le dossier /models |

### exemple pour /predict

ce qu'on envoie(json) :
{
  "modele": "RandomForest",
  "valeurs": {
    "Temperature": 25.0,
    "Humidity": 60.0,
    "PM2.5": 50.0,
    "PM10": 80.0,
    "NO2": 40.0,
    "SO2": 20.0,
    "CO": 5.0,
    "Proximite_zones_industrielles": 10.0,
    "Densite_population": 500.0
  }
}
```

ce qu'on recoit :

{
  "class": 0,
  "label": "Bonne",
  "proba": 0.97
}

---

## Les modeles

| Modele | ca correspond a |
|---|---|
| DTree | Decision Tree |
| LR | Logistic Regression |
| NaiveBayes | Gaussian Naive Bayes |
| KNN | K-Nearest Neighbors (k=10) |
| SVM | Support Vector Machine |
| RandomForest | Random Forest |


---

## Les metriques comparees

- Accuracy
- Precision
- Rappel
- F1-Score
- Matrice de confusion 

---

## Les pages de l'app

**Accueil** — on charge le fichier pollution.csv et on voit la distribution des classes

**Apprentissage** — on choisit les modeles a entrainer, on lance, ca affiche le tableau des scores + les graphiques + les matrices de confusion pour chaque modele

**Prediction** — on choisit un modele, on entre les valeurs avec les sliders, on clique Predire et ca affiche le label + la probabilite