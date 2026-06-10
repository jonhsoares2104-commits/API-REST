from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="API de Tarefas",
    description="API REST simples feita com FastAPI",
    version="1.0.0"
)

tarefas = []

class Tarefa(BaseModel):
    titulo: str
    concluida: bool = False

# GET
@app.get("/")
def home():
    return {"mensagem": "API funcionando!"}

# GET ALL
@app.get("/tarefas")
def listar_tarefas():
    return tarefas

# GET BY ID
@app.get("/tarefas/{id}")
def buscar_tarefa(id: int):
    if id >= len(tarefas):
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")

    return tarefas[id]

# POST
@app.post("/tarefas")
def criar_tarefa(tarefa: Tarefa):
    tarefas.append(tarefa.dict())
    return {
        "mensagem": "Tarefa criada com sucesso",
        "tarefa": tarefa
    }

# PUT
@app.put("/tarefas/{id}")
def atualizar_tarefa(id: int, tarefa: Tarefa):
    if id >= len(tarefas):
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")

    tarefas[id] = tarefa.dict()

    return {
        "mensagem": "Tarefa atualizada",
        "tarefa": tarefa
    }

# DELETE
@app.delete("/tarefas/{id}")
def deletar_tarefa(id: int):
    if id >= len(tarefas):
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")

    tarefa = tarefas.pop(id)

    return {
        "mensagem": "Tarefa removida",
        "tarefa": tarefa
    }