---
description: "Use when editing LinguaAI backend auth, user models, schemas, or practice persistence logic. Covers JWT, password hashing, and user/session data flow."
applyTo: ["backend/app/api/auth.py", "backend/app/core/**/*.py", "backend/app/models.py", "backend/app/schemas.py"]
---
# LinguaAI Auth and Model Rules

- Keep password hashing and JWT creation in shared core helpers rather than in routers.
- Treat email as the primary login identifier and keep register/login payloads aligned with that choice.
- Keep user and practice schemas minimal and consistent with the SQLAlchemy models.
- Prefer explicit default values for role, level, xp, streak, and active state.
- Ensure API responses never expose hashed passwords or other sensitive internals.
- When adding auth-protected routes, reuse the existing token dependency pattern instead of duplicating validation.
- Keep user-facing enums and strings stable so frontend logic does not need to guess values.