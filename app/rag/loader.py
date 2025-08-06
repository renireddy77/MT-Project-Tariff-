from langchain.text_splitter import RecursiveCharacterTextSplitter

def load_and_chunk_text(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        data = f.read()
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
    return splitter.create_documents([data])