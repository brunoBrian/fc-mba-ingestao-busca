# Desafio MBA Engenharia de Software com IA - Full Cycle

Descreva abaixo como executar a sua solução.

## Pré-requisitos

- Python 3.10+
- Docker
- Docker Compose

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
