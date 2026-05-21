from fastapi import FastAPI, APIRouter
from sqlmodel import SQLModel
from database.connection import engine

from models.models import (
    Departamento,
    Cargo,
    Empleado,
    Nomina,
    Contrato,
    Permiso,
    EvaluacionDesempeno
)

from routers.routers_cargos import router as rca
from routers.routers_contratos import router as rco
from routers.routers_departamentos import router as rdp
from routers.routers_empleados import router as rem
from routers.routers_evaluacion_desempeno import router as red
from routers.routers_nominas import router as rn
from routers.routers_permisos import router as rp

app = FastAPI(title="Recursos_humanos")

@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)

routers: dict[str, APIRouter] = {
    "Cargo": rca,
    "Contrato": rco,
    "Departamento": rdp,
    "Empleado": rem,
    "Evaluacion Desempeño": red,
    "Nomina": rn,
    "Permiso": rp
}

for etiqueta, router in routers.items():
    app.include_router(router, tags=[etiqueta])