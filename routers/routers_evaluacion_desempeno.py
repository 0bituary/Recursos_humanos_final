from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from typing import Annotated

from models.models import EvaluacionDesempeno, Empleado
from database.connection import get_session
from schemas import schema_evaluacion_desempeno as es


sessionDep = Annotated[Session, Depends(get_session)]

router = APIRouter()


def evaluacion_response(evaluacion: EvaluacionDesempeno):
    return {
        "empleado_id": evaluacion.empleado_id,
        "fecha_evaluacion": evaluacion.fecha_evaluacion,
        "periodo_evaluado": evaluacion.periodo_evaluado,
        "observaciones": evaluacion.observaciones,
        "calificacion_general": evaluacion.calificacion_general
    }


@router.post("/evaluaciones_desempeno", response_model=es.EvaluacionRead)
def create_evaluacion(session: sessionDep, evaluacion_data: es.EvaluacionCreate):
    empleado = session.get(Empleado, evaluacion_data.empleado_id)

    if not empleado or empleado.estado != "Activo":
        raise HTTPException(status_code=404, detail="Empleado no encontrado")
    

    new_evaluacion = EvaluacionDesempeno(
        empleado_id=evaluacion_data.empleado_id,
        fecha_evaluacion=evaluacion_data.fecha_evaluacion,
        periodo_evaluado=evaluacion_data.periodo_evaluado,
        observaciones=evaluacion_data.observaciones,
        calificacion_general=evaluacion_data.calificacion_general
    )

    session.add(new_evaluacion)
    session.commit()
    session.refresh(new_evaluacion)

    return evaluacion_response(new_evaluacion)


@router.get("/evaluaciones_desempeno", response_model=list[es.EvaluacionRead])
def read_evaluaciones(session: sessionDep):
    evaluaciones = session.exec(select(EvaluacionDesempeno)).all()

    return [evaluacion_response(evaluacion) for evaluacion in evaluaciones]


@router.get("/evaluaciones_desempeno/{evaluacion_id}", response_model=es.EvaluacionRead)
def read_evaluacion(session: sessionDep, evaluacion_id: int):
    evaluacion = session.get(EvaluacionDesempeno, evaluacion_id)

    if not evaluacion:
        raise HTTPException(status_code=404, detail="Evaluación no encontrada")

    return evaluacion_response(evaluacion)


@router.patch("/evaluaciones_desempeno/{evaluacion_id}", response_model=es.EvaluacionRead)
def update_evaluacion(
    session: sessionDep,
    evaluacion_id: int,
    evaluacion_data: es.EvaluacionUpdatePartial
):
    evaluacion = session.get(EvaluacionDesempeno, evaluacion_id)

    if not evaluacion:
        raise HTTPException(status_code=404, detail="Evaluación no encontrada")

    campos_editables = {
        "fecha_evaluacion": evaluacion_data.fecha_evaluacion,
        "periodo_evaluado": evaluacion_data.periodo_evaluado,
        "observaciones": evaluacion_data.observaciones,
        "calificacion_general": evaluacion_data.calificacion_general
    }

    for nombre_campo, valor in campos_editables.items():
        if valor is not None:
            setattr(evaluacion, nombre_campo, valor)

    session.add(evaluacion)
    session.commit()
    session.refresh(evaluacion)

    return evaluacion_response(evaluacion)


@router.delete("/evaluaciones_desempeno/{evaluacion_id}", response_model=es.EvaluacionDelete)
def delete_evaluacion(session: sessionDep, evaluacion_id: int):
    evaluacion = session.get(EvaluacionDesempeno, evaluacion_id)

    if not evaluacion:
        raise HTTPException(status_code=404, detail="Evaluación no encontrada")

    session.delete(evaluacion)
    session.commit()

    return {"is_active": False}