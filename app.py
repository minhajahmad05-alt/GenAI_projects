
import base64
import streamlit as st

from services.llm import chat
from services.image import generate_image

st.title("Minhaj App")

mode = st.sidebar.selectbox(
    "Choose",
    [
        "Text",
        "Image"
    ]
)

prompt = st.text_area("How may I help?")

if st.button("Generate"):

    if mode == "Text":

        output = chat(prompt)

        st.write(output)

    else:

        image = generate_image(prompt)

        st.image(base64.b64decode(image))