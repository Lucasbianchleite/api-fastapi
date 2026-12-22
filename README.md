# API FastAPI

API de exemplo para o fluxo [GitHub Actions → Docker Hub → Kubernetes](https://github.com/Lucasbianchleite/CI-CD-com-o-Github-Actions).

## Executar

```bash
python -m venv .venv
python -m pip install -r requirements.txt
uvicorn main:app --reload --port 8080
```

- `GET /`: mensagem de apresentação.
- `GET /health`: resposta de saúde para Kubernetes.
- `GET /docs`: documentação OpenAPI interativa.

## Validar

```bash
python -m pip install httpx pytest
python -m pytest -q
docker build -t hello-app:local .
```

O workflow valida testes e build em pull requests. Depois de um push em `main`, publica uma imagem com a SHA completa do commit e atualiza o repositório [k8s-deploy](https://github.com/Lucasbianchleite/k8s-deploy). Os segredos `DOCKER_USERNAME`, `DOCKER_PASSWORD` e `GH_PAT` são configurados no GitHub Actions; o token precisa poder escrever em `k8s-deploy`.
