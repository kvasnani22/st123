import streamlit as st
import pandas as pd
st.title('Retail store')
st.write('Browse products')
products= pd.read_csv('products.csv')
st.subheader('Details of stock')
st.dataframe(products)







