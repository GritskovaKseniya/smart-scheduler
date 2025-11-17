from fastapi import APIRouter

router = APIRouter()

@router.get("/plans", response_model=list)
async def get_plans():
    return []

@router.post("/plans", response_model=dict)
async def create_plan(plan: dict):
    return plan

@router.get("/plans/{plan_id}", response_model=dict)
async def get_plan(plan_id: int):
    return {"id": plan_id}

@router.put("/plans/{plan_id}", response_model=dict)
async def update_plan(plan_id: int, plan: dict):
    return {"id": plan_id, **plan}

@router.delete("/plans/{plan_id}", response_model=dict)
async def delete_plan(plan_id: int):
    return {"id": plan_id, "status": "deleted"}