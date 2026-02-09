# 🐛 Backend Debugging Challenge: The "Broken" Multi-Tenant Todo System

## 📖 Scenario
You have just joined the team as a Senior Backend Engineer. Your predecessor shipped a critical **Multi-Tenant Todo API** right before leaving the company.

Management thinks it works because "the server starts" and "PRs were merged".
**The reality? It's a disaster.**

Tenants are seeing each other's data, authentication is broken, and the API behaves inconsistently. Your job is to save the day.

## 🎯 Your Mission
You have **[Time Limit]** to find and fix as many logical, security, and API bugs as possible.

**The system MUST:**
1.  Register and authenticate users correctly.
2.  Enforce strict tenant isolation (Tenant A should NEVER see Tenant B's data).
3.  Validate all user inputs properly.
4.  Secure API endpoints with proper JWT verification.
5.  Return correct HTTP status codes for all scenarios.

## 🛠️ Tech Stack
- **Python 3**: Runtime
- **Flask**: API Framework
- **MySQL**: Database
- **mysql-connector-python**: Raw SQL queries
- **PyJWT**: JWT authentication
- **bcrypt**: Password hashing

## ❌ What is Broken?
We don't know the full extent, but we've seen reports of:
- **Data Leaks**: Users somehow accessing other tenants' todos.
- **Ghost Access**: Forged tokens being accepted by the system.
- **Crashes**: Random API failures on certain inputs.
- **Confusing Responses**: API returns success when it should return errors.

## ✅ Definition of Done
To complete the challenge, you must ensure:
1.  **Tenant Isolation**: Each tenant can ONLY access their own data.
2.  **Input Validation**: All required fields are validated before processing.
3.  **Security**: JWT tokens are properly verified; forged tokens are rejected.
4.  **API Correctness**: Proper HTTP status codes (200, 400, 401, 404) are returned.
5.  **Stability**: The server stays up under invalid inputs.

## 🚀 How to Start
1.  `python -m venv venv && venv\Scripts\activate`
2.  `pip install -r requirements.txt`
3.  Setup your `.env` (DB credentials).
4.  `mysql -u root -p < app/schema.sql`
5.  `python -m app.main`
6.  **Start Hunting!**

Good luck. You'll need it.
