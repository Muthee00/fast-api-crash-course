from http.client import HTTPException
from typing import Optional

from fastapi import FastAPI
from pydantic import BaseModel
from app.routes.issues import router as issues_router
from app.routes.middleware.timer import timing_middleware
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

app.middleware("http")(timing_middleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(issues_router)


# @app.get("/item/{item_id}")
# async def read_item(item_id: int):
#     if item_id == 4242: # invalid order number
#         raise HTTPException(status_code=404, detail="Item not found")
#     return {"item_id": item_id}

# db = {}
# class Item(BaseModel):
#     name: str
#     description: Optional[str] = None
#     price: float

# @app.post("/items/", status_code=201)
# async def create_item(item: Item):
#     db[item.name] = item.model_dump()
#     # convert to a dictionary
#     return {"message": f"Item created with name {item.name}", "item": item}