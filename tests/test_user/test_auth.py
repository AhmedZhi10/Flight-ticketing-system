import pytest
from httpx import ASGITransport, AsyncClient

from app.main import app

# إعداد الـ Base URL الوهمي للتست
BASE_URL = "http://test"


@pytest.mark.asyncio
async def test_auth_lifecycle():
    """
    اختبار كامل لدورة حياة المستخدم:
    1. التسجيل (Register)
    2. تسجيل الدخول (Login)
    3. التأكد من صلاحية التوكن (Get Me)
    """
    # استخدام ASGITransport يخلي التست يكلم الـ app مباشرة جوه الـ memory
    async with AsyncClient(transport=ASGITransport(app=app), base_url=BASE_URL) as ac:
        # 1. بيانات المستخدم
        email = "test_ahmed@example.com"
        password = "VeryStrongPassword123"
        full_name = "Ahmed Shaban"

        register_payload = {
            "email": email,
            "password": password,
            "full_name": full_name,
        }

        reg_res = await ac.post("/auth/register", json=register_payload)

        assert reg_res.status_code in [201, 400], f"Registration failed: {reg_res.text}"

        login_data = {"username": email, "password": password}
        login_res = await ac.post("/auth/jwt/login", data=login_data)

        assert login_res.status_code == 200, f"Login failed: {login_res.text}"
        token = login_res.json().get("access_token")
        assert token is not None, "No token found in login response"

        headers = {"Authorization": f"Bearer {token}"}

        me_res = await ac.get("/users/me", headers=headers)

        assert me_res.status_code == 200, f"Accessing /me failed: {me_res.text}"
        assert me_res.json()["email"] == email
        assert me_res.json()["full_name"] == full_name

    print("\n✅ User Auth Flow Tested Successfully!")
