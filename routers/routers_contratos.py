from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from typing import Annotated

from models.models import Contrato, Empleado
from database.connection import get_session
from schemas import schema_contrato as cs


sessionDep = Annotated[Session, Depends(get_session)]

router = APIRouter()


@router.post("/contratos", response_model=cs.ContratoEmpleadoRead)
def create_contrato(session: sessionDep, contrato_data: cs.ContratoCreate):
    empleado = session.get(Empleado, contrato_data.empleado_id)

    if not empleado or empleado.estado != "Activo":
        raise HTTPException(status_code=404, detail="Empleado no encontrado")

    new_contrato = Contrato(
        empleado_id=contrato_data.empleado_id,
        tipo_contrato=contrato_data.tipo_contrato,
        fecha_inicio=contrato_data.fecha_inicio,
        fecha_fin=contrato_data.fecha_fin,
        salario=contrato_data.salario,
        condiciones_generales=contrato_data.condiciones_generales
    )

    session.add(new_contrato)
    session.commit()
    session.refresh(new_contrato)

    return new_contrato


@router.get("/contratos", response_model=list[cs.ContratoEmpleadoRead])
def read_contratos(session: sessionDep):
    contratos = session.exec(
        select(Contrato).where(Contrato.estado == "Activo")
    ).all()

    return contratos


@router.get("/contratos/{contrato_id}", response_model=cs.ContratoEmpleadoRead)
def read_contrato(session: sessionDep, contrato_id: int):
    contrato = session.get(Contrato, contrato_id)

    if not contrato or contrato.estado != "Activo":
        raise HTTPException(status_code=404, detail="Contrato no encontrado")

    return contrato


@router.patch("/contratos/{contrato_id}", response_model=cs.ContratoEmpleadoRead)
def update_contrato(session: sessionDep, contrato_id: int, contrato_data: cs.ContratoUpdatePartial):
    contrato = session.get(Contrato, contrato_id)

    if not contrato or contrato.estado != "Activo":
        raise HTTPException(status_code=404, detail="Contrato no encontrado")

    if contrato_data.empleado_id is not None:
        empleado = session.get(Empleado, contrato_data.empleado_id)

        if not empleado or empleado.estado != "Activo":
            raise HTTPException(status_code=404, detail="Empleado no encontrado")

    campos_editables = {
        "empleado_id": contrato_data.empleado_id,
        "tipo_contrato": contrato_data.tipo_contrato,
        "fecha_inicio": contrato_data.fecha_inicio,
        "fecha_fin": contrato_data.fecha_fin,
        "salario": contrato_data.salario,
        "condiciones_generales": contrato_data.condiciones_generales,
        "estado": contrato_data.estado
    }

    for nombre_campo, valor in campos_editables.items():
        if valor is not None:
            setattr(contrato, nombre_campo, valor)

    session.add(contrato)
    session.commit()
    session.refresh(contrato)
    return contrato


@router.delete("/contratos/{contrato_id}", response_model=cs.ContratoDelete)
def delete_contrato(session: sessionDep, contrato_id: int):
    contrato = session.get(Contrato, contrato_id)

    if not contrato or contrato.estado != "Activo":
        raise HTTPException(status_code=404, detail="Contrato no encontrado")

    contrato.estado = "Inactivo"

    session.add(contrato)
    session.commit()
    session.refresh(contrato)

    return {"is_active": False}