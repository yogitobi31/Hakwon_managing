from datetime import datetime
from sqlalchemy.orm import Session

from . import models, schemas


def create_student(db: Session, payload: schemas.StudentCreate) -> models.Student:
    student = models.Student(**payload.model_dump())
    db.add(student)
    db.commit()
    db.refresh(student)
    return student


def list_students(db: Session, keyword: str | None = None):
    query = db.query(models.Student)
    if keyword:
        query = query.filter(models.Student.name.contains(keyword))
    return query.order_by(models.Student.id.desc()).all()


def update_student(db: Session, student_id: int, payload: schemas.StudentUpdate):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if not student:
        return None

    updates = payload.model_dump(exclude_unset=True)
    if updates.get("name") is None and "name" in updates:
        raise ValueError("name cannot be null")

    for key, value in updates.items():
        setattr(student, key, value)
    db.commit()
    db.refresh(student)
    return student


def delete_student(db: Session, student_id: int) -> bool:
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if not student:
        return False
    db.delete(student)
    db.commit()
    return True


def create_attendance(db: Session, payload: schemas.AttendanceCreate):
    rec = models.Attendance(**payload.model_dump())
    db.add(rec)
    db.commit()
    db.refresh(rec)
    return rec


def list_attendance_by_student(db: Session, student_id: int):
    return (
        db.query(models.Attendance)
        .filter(models.Attendance.student_id == student_id)
        .order_by(models.Attendance.attendance_date.desc())
        .all()
    )


def _payment_status(due: float, paid: float) -> str:
    if paid <= 0:
        return "UNPAID"
    if paid < due:
        return "PARTIAL"
    return "PAID"


def create_payment(db: Session, payload: schemas.PaymentCreate):
    payment = models.Payment(**payload.model_dump())
    if payment.amount_paid >= payment.amount_due:
        payment.is_closed = True
        payment.paid_at = datetime.utcnow()
    db.add(payment)
    db.commit()
    db.refresh(payment)
    return payment


def list_unpaid(db: Session, billing_month: str):
    rows = db.query(models.Payment).filter(models.Payment.billing_month == billing_month).all()
    return [r for r in rows if _payment_status(r.amount_due, r.amount_paid) != "PAID"]


def payment_to_out(payment: models.Payment) -> dict:
    raw = {
        "id": payment.id,
        "student_id": payment.student_id,
        "billing_month": payment.billing_month,
        "amount_due": payment.amount_due,
        "amount_paid": payment.amount_paid,
        "is_closed": payment.is_closed,
        "status": _payment_status(payment.amount_due, payment.amount_paid),
    }
    return raw


def create_counseling(db: Session, payload: schemas.CounselingCreate):
    rec = models.CounselingSession(**payload.model_dump())
    db.add(rec)
    db.commit()
    db.refresh(rec)
    return rec


def list_counseling_by_student(db: Session, student_id: int):
    return (
        db.query(models.CounselingSession)
        .filter(models.CounselingSession.student_id == student_id)
        .order_by(models.CounselingSession.session_date.desc())
        .all()
    )
