import streamlit as st
import pandas as pd
import pickle

# Load your trained model
model = pickle.load(open("expresso_model.pkl", "rb"))

st.title("📊 Expresso Customer Churn Prediction App")

st.markdown("### Enter customer details below to predict churn:")

# Input fields based on your dataset columns
REGION = st.text_input("Region (e.g. NORTH, SOUTH, EAST, WEST)")
TENURE = st.number_input("Tenure (Months)", min_value=0)
MONTANT = st.number_input("Montant (Recharge Amount)", min_value=0.0)
FREQUENCE_RECH = st.number_input("Frequence Rech (Number of Recharges)", min_value=0)
REVENUE = st.number_input("Revenue", min_value=0.0)
ARPU_SEGMENT = st.number_input("ARPU Segment", min_value=0.0)
FREQUENCE = st.number_input("Frequence", min_value=0)
DATA_VOLUME = st.number_input("Data Volume", min_value=0.0)
ON_NET = st.number_input("On Net", min_value=0.0)
ORANGE = st.number_input("Orange", min_value=0.0)
TIGO = st.number_input("Tigo", min_value=0.0)
ZONE1 = st.number_input("Zone 1", min_value=0.0)
ZONE2 = st.number_input("Zone 2", min_value=0.0)
MRG = st.number_input("MRG", min_value=0.0)
REGULARITY = st.number_input("Regularity", min_value=0.0)
TOP_PACK = st.text_input("Top Pack (e.g. YES / NO)")
FREQ_TOP_PACK = st.number_input("Freq Top Pack", min_value=0)

# When user clicks Predict
if st.button("🔍 Predict Churn"):
    try:
        # Prepare input as a DataFrame
        input_data = pd.DataFrame({
            'REGION': [REGION],
            'TENURE': [TENURE],
            'MONTANT': [MONTANT],
            'FREQUENCE_RECH': [FREQUENCE_RECH],
            'REVENUE': [REVENUE],
            'ARPU_SEGMENT': [ARPU_SEGMENT],
            'FREQUENCE': [FREQUENCE],
            'DATA_VOLUME': [DATA_VOLUME],
            'ON_NET': [ON_NET],
            'ORANGE': [ORANGE],
            'TIGO': [TIGO],
            'ZONE1': [ZONE1],
            'ZONE2': [ZONE2],
            'MRG': [MRG],
            'REGULARITY': [REGULARITY],
            'TOP_PACK': [TOP_PACK],
            'FREQ_TOP_PACK': [FREQ_TOP_PACK]
        })

        # Make prediction
        prediction = model.predict(input_data)[0]
        if prediction == 1:
            st.error("⚠ The customer is *likely to churn*.")
        else:
            st.success("✅ The customer is *not likely to churn*.")

    except Exception as e:
        st.error(f"An error occurred: {e}")