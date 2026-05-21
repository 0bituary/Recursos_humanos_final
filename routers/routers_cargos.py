from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from typing import Annotated

from models.models import Cargo
from database.connection import get_session
from schemas import schema_cargo as cs


sessionDep = Annotated[Session, Depends(get_session)]

router = APIRouter()


@router.post("/cargos", response_model=cs.CargoRead)
def create_cargo(session: sessionDep, cargo_data: cs.CargoCreate):
    cargo_existente = session.exec(
        select(Cargo).where(Cargo.nombre == cargo_data.nombre)
    ).first()

    if cargo_existente:
        raise HTTPException(status_code=400, detail="Ya existe un cargo con este nombre")

    new_cargo = Cargo(
        nombre=cargo_data.nombre,
        salario_base=cargo_data.salario_base,
        jerarquia=cargo_data.jerarquia,
        descripcion=cargo_data.descripcion
    )

    session.add(new_cargo)
    session.commit()
    session.refresh(new_cargo)

    return new_cargo


@router.get("/cargos", response_model=list[cs.CargoRead])
def read_cargos(session: sessionDep):
    cargos = session.exec(
        select(Cargo).where(Cargo.estado == True)
    ).all()

    return cargos


@router.get("/cargos/{cargo_id}", response_model=cs.CargoRead)
def read_cargo(session: sessionDep, cargo_id: int):
    cargo = session.get(Cargo, cargo_id)

    if not cargo or not cargo.estado:
        raise HTTPException(status_code=404, detail="Cargo no encontrado")

    return cargo


@router.patch("/cargos/{cargo_id}", response_model=cs.CargoRead)
def update_cargo(session: sessionDep, cargo_id: int, cargo_data: cs.CargoUpdatePartial):
    cargo = session.get(Cargo, cargo_id)

    if not cargo or not cargo.estado:
        raise HTTPException(status_code=404, detail="Cargo no encontrado")

    if cargo_data.nombre is not None:
        cargo_existente = session.exec(
            select(Cargo).where(
                Cargo.nombre == cargo_data.nombre,
                Cargo.id != cargo_id
            )
        ).first()

        if cargo_existente:
            raise HTTPException(status_code=400, detail="Ya existe otro cargo con este nombre")

    campos_editables = {
        "nombre": cargo_data.nombre,
        "salario_base": cargo_data.salario_base,
        "jerarquia": cargo_data.jerarquia,
        "descripcion": cargo_data.descripcion,
        "estado": cargo_data.estado
    }

    for nombre_campo, valor in campos_editables.items():
        if valor is not None:
            setattr(cargo, nombre_campo, valor)

    session.add(cargo)
    session.commit()
    session.refresh(cargo)

    return cargo


@router.delete("/cargos/{cargo_id}", response_model=cs.CargoDelete)
def delete_cargo(session: sessionDep, cargo_id: int):
    cargo = session.get(Cargo, cargo_id)

    if not cargo or not cargo.estado:
        raise HTTPException(status_code=404, detail="Cargo no encontrado")

    cargo.estado = False

    session.add(cargo)
    session.commit()
    session.refresh(cargo)

    return {"is_active": False}