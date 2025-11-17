from fastapi import APIRouter

router = APIRouter()

@router.get("/orders")
async def get_orders():
    return {"message": "List of orders"}

@router.post("/orders")
async def create_order(order: dict):
    return {"message": "Order created", "order": order}

@router.get("/resources")
async def get_resources():
    return {"message": "List of resources"}

@router.post("/resources")
async def create_resource(resource: dict):
    return {"message": "Resource created", "resource": resource}