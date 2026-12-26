from typing import Any

from sqlmodel import SQLModel, create_engine, Session, select
from db_models import User, Resume

DATABASE_URL = "sqlite:///miko.db"

# echo=True is useful during development to see SQL statements; set to False in production.
engine = create_engine(DATABASE_URL, echo=True)

def create_db_and_tables() -> None:
    """Create all tables defined in SQLModel metadata. Safe to call multiple times."""
    SQLModel.metadata.create_all(engine)

def get_session() -> Session:
    """Return a new database session. Remember to close or use as a context manager."""
    return Session(engine)

def get_next_resume_version(session: Session, user_id: int) -> int:
    """Return the next version number for a user's resume (starts at 1)."""
    statement = select(Resume).where(Resume.user_id == user_id)
    resumes = session.exec(statement).all()

    # Skip rows with a missing version so max() does not fail on None.
    versions = [resume.version for resume in resumes if resume.version is not None]
    if not versions:
        return 1

    return max(versions) + 1

def save_resume(
    session: Session,
    user_id: int,
    resume_data: Any,
    source: str,
    job_id: int | None = None,
) -> Resume:
    """Persist a new resume version for the given user.

    Rolls back the transaction and raises a clear RuntimeError on failure.
    """
    version = get_next_resume_version(session, user_id)

    resume = Resume(
        user_id=user_id,
        version=version,
        resume_data=resume_data.model_dump_json(),
        source=source,
        job_id=job_id
    )

    session.add(resume)
    try:
        session.commit()
    except Exception as exc:
        session.rollback()
        raise RuntimeError(
            f"Failed to save resume (version {version}) for user {user_id}: {exc}"
        ) from exc
    session.refresh(resume)

    return resume
