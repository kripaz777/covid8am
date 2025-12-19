import streamlit as st
import pandas as pd
import pickle
st.title("Covid Classification!")

#loading model
dbfile = open('Covid_Classification.pickle', 'rb')
model = pickle.load(dbfile)

#'Cough_symptoms', 'Fever', 'Sore_throat', 'Shortness_of_breath','Headache', 'Age_60_above', 'Sex', 'Known_contact'
Cough_symptoms = st.radio("Cough symptoms = ",[True,False])
Fever = st.radio("Fever = ",[True,False])
Sore_throat = st.radio("Sore throat = ",[True,False])
Shortness_of_breath = st.radio("Shortness of breath = ",[True,False])
Headache =  st.radio("Headache = ",[True,False])
Known_contact = st.radio("Known Contact = ",["Abroad","Contact with Confirm","Other"])
m = {"Abroad":0,"Contact with Confirm":1,"Other":2}
kc = m[Known_contact]
if st.button("Submit"):
    
    df = pd.DataFrame(
        {
            'Cough_symptoms' : [Cough_symptoms],
            'Fever': [Fever],
            'Sore_throat':[Sore_throat],
            'Shortness_of_breath':[Shortness_of_breath],
            'Headache':[Headache],
            'Known_contact':[kc]
        }
    )
    st.dataframe(df)
    result = model.predict(df)
    st.write(result)

