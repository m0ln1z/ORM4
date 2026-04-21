from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from models import User, Category, Task, StatusEnum

def create_user(session: Session, username: str, email: str) -> User:
    try:
        new_user = User(username=username, email=email)
        session.add(new_user)
        session.commit()
        session.refresh(new_user)
        return new_user
    except IntegrityError as e:
        session.rollback()
        raise ValueError("Ошибка: Пользователь с таким email уже существует!") from e

def get_user(session: Session, user_id: int) -> User:
    user = session.query(User).filter_by(id=user_id).first()
    if not user:
        raise ValueError(f"Пользователь с id {user_id} не найден.")
    return user

def get_all_users(session: Session) -> list[User]:
    return session.query(User).all()

def create_category(session: Session, name: str) -> Category:
    try:
        new_category = Category(name=name)
        session.add(new_category)
        session.commit()
        session.refresh(new_category)
        return new_category
    except IntegrityError as e:
        session.rollback()
        raise ValueError("Ошибка: Категория с таким именем уже существует!") from e

def create_task(session: Session, title: str, description: str, user_id: int, category_id: int) -> Task:
    # Проверка, существуют ли пользователь и категория
    if not session.query(User).filter_by(id=user_id).first():
        raise ValueError(f"Ошибка: Пользователя с id {user_id} не существует.")
    if not session.query(Category).filter_by(id=category_id).first():
        raise ValueError(f"Ошибка: Категории с id {category_id} не существует.")

    try:
        new_task = Task(
            title=title, 
            description=description, 
            user_id=user_id, 
            category_id=category_id,
            status=StatusEnum.PENDING
        )
        session.add(new_task)
        session.commit()
        session.refresh(new_task)
        return new_task
    except Exception as e:
        session.rollback()
        raise e

def get_all_tasks(session: Session) -> list[Task]:
    return session.query(Task).all()

def update_task_status(session: Session, task_id: int, new_status: StatusEnum) -> Task:
    task = session.query(Task).filter_by(id=task_id).first()
    if not task:
        raise ValueError(f"Ошибка: Задачи с id {task_id} не существует.")
    
    task.status = new_status
    session.commit()
    session.refresh(task)
    return task

def delete_user(session: Session, user_id: int) -> bool:
    user = session.query(User).filter_by(id=user_id).first()
    if not user:
        raise ValueError(f"Ошибка: Невозможно удалить. Пользователь с id {user_id} не найден.")
    
    session.delete(user)
    session.commit()
    return True
