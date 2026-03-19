tasks = []

def show_menu():
    print("\nМеню:")
    print("1. Добавить новую задачу")
    print("2. Показать список задач")
    print("3. Отметить задачу выполненной")
    print("4. Удалить задачу")
    print("5. Выйти")

    while True:
        show_menu()
        choice = input("Выберите действие(1-5):")

        if choice == '1': 
            title = input("Введите название задачи: ")
            task = {"title": title, "done": False}
            tasks.append(task)
            print(f"Задача \"{title}\" добавлена.")


        elif choice == '2':
            if not task:
                print("Список пуст.")
            else:
                print("\nВаши задачи:")
                for i, task in enumerate(tasks, start=1):
                    status = "✅" if task ["done"] else "❌"
                    print(f"{i}. {task['title']} [{status}]") 


        elif choice == '3':
            print({task['title']})

            
 
        elif choice == '4':
            pass

        elif choice == '5':
            print("Выход...")
            break
        else:
            print("Неверное значение")