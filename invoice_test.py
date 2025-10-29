#from langchain.llms import OpenAI

from dotenv import load_dotenv

load_dotenv()  # take environment variables from .env.

import streamlit as st
import os
import pathlib
import textwrap
from PIL import Image

import google.generativeai as genai
import pytesseract

os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

## Function to get response from Gemini (text-only now)

def get_gemini_response(full_prompt):
    model = genai.GenerativeModel('gemini-2.5-pro')
    response = model.generate_content(full_prompt)
    return response.text

## Initialize our streamlit app

st.set_page_config(page_title="Gemini Invoice OCR Demo")

st.header("Gemini Invoice Analyzer")
question = st.text_input("Question about the invoice: ", key="question")

uploaded_file = st.file_uploader("Choose an invoice image...", type=["jpg", "jpeg", "png"])

image = None
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image.", use_column_width=True)

submit = st.button("Analyze Invoice")

input_prompt = """
You are an expert in understanding invoices.
You will receive extracted text from an invoice image and a user question.
Answer the question based on the provided invoice text.
"""

## If submit button is clicked

if submit:
    if uploaded_file is None:
        st.warning("Please upload an image first.")
    else:
        # Extract text from the image using OCR
        extracted_text = pytesseract.image_to_string(image)
        
        # Display extracted text in an expander for reference
        with st.expander("Extracted Text from Invoice", expanded=False):
            st.text_area("Raw OCR Output:", extracted_text, height=200)
        
        # Construct full prompt
        full_prompt = input_prompt + f"\n\nInvoice Text:\n{extracted_text}\n\nUser Question: {question}"
        
        # Get response from Gemini
        response = get_gemini_response(full_prompt)
        
        st.subheader("The Response is:")
        st.write(response)