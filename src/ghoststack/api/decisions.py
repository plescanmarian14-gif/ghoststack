from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ghoststack.db.models import ArchitectureDecision
from ghoststack.db.session import get_db
from ghoststack.schemas.decision import DecisionCreate, DecisionRead

router = APIRouter(prefix="/decisions", tags=["decisions"])


@router.post("/", response_model=DecisionRead, status_code=status.HTTP_201_CREATED)
async def create_decision(
    payload: DecisionCreate,
    db: AsyncSession = Depends(get_db),
) -> ArchitectureDecision:
    """Salvează o nouă decizie de arhitectură în PostgreSQL."""
    new_decision = ArchitectureDecision(**payload.model_dump())
    db.add(new_decision)
    await db.commit()
    await db.refresh(new_decision)
    return new_decision


@router.get("/", response_model=list[DecisionRead])
async def list_decisions(
    db: AsyncSession = Depends(get_db),
) -> list[ArchitectureDecision]:
    """Returnează toate deciziile de arhitectură, cele mai noi primele."""
    result = await db.execute(
        select(ArchitectureDecision).order_by(ArchitectureDecision.created_at.desc())
    )
    return list(result.scalars().all())


@router.get("/{decision_id}", response_model=DecisionRead)
async def get_decision(
    decision_id: int,
    db: AsyncSession = Depends(get_db),
) -> ArchitectureDecision:
    """Returnează o singură decizie după ID sau 404 dacă nu există."""
    decision = await db.get(ArchitectureDecision, decision_id)
    if decision is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Decision with id {decision_id} not found",
        )
    return decision
