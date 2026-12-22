# Lista de llamadas: mismas citas + mismo modelo + mismo umbral = misma lista
import joblib
import pandas as pd
import streamlit as st

UMBRAL = 0.20  # coste de la llamada / (eficacia x valor del hueco) = 3 / (0,30 x 50)

st.title('Lista de llamadas')
fichero = st.file_uploader('Citas de hoy (CSV)', type='csv')

if fichero:
    citas = pd.read_csv(fichero)
    modelo = joblib.load('modelo.joblib')

    X = citas[['Age', 'age_missing', 'SMS_received', 'waiting_days', 'female']]
    citas['prob'] = modelo.predict_proba(X)[:, 1].round(4)

    lista = citas[citas['prob'] >= UMBRAL]
    lista = lista.sort_values(['prob', 'AppointmentID'], ascending=False)

    st.write('Citas leídas:', len(citas), '· Umbral:', UMBRAL)
    st.metric('Llamadas', len(lista))
    st.dataframe(lista[['AppointmentID', 'waiting_days', 'prob']], hide_index=True)
    st.download_button('Descargar la lista', lista.to_csv(index=False), 'lista.csv')
