import streamlit as st
import pandas as pd

def user_input():
    Temperature                  =st.sidebar.slider('Température (°C)',       -20.0, 70.0,  25.0)
    Humidity                     =st.sidebar.slider('Humidité (%)',             36.0,130.0,  70.0)
    PM25                         =st.sidebar.slider('PM2.5 (µg/m³)',             0.0,300.0,  50.0)
    PM10                         =st.sidebar.slider('PM10 (µg/m³)',              0.0,400.0,  80.0)
    NO2                          =st.sidebar.slider('NO₂ (µg/m³)',               0.0,200.0,  40.0)
    SO2                          =st.sidebar.slider('SO₂ (µg/m³)',               0.0,200.0,  20.0)
    CO                           =st.sidebar.slider('CO (mg/m³)',                0.0, 50.0,   5.0)
    Proximite_zones_industrielles=st.sidebar.slider('Prox. zones ind. (km)',     0.0, 50.0,  10.0)
    Densite_population           =st.sidebar.slider('Densité population',      188.0,5000.0,500.0)

    data={
        'Temperature'                  :Temperature,
        'Humidity'                     :Humidity,
        'PM2.5'                        :PM25,
        'PM10'                         :PM10,
        'NO2'                          :NO2,
        'SO2'                          :SO2,
        'CO'                           :CO,
        'Proximite_zones_industrielles':Proximite_zones_industrielles,
        'Densite_population'           :Densite_population
    }
    return data