import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, User, Category, Task, StatusEnum
from services import create_user, get_user, create_category, create_task, get_all_tasks, update_task_status, delete_user

# Тестовая БД in-memory
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

@pytest.fixture(scope="module")
def engine():
    return create_engine(SQLALCHEMY_DATABASE_URL)

@pytest.fixture(scope="module")
def tables(engine):
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

@pytest.fixture(autouse=True)
def db_session(engine, tables):
    """
    Создает новую сессию для каждого теста и откатывает изменения
    после окончания.
    """
    connection = engine.connect()
    transaction = connection.begin()
    session = sessionmaker(autocommit=False, autoflush=False, bind=connection)()
    
    yield session
    
    session.close()
    transaction.rollback()
    connection.close()


def test_create_entity(db_session):
    user = create_user(db_session, username="John Doe", email="john@example.com")
    assert user.id is not None
    assert user.username == "John Doe"
    assert user.email == "john@example.com"

def test_read_entity(db_session):
    u = create_user(db_session, username="Alice", email="alice@test.com")
    fetched_user = get_user(db_session, u.id)
    assert fetched_user.username == "Alice"

def test_update_entity(db_session):
    u = create_user(db_session, username="Bob", email="bob@test.com")
    c = create_category(db_session, name="Work")
    t = create_task(db_session, title="Do math", description="Algebra", user_id=u.id, category_id=c.id)
    assert t.status == StatusEnum.PENDING
    
    updated_t = update_task_status(db_session, t.id, StatusEnum.DONE)
    assert updated_t.status == StatusEnum.DONE

def test_delete_entity(db_session):
    u = create_user(db_session, username="Delete Me", email="del@example.com")
    assert get_user(db_session, u.id) is not None
    delete_user(db_session, u.id)
    with pytest.raises(ValueError):
        get_user(db_session, u.id)

def test_relation_created(db_session):
    # Проверка связи FK (User -> Tasks, Category -> Tasks)
    u = create_user(db_session, username="Charlie", email="charlie@test.com")
    c = create_category(db_session, name="Chores")
    t = create_task(db_session, title="Clean Room", description="Vacuum", user_id=u.id, category_id=c.id)
    
    assert t.user.id == u.id
    assert t.category.id == c.id
    assert len(u.tasks) == 1
    assert len(c.tasks) == 1
    assert u.tasks[0].title == "Clean Room"

def test_error_handling(db_session):
    # Тест 1: Удаление несуществующей записи
    with pytest.raises(ValueError, match="Пользователь с id 999 не найден."):
        delete_user(db_session, 999)
        
    # Тест 2: Нарушение уникальности (дубликат email)
    create_user(db_session, username="Unique", email="uniq@example.com")
    with pytest.raises(ValueError, match="Пользователь с таким email уже существует!"):
        create_user(db_session, username="Duplicate", email="uniq@example.com")
        
    # Тест 3: Обновление несуществующей записи
    with pytest.raises(ValueError, match="Задачи с id 999 не существует."):
        update_task_status(db_session, 999, StatusEnum.DONE)
