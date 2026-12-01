from dotenv import load_dotenv #importa variables de entorno
##Divide el corpus en fragmentos o chunks ajustados a un tamaño (chunk_size) y solapamiento (chunk_overlap), heredando y propagando automáticamente los metadatos del documento original a cada chunk
from langchain_text_splitters import RecursiveCharacterTextSplitter #función para dividir (chunking)
from langchain_google_genai import GoogleGenerativeAIEmbeddings #embedding de Gemini
from langchain_chroma import Chroma #Chroma = vector store
##DeterministicFakeEmbedding / Document): DeterministicFakeEmbedding genera vectores sintéticos deterministas basados en hash para validar la estructura del código sin consumir cuota de API
##; Document es la clase que encapsula el texto (page_content) y la fuente (metadata) de cada fragmento


from langchain_core.documents import Document

load_dotenv()
def cargar_vectorstore(persist_directory):
    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
    return Chroma(persist_directory=persist_directory, embedding_function=embeddings)


if __name__ == "__main__":
    #Constante
    CARPETA_DB = "vectorstore_huerto"
    vs = cargar_vectorstore(CARPETA_DB)
    datos = vs.get()
    #dict_keys(['ids', 'embeddings', 'documents', 'uris', 'included', 'data', 'metadatas'])
    print(datos.keys())
    print("PARTE 111111111111111")
    print(datos["documents"][0])
    print("PARTE 222222222222222")
    print(datos["documents"][1])
    print(datos["metadatas"][1])