from enum import Enum

from pydantic import BaseModel, ConfigDict


class StatusEnum(str, Enum):
    created = "created"
    in_progress = "in_progress"
    done = "done"


class TaskBase(BaseModel):
    title: str
    description: str | None = None
    status: StatusEnum = StatusEnum.created


class TaskCreate(TaskBase):
    pass


class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: StatusEnum | None = None


class Task(TaskBase):
    id: int
    model_config = ConfigDict(from_attributes=True)
