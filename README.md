# Hakwon Managing MVP API

학원 원생 관리를 위한 FastAPI 기반 MVP 백엔드입니다.

## 기능
- 학생 등록/조회/수정/삭제
- 출결 등록 및 학생별 조회
- 수납 등록 및 월별 미납 조회
- 진로/진학 상담 등록 및 학생별 조회

## 실행
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## 주요 엔드포인트
- `POST /api/students`
- `GET /api/students`
- `POST /api/attendance`
- `POST /api/payments`
- `GET /api/reports/unpaid?billing_month=YYYY-MM`
- `POST /api/counseling`
