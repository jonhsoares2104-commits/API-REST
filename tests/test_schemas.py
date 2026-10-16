import pytest
from pydantic import ValidationError

from app.schemas import TaskCreate, TaskUpdate


def test_task_create_strips_title():
    task = TaskCreate(title="  Minha tarefa  ")
    assert task.title == "Minha tarefa"
    assert task.completed is False


def test_task_create_rejects_blank_title():
    with pytest.raises(ValidationError):
        TaskCreate(title="   ")


def test_task_update_allows_partial_update():
    task = TaskUpdate(completed=True)
    assert task.model_dump(exclude_unset=True) == {"completed": True}
