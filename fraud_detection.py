import streamlit as st  
import pandas as pd
import joblib
model=joblib.load('Fraud_detection.pkl')
st.title('Fraud Detection prediction app')
st.markdown('please enter the trasaction details and use the predict button')
st.divider()
transaction_type=st.selectbox('transcation type',['PAYMENT','TRANSFER','CASH_OUT','DEPOSIT'])
amount=st.number_input('Amount',min_value=0.0,value=1000.0)
oldbalanceOrg=st.number_input('old balance sender',min_value=0.0,value=10000.0)
newbalanceOrig=st.number_input('new balance sender',min_value=0.0,value=9000.0)
oldbalanceDest=st.number_input('old balacne reciever',min_value=0.0,value=0.0)
newbalanceDest=st.number_input('new balance reciever',min_value=0.0,value=0.0)
if st.button('predict'):
    input_data=pd.DataFrame([{
        'type':transaction_type,
        'amount':amount,
        'oldbalanceOrg':oldbalanceOrg,
        'newbalanceOrig':newbalanceOrig,
        'oldbalanceDest':oldbalanceDest,
        'newbalanceDest':newbalanceDest
    }
        
    ])
    
    prediction=model.predict(input_data)[0]
    st.subheader(f"prediction:'{int(prediction)}'")
    if prediction==1:
        st.error('the transaction may be fraud')
    else:
        st.success('the transaction looks like it is not fraud')

