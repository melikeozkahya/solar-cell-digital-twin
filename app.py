import streamlit as st
import pandas as pd
import joblib
from model import ROOT, FEATURES, BOUNDS
st.title('Solar cell process simulator')
st.caption('Educational digital twin prototype — synthetic data, not validated for real manufacturing.')
path=ROOT/'outputs'/'model.joblib'
if not path.exists():
    st.error('Run python model.py first.'); st.stop()
model=joblib.load(path)
values=[st.slider(k,float(lo),float(hi),float((lo+hi)/2)) for k,(lo,hi) in zip(FEATURES,BOUNDS)]
row=pd.DataFrame([values],columns=FEATURES)
st.metric('Predicted efficiency',f'{model.predict(row)[0]:.2f}%')
feature=st.selectbox('Sensitivity analysis',FEATURES)
lo,hi=BOUNDS[FEATURES.index(feature)]
import numpy as np
sweep=pd.concat([row]*50,ignore_index=True); sweep[feature]=np.linspace(lo,hi,50)
sweep['Predicted efficiency (%)']=model.predict(sweep)
st.line_chart(sweep.set_index(feature)['Predicted efficiency (%)'])
st.caption('One-factor sensitivity: other inputs held constant. Not a causal or production recommendation.')
