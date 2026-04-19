import warnings
warnings.filterwarnings('ignore')

import pickle
import os
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

from sklearn.tree import DecisionTreeClassifier as DTC
from sklearn.linear_model import LogisticRegression as LR
from sklearn.naive_bayes import GaussianNB as NB
from sklearn.neighbors import KNeighborsClassifier as KNN
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier as RFC

from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score,confusion_matrix

MODELS_DIR = os.path.join(os.path.dirname(__file__), 'models')
os.makedirs(MODELS_DIR, exist_ok=True)

def get_models():
    models=[]
    models.append(('DTree',       DTC()))
    models.append(('LR',          LR(solver='newton-cg',max_iter=1000)))
    models.append(('NaiveBayes',  NB()))
    models.append(('KNN',         KNN(n_neighbors=10)))
    models.append(('SVM',         SVC(probability=True)))
    models.append(('RandomForest',RFC()))
    return models

def charger_data(chemin):
    data=pd.read_csv(chemin)
    data=data.fillna(data.median(numeric_only=True))

    DataML=data.values
    X=DataML[:,:-1]
    Y=DataML[:,-1]

    return X,Y,data

def entrainer_comparer(chemin):

    X,Y,data = charger_data(chemin)

    x_train,x_test,y_train,y_test = train_test_split(
        X,Y,test_size=0.3,random_state=42
    )

    scaler=StandardScaler()
    x_train_sc=scaler.fit_transform(x_train)
    x_test_sc =scaler.transform(x_test)

    resultats=[]
    matrices={}

    for nom,model in get_models():

        model.fit(x_train_sc,y_train)
        y_pred=model.predict(x_test_sc)

        accuracy =accuracy_score(y_test,y_pred)
        precision=precision_score(y_test,y_pred,average='weighted')
        recall   =recall_score(y_test,y_pred,average='weighted')
        f1       =f1_score(y_test,y_pred,average='weighted')
        matrice  =confusion_matrix(y_test,y_pred)

        matrices[nom]=matrice

        pickle.dump(model, open(os.path.join(MODELS_DIR,f'{nom}.pkl'),'wb'))
        pickle.dump(scaler,open(os.path.join(MODELS_DIR,f'{nom}_scaler.pkl'),'wb'))

        resultats.append({
            'Modele'   :nom,
            'Accuracy' :round(accuracy,4),
            'Precision':round(precision,4),
            'Recall'   :round(recall,4),
            'F1-Score' :round(f1,4)
        })

    return resultats,matrices,data

def pred_proba(nom_modele,data):

    model =pickle.load(open(os.path.join(MODELS_DIR,f'{nom_modele}.pkl'),'rb'))
    scaler=pickle.load(open(os.path.join(MODELS_DIR,f'{nom_modele}_scaler.pkl'),'rb'))

    data_sc=scaler.transform(data.values)

    pred=int(model.predict(data_sc)[0])
    prob=model.predict_proba(data_sc)[0][pred]

    return pred,prob

def lister_modeles():
    fichiers=os.listdir(MODELS_DIR)
    return sorted([f.replace('.pkl','') for f in fichiers if f.endswith('.pkl') and '_scaler' not in f])