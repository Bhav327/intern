# API overview
Base URL: `http://localhost:8000/api`

- `POST /auth/register` — create student account
- `POST /auth/login` — sign in
- `GET /student/me` — current user
- `GET /student/profile`, `PUT /student/profile` — profile details
- `GET /student/applications` — saved opportunities
- `GET /internships/?q=python&location=remote` — search internships
- `GET /internships/{id}` — internship details
- `POST /internships/{id}/save` — save internship (Bearer token required)
- `POST /resume/upload` — upload PDF/DOCX (Bearer token required)
- `GET /matching/recommendations` — skill overlap ranking
- `POST /ai/ask` — career guidance (Bearer token required)
- `GET /admin/stats`, `POST /admin/internships`, `DELETE /admin/internships/{id}` — admin-only operations

Interactive Swagger documentation: `http://localhost:8000/docs`.
