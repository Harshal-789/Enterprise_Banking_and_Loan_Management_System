from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal
from models.branch_model import Branch
from schemas.branch_schema import BranchCreate, BranchUpdate, BranchResponse

router = APIRouter(
    prefix="/branches",
    tags=["Branch Management"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=BranchResponse)
def create_branch(branch: BranchCreate):

    db: Session = next(get_db())

    new_branch = Branch(
        branch_name=branch.branch_name,
        branch_code=branch.branch_code,
        city=branch.city,
        state=branch.state,
        manager_name=branch.manager_name
    )

    db.add(new_branch)
    db.commit()
    db.refresh(new_branch)

    return new_branch


@router.get("/", response_model=list[BranchResponse])
def get_all_branches():

    db: Session = next(get_db())

    return db.query(Branch).all()


@router.get("/{branch_id}", response_model=BranchResponse)
def get_branch(branch_id: int):

    db: Session = next(get_db())

    branch = db.query(Branch).filter(Branch.branch_id == branch_id).first()

    if not branch:
        raise HTTPException(status_code=404, detail="Branch not found")

    return branch


@router.put("/{branch_id}", response_model=BranchResponse)
def update_branch(branch_id: int, updated: BranchUpdate):

    db: Session = next(get_db())

    branch = db.query(Branch).filter(Branch.branch_id == branch_id).first()

    if not branch:
        raise HTTPException(status_code=404, detail="Branch not found")

    for key, value in updated.model_dump(exclude_unset=True).items():
        setattr(branch, key, value)

    db.commit()
    db.refresh(branch)

    return branch


@router.delete("/{branch_id}")
def delete_branch(branch_id: int):

    db: Session = next(get_db())

    branch = db.query(Branch).filter(Branch.branch_id == branch_id).first()

    if not branch:
        raise HTTPException(status_code=404, detail="Branch not found")

    db.delete(branch)
    db.commit()

    return {"message": "Branch Deleted Successfully"}