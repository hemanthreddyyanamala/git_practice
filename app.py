import streamlit as st
st.title("Hello, Streamlit!")
st.write("Welcome to your first Streamlit app.")
st.button("Click me!")
st.checkbox("Check me out!")
name=st.text_input("Enter some text:")
st.write(name)
num1=st.number_input("Enter a number:")
num2=st.number_input('Enter the second number:')
if st.button('Add'):
    add=num1+num2
    st.write(add)
