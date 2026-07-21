---
description: "Use when editing LinguaAI frontend dashboard/admin routes, role-based access, or protected navigation behavior."
applyTo: ["frontend/src/app/(dashboard)/**/*.tsx", "frontend/src/app/(admin)/**/*.tsx"]
---
# LinguaAI Frontend Role Rules

- Treat dashboard routes as authenticated user surfaces and admin routes as privileged surfaces.
- Keep role checks centralized so components do not each invent their own access rules.
- Redirect unauthorized users before rendering sensitive dashboard or admin content.
- Keep sidebar and topbar navigation aligned with the authenticated user role.
- Avoid hardcoded demo names, XP, or roles in protected shells once real session data is available.
- Show a clear fallback state while session or role data is loading.