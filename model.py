from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
import joblib
ROOT=Path(__file__).resolve().parent
FEATURES=['temperature_c','coating_nm','speed_m_min','humidity_pct']
BOUNDS=[(140,200),(65,95),(1,3),(20,60)]
def generate(n=2500):
    rng=np.random.default_rng(42)
    x=pd.DataFrame({k:rng.uniform(lo,hi,n) for k,(lo,hi) in zip(FEATURES,BOUNDS)})
    t,c,s,h=[x[k] for k in FEATURES]
    x['efficiency_pct']=23-.002*(t-172)**2-.012*(c-80)**2-.7*(s-1.8)**2-.001*(h-35)**2+rng.normal(0,.25,n)
    return x

def run():
    out=ROOT/'outputs'; out.mkdir(exist_ok=True); data=ROOT/'data'; data.mkdir(exist_ok=True)
    df=generate(); df.to_csv(data/'synthetic_cells.csv',index=False)
    X=df[FEATURES]; y=df.efficiency_pct
    Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42)
    model=RandomForestRegressor(n_estimators=150,min_samples_leaf=3,random_state=42,n_jobs=-1).fit(Xtr,ytr)
    pred=model.predict(Xte)
    metrics={'mae_percentage_points':mean_absolute_error(yte,pred),'r2':r2_score(yte,pred),'baseline_mae':mean_absolute_error(yte,np.full(len(yte),ytr.mean()))}
    pd.DataFrame([metrics]).to_csv(out/'metrics.csv',index=False)
    pd.DataFrame({'actual':yte,'predicted':pred}).to_csv(out/'test_predictions.csv',index=False)
    joblib.dump(model,out/'model.joblib')
    plt.scatter(yte,pred,alpha=.35); lo=min(yte.min(),pred.min()); hi=max(yte.max(),pred.max()); plt.plot([lo,hi],[lo,hi]); plt.xlabel('Simulated actual efficiency (%)'); plt.ylabel('Predicted efficiency (%)'); plt.tight_layout(); plt.savefig(out/'predictions.png',dpi=150); plt.close()
    print(metrics)
if __name__=='__main__': run()
