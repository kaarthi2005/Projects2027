from collections import defaultdict

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.core.security import get_current_user
from app.models import PracticeSession, User
from app.schemas import UserOut, UserProgressOut, PracticeSummary

router = APIRouter()


@router.get("/me", response_model=UserOut)
def read_current_user(current_user: User = Depends(get_current_user)):
    return current_user


@router.get("/leaderboard", response_model=list[UserOut])
def read_leaderboard(db: Session = Depends(get_db)):
    return (
        db.query(User)
        .order_by(User.xp.desc(), User.streak.desc(), User.created_at.asc())
        .limit(10)
        .all()
    )


@router.get("/me/progress", response_model=UserProgressOut)
def read_current_user_progress(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    practices = (
        db.query(PracticeSession)
        .filter(PracticeSession.user_id == current_user.id)
        .order_by(PracticeSession.created_at.desc())
        .all()
    )

    total_practices = len(practices)
    average_score = round(sum(p.score for p in practices) / total_practices, 1) if total_practices else 0.0

    module_scores: dict[str, list[int]] = defaultdict(list)
    for practice in practices:
        module_scores[practice.module_type].append(practice.score)

    module_averages = {
        module: round(sum(scores) / len(scores), 1)
        for module, scores in module_scores.items()
        if scores
    }

    return {
        "total_practices": total_practices,
        "average_score": average_score,
        "total_modules": len(module_averages),
        "recent_practices": practices[:5],
        "module_averages": module_averages,
    }