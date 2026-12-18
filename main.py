from uuid import uuid4

from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel


# глобал переменная
app = FastAPI()

# обращение к серверу
# noinspection bad-argument-type
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
)


# тело задачи
class Task(BaseModel):
    id: str
    title: str
    completed: bool


# что пользователь вводит
class TaskCreate(BaseModel):
    title: str


# для изменения шобы значения не брал
class TaskUpdate(BaseModel):
    title: str | None = None
    completed: bool | None = None


# списочек тела
tasks: list[Task] = []


# сохраняет
@app.get("/tasks")
def read_tasks() -> list[Task]:
    return tasks


# добавляет
@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task(payload:TaskCreate) -> Task:
    new_task = Task(id = str(uuid4()), title = payload.title, completed = False)

    tasks.append(new_task)
    return new_task


# комплитед и изменение
@app.patch("/tasks/{task_id}")
def complete_and_up_task(task_id: str, payload:TaskUpdate) -> Task:
    for task in tasks:
        if task.id == task_id:
            if payload.title is not None:
                task.title = payload.title
            if payload.completed is not None:
                task.completed = payload.completed
            return task
    raise HTTPException(status_code=404, detail="задача не найдена")


# удаление
@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: str) -> None :
    for task in tasks:
        if task.id == task_id:
            tasks.remove(task)

            return None
    raise HTTPException(status_code=404, detail="задача не найдена")


# категории


class Categories(BaseModel):
    id: str
    name: str


class CategoriesCreate(BaseModel):
    name: str


class CategoriesUpdate(BaseModel):
    name: str | None = None



categories: list[Categories] = []


# гет
@app.get("/categories")
def read_categories() -> list[Categories]:
    return categories


# создание
@app.post("/categories", status_code=status.HTTP_201_CREATED)
def create_new_category(payload:CategoriesCreate) -> Categories:
    new_category = Categories(id = str(uuid4()), name = payload.name)

    categories.append(new_category)
    return new_category


# обновить категорию
@app.patch("/categories/{category_id}")
def update_category(category_id: str, payload:CategoriesUpdate) -> Categories:
    for category in categories:
        if category.id == category_id:
            if payload.name is not None:
                category.name = payload.name
            return category
    raise HTTPException(status_code=404, detail="Category not found")


# Удалить категорию
@app.delete("/categories/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_category(category_id: str) -> None :
    for category in categories:
        if category.id == category_id:
            categories.remove(category)
            return None
    raise HTTPException(status_code=404, detail="Category not found")

