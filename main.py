from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

# codigo no terminal para iniciar o servidor
# uvicorn main:app --reload



health = {"status": "ok", "version": "1.0.0"}
@app.get("/health")
def health_check():
    return health



class Item(BaseModel):
    id: uuid.UUID = Field(default_factory=uuid.uuid4)
    name: str = Field(min_length=3, max_length=50)
    preco: float = Field(gt=0)
    disponivel: bool = Field(default=True)

db_items = [
    Item(name="Item 1", preco=10.0),
    Item(name="Item 2", preco=20.0),
    Item(name="Item 3", preco=30.0)
]


@app.get("/items", response_model=list[Item])
def get_items():
    return db_items

@app.get("/items/{id}", response_model=Item)
def get_item(id: uuid.UUID):
    for item in db_items:
        if item.id == id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")

@app.post("/items", response_model=Item)
def create_item(item: Item):
    db_items.append(item)
    return item

