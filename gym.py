import streamlit as st
import pandas as pd
st.title('Gym')
st.header('Members')
members = pd.read_csv('members.csv')

st.dataframe(members)


    