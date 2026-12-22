"""API de exemplo usada no pipeline GitOps."""
from fastapi import FastAPI

app = FastAPI(title="Hello App", version="1.0.0")


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "Olá! A API está funcionando."}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
