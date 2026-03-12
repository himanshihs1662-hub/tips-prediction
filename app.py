import streamlit as st
import pickle
import pandas as pd
model = pickle.load(open('tips_model.pkl','rb'))
st.title("Tip Prediction App")
total_bill = st.number_input("total Bill")
size = st.number_input("size")
sex = st.selectbox("Sex",['Male','Female'])
smoker = st.selectbox("smoker",['Yes','No'])
day = st.selectbox("day",['Thur','Friday','Saturday','Sunday'])
time = st.selectbox("time",['Lunch','Dinner'])
input_data = pd.DataFrame({
    'total_bill':[total_bill],
    'size':[size],
    'sex':[sex],
    'smoker':[smoker],
    'day':[day],
    'time':[time]
})
if st.button("predict tip"):
    prediction = model.predict(input_data)
    st.success(f"predicted tip:{prediction[0]:2f}")
