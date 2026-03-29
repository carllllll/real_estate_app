import streamlit as st

#UI Elements created with python functions
st.title("My web app")
st.header("This is a header")
st.subheader("This is a sub header")
st.text("This is a text")
st.markdown("This is a markdown")
#st.write is a very powerful function that can be used to write anything to the app
st.write("This is a write")
st.write("You can write anything to the app, including variables and dataframes")
if st.button("Greet"):
    st.write("Hello, welcome to my web app!")
