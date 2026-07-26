from pydantic import BaseModel, Field
from typing import Optional


class BranchCreate(BaseModel):
    branch_name: str = Field(..., max_length=100)
    branch_code: str = Field(..., max_length=10)
    city: str
    state: str
    manager_name: str


class BranchUpdate(BaseModel):
    branch_name: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    manager_name: Optional[str] = None


class BranchResponse(BranchCreate):
    branch_id: int
    branch_status: str

    class Config:
        from_attributes = True