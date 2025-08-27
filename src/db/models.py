import enum

from sqlalchemy import Column, Enum, Integer, String

from src.database import Base


class StatusEnum(str, enum.Enum):
    created = "created"
    in_progress = "in_progress"
    done = "done"


class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String)
    status = Column(Enum(StatusEnum), default=StatusEnum.created)
