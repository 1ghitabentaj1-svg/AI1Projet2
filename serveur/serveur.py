from flask import Flask,request,jsonify
import pandas as pd
import os

from model import pred_proba,entrainer_comparer,lister_modeles

app=Flask(__name__)

@app.route('/predict',methods=['POST'])
def predict():
    data=request.get_json(force=True)
    nom_modele=data.get('modele','RandomForest')
    valeurs=data.get('valeurs',{})
    new_data=pd.DataFrame(valeurs,index=[0])
    pred,prob=pred_proba(nom_modele,new_data)
    labels={0:'Bonne',1:'Modérée',2:'Mauvaise',3:'Dangereuse'}
    label=labels.get(pred,'Inconnue')
    print(f'pred:{pred} ({label})-->proba:{round(prob*100,2)} %')
    dict_result={'class':pred,'label':label,'proba':prob}
    return jsonify(dict_result)

@app.route('/train',methods=['POST'])
def train():
    try:
        chemin = os.path.join(os.path.dirname(__file__), 'pollution.csv')
        resultats, matrices, data = entrainer_comparer(chemin)

        matrices_json = {nom: mat.tolist() for nom, mat in matrices.items()}

        return jsonify({'status':'success','resultats':resultats,'matrices':matrices_json})
    except Exception as e:
        return jsonify({'status':'error','message':str(e)})

@app.route('/models',methods=['GET'])
def models():
    liste=lister_modeles()
    return jsonify({'modeles':liste})    

if __name__=='__main__':
    app.run(debug=True,port=5000)