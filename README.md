# Desafio MBA Engenharia de Software com IA - Full Cycle

Descreva abaixo como executar a sua solução.

## Pré-requisitos

- Python 3.10+
- Docker
- Docker Compose

## Envs

Crie um arquivo .env na raiz do projeto com as seguintes variáveis:

```env
DATABASE_URL=postgresql+psycopg2://postgres:postgres@localhost:5432/postgres
PG_VECTOR_COLLECTION_NAME=documentos
PDF_PATH=data/documentos
OPENAI_API_KEY=sua_api_key
OPENAI_EMBEDDING_MODEL='text-embedding-3-small'
```

## Instalação

Suba o banco de dados:

```bash
docker compose up -d
```

Instale as dependências:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Ingestão de Documentos

Execute o script de ingestão:

```bash
python src/ingest.py
```

### Chat

Execute o chat:

```bash
python src/chat.py
```

Faça perguntas sobre os documentos e veja a resposta:

Exemplo:

```
Digite sua pergunta: Qual é o objetivo do projeto?

Resposta: O objetivo do projeto é criar um sistema de busca semântica que permita fazer perguntas sobre os documentos e obter respostas baseadas no conteúdo dos documentos.
```
