from fastapi import FastAPI
from tortoise.contrib.fastapi import register_tortoise

from todo.db_url import database_url
from todo.models.models import Todo, Todo_Pydantic, Todo_PydanticIn

app = FastAPI()

DB_URL = database_url()


@app.get("/")
async def read_root():
    return {"message": "Hello World"}


@app.get("/todos", response_model=list[Todo_Pydantic])
async def get_todos():
    return await Todo_Pydantic.from_queryset(Todo.all())


@app.post("/todos", response_model=Todo_Pydantic)
async def create_todos(todo_in: Todo_PydanticIn):
    todo_obj = await Todo.create(**todo_in.model_dump(exclude_unset=True))
    return await Todo_Pydantic.from_tortoise_orm(todo_obj)


register_tortoise(
    app,
    db_url=DB_URL,
    modules={"models": ["todo.models.models"]},
    generate_schemas=True,
    add_exception_handlers=True,
)
