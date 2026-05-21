from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from typing import Annotated

from models.models import Nomina, Empleado
from database.connection import get_session
from schemas import schema_nomina as ns


sessionDep = Annotated[Session, Depends(get_session)]

router = APIRouter()


@router.post("/nominas", response_model=ns.NominaRead)
def create_nomina(session: sessionDep, nomina_data: ns.NominaCreate):
    empleado = session.get(Empleado, nomina_data.empleado_id)

    if not empleado or empleado.estado != "Activo":
        raise HTTPException(status_code=404, detail="Empleado no encontrado")

    new_nomina = Nomina(
        empleado_id=nomina_data.empleado_id,
        periodo_pago=nomina_data.periodo_pago,
        salario_base=nomina_data.salario_base,
        deducciones=nomina_data.deducciones,
        bonificaciones=nomina_data.bonificaciones,
        neto_pagar=nomina_data.neto_pagar
    )

    session.add(new_nomina)
    session.commit()
    session.refresh(new_nomina)

    return new_nomina


@router.get("/nominas", response_model=list[ns.NominaRead])
def read_nominas(session: sessionDep):
    nominas = session.exec(select(Nomina)).all()
    return nominas


@router.get("/nominas/{nomina_id}", response_model=ns.NominaRead)
def read_nomina(session: sessionDep, nomina_id: int):
    nomina = session.get(Nomina, nomina_id)

    if not nomina:
        raise HTTPException(status_code=404, detail="Nómina no encontrada")

    return nomina


@router.patch("/nominas/{nomina_id}", response_model=ns.NominaRead)
def update_nomina(session: sessionDep, nomina_id: int, nomina_data: ns.NominaUpdatePartial):
    nomina = session.get(Nomina, nomina_id)

    if not nomina:
        raise HTTPException(status_code=404, detail="Nómina no encontrada")

    campos_editables = {
        "periodo_pago": nomina_data.periodo_pago,
        "salario_base": nomina_data.salario_base,
        "deducciones": nomina_data.deducciones,
        "bonificaciones": nomina_data.bonificaciones,
        "neto_pagar": nomina_data.neto_pagar
    }

    for nombre_campo, valor in campos_editables.items():
        if valor is not None:
            setattr(nomina, nombre_campo, valor)

    session.add(nomina)
    session.commit()
    session.refresh(nomina)

    return nomina


@router.delete("/nominas/{nomina_id}", response_model=ns.NominaDelete)
def delete_nomina(session: sessionDep, nomina_id: int):
    nomina = session.get(Nomina, nomina_id)

    if not nomina:
        raise HTTPException(status_code=404, detail="Nómina no encontrada")

    session.delete(nomina)
    session.commit()

    return {"is_active": False}