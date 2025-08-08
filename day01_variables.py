# ==============================
# Day 1 – Variables & Data Types
# ==============================

# Strings
project_name = "GenAI RAG"

# Numbers
num_docs = 5
accuracy = 98.5

# Boolean
is_ready = True

# List
doc_list = ["doc1.pdf", "doc2.pdf", "doc3.pdf"]

# Dictionary
meta_info = {
    "author": "Aryan",
    "project": "RAG Demo",
    "version": 1.0
}

# Checking types
print(type(project_name))  # <class 'str'>
print(type(num_docs))      # <class 'int'>
print(type(doc_list))      # <class 'list'>

# Mini RAG simulation
doc_text = "Artificial Intelligence helps computers think."
doc_embedding = [0.12, 0.98, 0.45, 0.67]  # Pretend vector
doc_meta = {
    "title": "Intro to AI",
    "author": "Aryan",
    "chunk_count": 1
}

print("Text:", doc_text)
print("Embedding:", doc_embedding)
print("Metadata:", doc_meta)

# ===== EXERCISE =====
# 1. Create variables for your name, age, whether you like AI,
#    a list of 3 favorite AI tools,
#    and a dictionary with your city, country, and favorite programming language.

name = "Your Name"
age = 25
likes_ai = True
fav_ai_tools = ["LangChain", "OpenAI", "FAISS"]
personal_info = {
    "city": "Delhi",
    "country": "India",
    "fav_lang": "Python"
}

print(name, age, likes_ai)
print(fav_ai_tools)
print(personal_info)
