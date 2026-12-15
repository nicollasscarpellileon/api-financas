from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

class Gasto(BaseModel):
    descricao: str
    valor: float = Field(gt=0)
    categoria: str

gastos = []
proximo_id = 1

@app.get("/")
def inicio():
    return {"mensagem": "Minha API de finanças está no ar!"}

@app.post("/gastos")
def criar_gasto(gasto: Gasto):
    global proximo_id
    novo = {"id": proximo_id, **gasto.model_dump()}
    gastos.append(novo)
    proximo_id += 1
    return {"mensagem": "Gasto registrado!", "gasto": novo}

@app.get("/gastos")
def listar_gastos():
    return gastos

@app.get("/gastos/{gasto_id}")
def buscar_gasto(gasto_id: int):
    for gasto in gastos:
        if gasto["id"] == gasto_id:
            return gasto
    raise HTTPException(status_code=404, detail="Gasto não encontrado")

@app.put("/gastos/{gasto_id}")
def editar_gasto(gasto_id: int, dados: Gasto):
    for gasto in gastos:
        if gasto["id"] == gasto_id:
            gasto.update(dados.model_dump())
            return {"mensagem": "Gasto atualizado!", "gasto": gasto}
    raise HTTPException(status_code=404, detail="Gasto não encontrado")

@app.delete("/gastos/{gasto_id}")
def apagar_gasto(gasto_id: int):
    for gasto in gastos:
        if gasto["id"] == gasto_id:
            gastos.remove(gasto)
            return {"mensagem": f"Gasto {gasto_id} apagado!"}
    raise HTTPException(status_code=404, detail="Gasto não encontrado")

