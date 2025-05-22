from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import Pinecone
from langchain.embeddings.sentence_transformer import SentenceTransformerEmbeddings
import asyncio
from pinecone import Pinecone
from langchain.document_loaders.sitemap import SitemapLoader
from uuid import uuid4

def get_website_data(sitemap_url):

    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loader = SitemapLoader(sitemap_url)

    docs = loader.load()
    return docs

def split_data(docs):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size = 1000,
        chunk_overlap = 200,
        length_function = len
    )

    docs_chunks = text_splitter.split_documents(docs)
    return docs_chunks

def create_embeddings():
    embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
    return embeddings

def push_to_pinecone(pinecone_api_key, pinecone_index_name, embeddings, docs_chunks):
    pc = Pinecone(api_key = pinecone_api_key)

    index = pc.Index(pinecone_index_name)
    texts = [doc.page_content for doc in docs_chunks]
    embedded_vectors = embeddings.embed_documents(texts)

    vectors = []
    for text, emb in zip(texts, embedded_vectors):
        if len(emb) != 384:  # Ensure embedding dimension matches the index's dimension
            raise ValueError(f"Embedding dimension mismatch. Expected 384, got {len(emb)}")
        
        vectors.append({
            "id": str(uuid4()),  # generate a unique ID
            "values": emb.tolist(),
            "metadata": {"text": text}
        })

    index.upsert(vectors=vectors)
    return index