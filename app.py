import pandas as pd
import numpy as np
import streamlit as st
import tensorflow as tf
import pickle
from sklearn.preprocessing import StandardScaler, LabelEncoder, OneHotEncoder

#loading the model and pickle files
model = tf.keras.models.load_model("model.h5")

with open("label_encoder_gender.pkl" , "rb") as file :
    label_encoder_gender = pickle.load(file)

with open("onehot_encoder_geo.pkl" , "rb") as file :
    onehot_encoder_geo = pickle.load(file)

with open("scaler.pkl" , "rb") as file :
    scaler = pickle.load(file)

# Steamlit APP
st.title("Customer Exiting Prediction")

geography = st.selectbox("Geography", onehot_encoder_geo.categories_[0])
gender = st.selectbox("Gender", label_encoder_gender.classes_)
age = st.slider("Age" , 18, 90)
balance = st.number_input("Balance", 0)
credit_score = st.number_input("Credit Score", 0, 900)
est_sal = st.number_input("Estimated Salary", 0)
tenure = st.slider("Tenure", 0 ,10)
num_of_products = st.slider("Number of Products", 0, 4)
has_cr_card = st.selectbox("Has Credit Card", [0, 1])
is_active_member = st.selectbox("Is Active Member", [0, 1])

input_df = pd.DataFrame({
    "CreditScore" : [credit_score],
    "Gender" : [label_encoder_gender.transform([gender])[0]] , 
    "Age" : [age],
    "Tenure" : [tenure],
    "Balance" : [balance],
    "NumOfProducts" : [num_of_products],
    "HasCrCard" : [has_cr_card],
    "IsActiveMember" : [is_active_member],
    "EstimatedSalary" : [est_sal]
})

geo_encoder = onehot_encoder_geo.transform([geography]).toarray
geo_encoder_df = pd.DataFrame(geo_encoder , columns= onehot_encoder_geo.get_feature_names_out["Geography"])

final_df = pd.concat([input_df.reset_index(drop=True) , geo_encoder_df] , axis=1)

scaled_data = scaler.transform(final_df)

#prediction 
pred = mdoel.predict(scaled_data)
pred_probab = pred[0][0]

st.write("The probability of customer exiting:",pred_probab)

if pred_probab > 0.5 :
    st.write("The customer will exit")
else :
    st.write("The customer wont exit")