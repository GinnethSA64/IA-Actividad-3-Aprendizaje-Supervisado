from pathlib import Path
import numpy as np
import pandas as pd
rng = np.random.default_rng(42)
n=600
hora=rng.integers(5,23,n)
laboral=rng.integers(0,2,n)
pico=np.isin(hora,[6,7,8,16,17,18]).astype(int)
pasajeros=np.clip((25+40*pico+15*laboral+rng.normal(0,20,n)).astype(int),0,150)
buses=rng.integers(2,10,n)
retraso=rng.integers(0,16,n)
indice=pasajeros-5*buses+2*retraso+rng.normal(0,12,n)
clase=np.where(indice<20,'baja',np.where(indice<55,'media','alta'))
df=pd.DataFrame(dict(hora=hora,laboral=laboral,pasajeros=pasajeros,buses=buses,retraso=retraso,congestion=clase)).drop_duplicates()
df.to_csv(Path(__file__).resolve().parent/'datos.csv',index=False)
