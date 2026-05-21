from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from typing import Annotated

from models.models import Departamento
from database.connection import get_session
from schemas import schema_departamento as ds


sessionDep = Annotated[Session, Depends(get_session)]

router = APIRouter()


@router.post("/departamentos", response_model=ds.DepartamentoRead)
def create_departamento(session: sessionDep, departamento_data: ds.DepartamentoCreate):
    departamento_existente = session.exec(
        select(Departamento).where(Departamento.nombre == departamento_data.nombre)
    ).first()

    if departamento_existente:
        raise HTTPException(status_code=400, detail="Ya existe un departamento con este nombre")

    new_departamento = Departamento(
        nombre=departamento_data.nombre,
        descripcion=departamento_data.descripcion,
        ubicacion=departamento_data.ubicacion
    )

    session.add(new_departamento)
    session.commit()
    session.refresh(new_departamento)

    return new_departamento


@router.get("/departamentos", response_model=list[ds.DepartamentoRead])
def read_departamentos(session: sessionDep):
    departamentos = session.exec(
        select(Departamento).where(Departamento.estado == True)
    ).all()

    return departamentos


@router.get("/departamentos/{departamento_id}", response_model=ds.DepartamentoRead)
def read_departamento(session: sessionDep, departamento_id: int):
    departamento = session.get(Departamento, departamento_id)

    if not departamento or not departamento.estado:
        raise HTTPException(status_code=404, detail="Departamento no encontrado")

    return departamento


@router.patch("/departamentos/{departamento_id}", response_model=ds.DepartamentoRead)
def update_departamento(
    session: sessionDep,
    departamento_id: int,
    departamento_data: ds.DepartamentoUpdatePartial
):
    departamento = session.get(Departamento, departamento_id)

    if not departamento or not departamento.estado:
        raise HTTPException(status_code=404, detail="Departamento no encontrado")

    if departamento_data.nombre is not None:
        departamento_existente = session.exec(
            select(Departamento).where(
                Departamento.nombre == departamento_data.nombre,
                Departamento.id != departamento_id
            )
        ).first()

        if departamento_existente:
            raise HTTPException(status_code=400, detail="Ya existe otro departamento con este nombre")

    campos_editables = {
        "nombre": departamento_data.nombre,
        "descripcion": departamento_data.descripcion,
        "ubicacion": departamento_data.ubicacion,
        "estado": departamento_data.estado
    }

    for nombre_campo, valor in campos_editables.items():
        if valor is not None:
            setattr(departamento, nombre_campo, valor)

    session.add(departamento)
    session.commit()
    session.refresh(departamento)

    return departamento


@router.delete("/departamentos/{departamento_id}", response_model=ds.DepartamentoDelete)
def delete_departamento(session: sessionDep, departamento_id: int):
    departamento = session.get(Departamento, departamento_id)

    if not departamento or not departamento.estado:
        raise HTTPException(status_code=404, detail="Departamento no encontrado")

    departamento.estado = False

    session.add(departamento)
    session.commit()
    session.refresh(departamento)

    return {"is_active": False}