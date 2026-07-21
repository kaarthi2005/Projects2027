from datetime import datetime, timedelta

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.database import get_db
from app.models import PracticeSession, User
from app.schemas import UserOut

router = APIRouter()


def require_admin(current_user: User = Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required",
        )
    return current_user


@router.get("/summary")
def read_admin_summary(
    _: UserOut = Depends(require_admin),
    db: Session = Depends(get_db),
):
    now = datetime.utcnow()
    week_start = now - timedelta(days=6)

    usage_data = []
    for offset in range(7):
        day_start = (week_start + timedelta(days=offset)).date()
        day_end = day_start + timedelta(days=1)

        active_users = (
            db.query(func.count(func.distinct(PracticeSession.user_id)))
            .filter(PracticeSession.created_at >= datetime.combine(day_start, datetime.min.time()))
            .filter(PracticeSession.created_at < datetime.combine(day_end, datetime.min.time()))
            .scalar()
            or 0
        )
        new_users = (
            db.query(func.count(User.id))
            .filter(User.created_at >= datetime.combine(day_start, datetime.min.time()))
            .filter(User.created_at < datetime.combine(day_end, datetime.min.time()))
            .scalar()
            or 0
        )

        usage_data.append(
            {
                "name": day_start.strftime("%a"),
                "active": active_users,
                "new": new_users,
            }
        )

    module_rows = (
        db.query(
            PracticeSession.module_type,
            func.count(PracticeSession.id),
        )
        .group_by(PracticeSession.module_type)
        .order_by(func.count(PracticeSession.id).desc())
        .all()
    )

    total_users = db.query(func.count(User.id)).scalar() or 0
    total_practices = db.query(func.count(PracticeSession.id)).scalar() or 0
    average_score = db.query(func.avg(PracticeSession.score)).scalar() or 0
    active_users_7d = (
        db.query(func.count(func.distinct(PracticeSession.user_id)))
        .filter(PracticeSession.created_at >= week_start)
        .scalar()
        or 0
    )

    module_stats = [
        {
            "name": module_type.title(),
            "users": count,
            "color": color,
        }
        for (module_type, count), color in zip(
            module_rows,
            ["#8b5cf6", "#06b6d4", "#10b981", "#f59e0b"],
        )
    ]

    return {
        "kpis": {
            "total_users": total_users,
            "active_users_7d": active_users_7d,
            "avg_practice_score": round(float(average_score), 1) if total_practices else 0,
            "total_practices": total_practices,
        },
        "usage_data": usage_data,
        "module_stats": module_stats,
        "system_status": [
            {
                "type": "success",
                "title": "All API services operational",
                "description": "Backend routes are responding normally.",
            },
            {
                "type": "warning",
                "title": "Database usage growing",
                "description": "Practice history is accumulating as learners complete sessions.",
            },
        ],
    }