from datetime import date, datetime
from pydantic import BaseModel, Field


class StudentBase(BaseModel):
    name: str = Field(min_length=1, max_length=50)
    birth_date: date | None = None
    school_name: str | None = None
    grade: str | None = None
    phone: str | None = None
    status: str = "ACTIVE"
    memo: str | None = None


class StudentCreate(StudentBase):
    pass


class StudentUpdate(BaseModel):
    name: str | None = None
    birth_date: date | None = None
    school_name: str | None = None
    grade: str | None = None
    phone: str | None = None
    status: str | None = None
    memo: str | None = None


class StudentOut(StudentBase):
    id: int

    class Config:
        from_attributes = True


class AttendanceCreate(BaseModel):
    student_id: int
    attendance_date: date
    status: str
    note: str | None = None


class AttendanceOut(AttendanceCreate):
    id: int

    class Config:
        from_attributes = True


class PaymentCreate(BaseModel):
    student_id: int
    billing_month: str = Field(pattern=r"^\d{4}-\d{2}$")
    amount_due: float
    amount_paid: float = 0


class PaymentOut(PaymentCreate):
    id: int
    is_closed: bool
    status: str

    class Config:
        from_attributes = True


class CounselingCreate(BaseModel):
    student_id: int
    counseling_type: str
    session_date: datetime
    summary: str
    action_plan: str | None = None
    next_session_date: datetime | None = None


class CounselingOut(CounselingCreate):
    id: int

    class Config:
        from_attributes = True
