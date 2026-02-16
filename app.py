import streamlit as st
import pandas as pd
import numpy as np

st.title("My First Streamlit App")
# st.write(":streamlit: Hello ONKAR HOLKAR")
# st.write(":100: Hello ONKAR HOLKAR")
st.write("Hello ONKAR HOLKAR")
st.text("Lets start")

# conditional logic
name = st.text_input("Enter name : ")
if st.button("Greet"):
    st.success(f"Hello, {name}!")

# Pandas & Numpy
df = pd.DataFrame(np.random.randn(10, 2), columns=['A', 'B'])
st.line_chart(df)
st.bar_chart(df)

# Media layout & advance widget
st.sidebar.title("Navigation")
#st.image("https://via.placeholder.com/300", caption="Sample Image")
st.image("https://tse2.mm.bing.net/th/id/OIP.xA_feFf6loH3MlsXrblEYQHaEo?pid=Api&P=0&h=220", caption="Aircraft Carrier")
st.video("https://www.youtube.com/watch?v=H-JTC5P6RKU")

# file uploading & caching topics
upload_file = st.file_uploader("Upload a CSV", type='csv')
if upload_file:
    df = pd.read_csv(upload_file)
    st.dataframe(df)

# Text and Markdown demo
st.header("This is a header")
st.subheader("This is a subheader")
st.markdown("**Bold**, *Italic*, `Code`, [Link](https://streamlit.io)")
st.code("for i in range(5): print(i)", language="python")


# Input Widgets in Streamlit
st.text_input("What's your name?")
st.text_area("Write something...")
st.number_input("Pick a number", min_value=0, max_value=100)
st.slider("Choose a range", 0, 100)
st.selectbox("Select a fruit", ["Apple", "Banana", "Mango"])
st.multiselect("Choose toppings", ["Cheese", "Tomato", "Olives"])
st.radio("Pick one", ["Option A", "Option B"])
st.checkbox("I agree to the terms")


