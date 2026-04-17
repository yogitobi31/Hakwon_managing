from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_student_and_unpaid_flow():
    created = client.post(
        "/api/students",
        json={"name": "홍길동", "grade": "중2", "phone": "010-1111-2222"},
    )
    assert created.status_code == 200
    student_id = created.json()["id"]

    unpaid = client.post(
        "/api/payments",
        json={
            "student_id": student_id,
            "billing_month": "2026-04",
            "amount_due": 300000,
            "amount_paid": 0,
        },
    )
    assert unpaid.status_code == 200
    assert unpaid.json()["status"] == "UNPAID"

    listed = client.get("/api/reports/unpaid", params={"billing_month": "2026-04"})
    assert listed.status_code == 200
    assert len(listed.json()) >= 1
