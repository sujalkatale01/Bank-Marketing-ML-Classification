import streamlit as st
import pandas as pd
import json

from pathlib import Path
from src.predict import predict_subscription

ROOT = Path(__file__).resolve().parents[1]

st.set_page_config(
    page_title = "Bank Marketing Prediction",
    page_icon = "🏦",
    layout = "wide"
)

st.markdown("""
<style>
    [data-testid="stAppViewContainer"]{
        background-image: url("https://images.moneycontrol.com/static-mcnews/2026/10/20261031023846_cards_banking_financial-services_banK3.jpg?impolicy=website&width=1600&height=900");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
    }
</style>
""", unsafe_allow_html=True)

st.sidebar.title("🏦 BANK ML SYSTEM")
 
st.sidebar.write(
    "Machine Learning Based "   
)
st.sidebar.write(
   "Bank Subscription Prediction"  
)

st.sidebar.divider()

st.sidebar.info(
    "This application predict wheather "
    "a customer may subscribe to a term deposite."
)

st.title("Bank Marketing Subscription Prediction")

st.write(

    "Enter customer details below to predict"
    "the likelihood of subscribing to a term diposit."
)

st.divider()