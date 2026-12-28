from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class DecisionCreate(BaseModel):
    """Datele necesare pentru a crea o decizie nouă (input)."""

    title: str = Field(..., min_length=3, max_length=200)
    context: str = Field(..., min_length=10)
    decision: str = Field(..., min_length=10)
    status: str = Field(default="accepted", max_length=50)


class DecisionRead(BaseModel):
    """Datele returnate de API pentru o decizie (output)."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    context: str
    decision: str
    status: str
    created_at: datetime