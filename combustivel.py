import streamlit as st
st.title('calculadora de combustivel')
st.subheader('Gasolina x Etanol')
gasolina = st.number_input('digite o valor da gasolina',min_value=0.0)
etanol = st.number_input('digite o valor do etanol',min_value=0.0)
if gasolina >0:
    resultado= etanol/gasolina 
    if resultado <0.70:
        msg= ('coloque etanol')
    msg= ('coloque gasolina')
else:
    st.warning('digite um valor acima de 0') 

if st.button('calcular'):
    st.info(msg)