from tortoise import fields
from tortoise.models import Model
from tortoise.contrib.pydantic import pydantic_model_creator


class Todo(Model):
    id = fields.IntField(pk=True)
    title = fields.CharField(max_length=255)
    completed = fields.BooleanField(default=False)

    class Meta:
        table = "todos"


Todo_Pydantic = pydantic_model_creator(Todo, name="Todo")
Todo_PydanticIn = pydantic_model_creator(Todo, name="TodoIn", exclude_readonly=True)
