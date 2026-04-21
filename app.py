import sys
from db import init_db, get_session
import services
from models import StatusEnum

def show_menu():
    print("\n--- TASK MANAGER MENU ---")
    print("1. Добавить пользователя")
    print("2. Добавить категорию")
    print("3. Добавить задачу")
    print("4. Показать всех пользователей")
    print("5. Показать все задачи (с фильтрацией)")
    print("6. Обновить статус задачи")
    print("7. Удалить пользователя")
    print("8. Выход")

def main():
    init_db()  # Шаг 3.2 Создание таблиц
    session = get_session()
    
    while True:
        show_menu()
        choice = input("Выберите действие (1-8): ").strip()
        
        try:
            if choice == '1':
                username = input("Имя пользователя: ").strip()
                email = input("Email пользователя: ").strip()
                if not username or not email:
                    raise ValueError("Имя и Email не могут быть пустыми.")
                new_user = services.create_user(session, username, email)
                print(f"Пользователь добавлен: {new_user}")
                
            elif choice == '2':
                name = input("Название категории: ").strip()
                if not name:
                    raise ValueError("Название категории не может быть пустым.")
                new_category = services.create_category(session, name)
                print(f"Категория добавлена: {new_category}")
                
            elif choice == '3':
                title = input("Название задачи: ").strip()
                desc = input("Описание задачи: ").strip()
                user_id = input("ID пользователя (кому назначена): ").strip()
                cat_id = input("ID категории: ").strip()
                
                if not user_id.isdigit() or not cat_id.isdigit():
                    raise ValueError("ID пользователя и категории должны быть числами.")
                
                new_task = services.create_task(
                    session, title, desc, int(user_id), int(cat_id)
                )
                print(f"Задача добавлена: {new_task}")

            elif choice == '4':
                users = services.get_all_users(session)
                print("\nСписок пользователей:")
                for u in users:
                    print(u)
                    
            elif choice == '5':
                status_filter = input("Отфильтровать по статусу? (pending/in_progress/done / пусто для всех): ").strip().upper()
                tasks = services.get_all_tasks(session)
                print("\nСписок задач:")
                for t in tasks:
                    if status_filter and status_filter != t.status.name:
                        continue
                    print(t)
                    
            elif choice == '6':
                task_id = input("Введите ID задачи: ").strip()
                if not task_id.isdigit():
                    raise ValueError("ID задачи должно быть числом.")
                    
                status_str = input("Новый статус (PENDING, IN_PROGRESS, DONE): ").strip().upper()
                if status_str not in list(StatusEnum.__members__.keys()):
                    raise ValueError(f"Недопустимый статус. Возможные варианты: {list(StatusEnum.__members__.keys())}")
                    
                updated_task = services.update_task_status(session, int(task_id), StatusEnum[status_str])
                print(f"Статус задачи обновлен: {updated_task}")
                
            elif choice == '7':
                user_id = input("Введите ID пользователя для удаления: ").strip()
                if not user_id.isdigit():
                    raise ValueError("ID пользователя должно быть числом.")
                services.delete_user(session, int(user_id))
                print(f"Пользователь с ID {user_id} был удален (вместе со всеми его задачами).")
                
            elif choice == '8':
                print("Выход из программы...")
                session.close()
                sys.exit(0)
            else:
                print("Неизвестная команда. Попробуйте еще раз.")
                
        except ValueError as e:
            # Обработка пользовательских ошибок и ошибок бизнес логики (Шаг 7)
            print(f">>>> Ошибка: {e}")
        except Exception as e:
            # Общая обработка ошибок
            print(f">>>> Непредвиденная ошибка: {e}")

if __name__ == "__main__":
    main()
