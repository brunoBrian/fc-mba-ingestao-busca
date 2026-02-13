import os
from search import search_prompt, perform_search

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_postgres import PGVector

load_dotenv()
for k in ("DATABASE_URL", "PG_VECTOR_COLLECTION_NAME", "PDF_PATH", "OPENAI_API_KEY"):
    if not os.getenv(k):
        raise RuntimeError(f"Environment variable {k} is not set")


def main():
    chain = search_prompt()

    if not chain:
        print("Não foi possível iniciar o chat. Verifique os erros de inicialização.")
        return

    embeddings = OpenAIEmbeddings(model=os.getenv("OPENAI_MODEL", "text-embedding-3-small"))

    store = PGVector(
        embeddings=embeddings,
        collection_name=os.getenv("PG_VECTOR_COLLECTION_NAME"),
        connection=os.getenv("DATABASE_URL"),
        use_jsonb=True,
    )
    
    while True:
        question = input("\nDigite sua pergunta: ")
        if question.lower() == "sair":
            break
        
        metadata_filter = None 
        
        # Busca o contexto filtrado no banco vetorial
        contexto_recuperado = perform_search(store, question, filter=metadata_filter)

        # Invoca a chain passando a pergunta e o contexto recuperado
        response = chain.invoke({
            "question": question, 
            "contexto": contexto_recuperado
        })
        
        print(f"\nResposta: {response}")



if __name__ == "__main__":
    main()