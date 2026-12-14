from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.dummy import DummyClassifier

BASE = Path(__file__).resolve().parent

def main():
    datos = pd.read_csv(BASE / 'datos.csv')
    assert not datos.isna().any().any()
    assert not datos.duplicated().any()
    X = datos.drop(columns=['congestion'])
    y = datos['congestion']
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=.25, random_state=42, stratify=y)
    modelo = DecisionTreeClassifier(max_depth=5, min_samples_leaf=5, random_state=42)
    modelo.fit(Xtr, ytr)
    pred = modelo.predict(Xte)
    base = DummyClassifier(strategy='most_frequent').fit(Xtr, ytr)
    assert len(pred) == len(yte)
    assert set(pred) <= set(y)
    print(f'Entrenamiento: {len(Xtr)}; prueba: {len(Xte)}')
    print(f'Exactitud: {accuracy_score(yte,pred):.3f}; referencia: {base.score(Xte,yte):.3f}')
    print(classification_report(yte,pred,zero_division=0))
    print('Matriz (alta, baja, media):\n', confusion_matrix(yte,pred,labels=['alta','baja','media']))
    print(export_text(modelo, feature_names=list(X.columns)))
    casos = pd.DataFrame([[7,1,110,2,8],[11,0,20,8,1]],columns=X.columns)
    print('Predicciones de ejemplo:', modelo.predict(casos))

if __name__ == '__main__':
    main()
