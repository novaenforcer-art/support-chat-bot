import streamlit as st
from utils import *

import utils.transport
import utils.session
if 'Huggingface_API_Key' not in st.session_state:
    st.session_state['Huggingface_API_Key'] = ''

if 'Pinecone_API_Key' not in st.session_state:
    st.session_state['Pinecone_API_Key'] = ''

st.title("AI Assistant for website")

st.sidebar.title("Keys:")
st.session_state['Huggingface_API_Key']=st.sidebar.text_input("Enter your HuggingFace API key:", type="password")
st.session_state['Pinecone_API_Key']=st.sidebar.text_input("Enter your Pinecone API key:", type="password")

load_button = st.sidebar.button("Load data to Pinecone", key="load_button")

if load_button:
    if st.session_state['Huggingface_API_Key'] !="" and st.session_state['Pinecone_API_Key'] != "":

        site_data = get_website_data("https://jobs.excelcult.com/wp-sitemap-posts-post-1.xml")
        st.write("Data pull done")
        st.write(site_data)

        # chunks_data = split_data(site_data)
        # st.write(len(chunks_data))

        # embeddings = create_embeddings()
        # st.write("Embeddings isntance cration done")

        # push_to_pinecone(st.session_state['Pinecone_API_Key'], "chatbot", embeddings, chunks_data)
        # st.write("Pusihing data to Pinecone done")

        st.sidebar.success("Data pushed to pinecone successfully!")

    else:
        st.sidebar.error("API key not provided!")  