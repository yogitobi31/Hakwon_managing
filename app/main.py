from fastapi import Depends, FastAPI, HTTPException, Query
from sqlalchemy.orm import Session

from .database import Base, engine, get_db
from . import schemas, services

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Hakwon Managing API", version="0.1.0")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/api/students", response_model=schemas.StudentOut)
def create_student(payload: schemas.StudentCreate, db: Session = Depends(get_db)):
    return services.create_student(db, payload)


@app.get("/api/students", response_model=list[schemas.StudentOut])
def list_students(keyword: str | None = Query(default=None), db: Session = Depends(get_db)):
    return services.list_students(db, keyword)


@app.put("/api/students/{student_id}", response_model=schemas.StudentOut)
def update_student(student_id: int, payload: schemas.StudentUpdate, db: Session = Depends(get_db)):
    try:
        student = services.update_student(db, student_id, payload)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    if not student:
        raise HTTPException(status_code=404, detail="student not found")
    return student


@app.delete("/api/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    if not services.delete_student(db, student_id):
        raise HTTPException(status_code=404, detail="student not found")
    return {"deleted": True}


@app.post("/api/attendance", response_model=schemas.AttendanceOut)
def create_attendance(payload: schemas.AttendanceCreate, db: Session = Depends(get_db)):
    return services.create_attendance(db, payload)


@app.get("/api/students/{student_id}/attendance", response_model=list[schemas.AttendanceOut])
def list_attendance(student_id: int, db: Session = Depends(get_db)):
    return services.list_attendance_by_student(db, student_id)


@app.post("/api/payments", response_model=schemas.PaymentOut)
def create_payment(payload: schemas.PaymentCreate, db: Session = Depends(get_db)):
    created = services.create_payment(db, payload)
    return services.payment_to_out(created)


@app.get("/api/reports/unpaid", response_model=list[schemas.PaymentOut])
def list_unpaid(billing_month: str = Query(...), db: Session = Depends(get_db)):
    return [services.payment_to_out(p) for p in services.list_unpaid(db, billing_month)]


@app.post("/api/counseling", response_model=schemas.CounselingOut)
def create_counseling(payload: schemas.CounselingCreate, db: Session = Depends(get_db)):
    return services.create_counseling(db, payload)


@app.get("/api/students/{student_id}/counseling", response_model=list[schemas.CounselingOut])
def list_counseling(student_id: int, db: Session = Depends(get_db)):
    return services.list_counseling_by_student(db, student_id)
