tasks = []                       

while True:
    print()
    print("Меню:")
    print("1 - Показать все задачи")
    print("2 - Добавить задачу")
    print("3 - Отметить задачу как выполненную (удалить)")
    print("4 - Выйти")
    choice = input("Выберите пункт меню: ")

    if choice == "1":
        if tasks:
            print("Ваши задачи:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
        else:
            print("Список задач пуст!")
    elif choice == "2":
        task = input("Введите описание задачи: ")
        if task:
            tasks.append(task)
            print(f'Задача "{task}" добавлена!')
        else:
            print("Задача не может быть пустой!")
    elif choice == "3":
        if tasks:
            print("Ваши задачи:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
            num = input("Какую задачу выполнили? ")
            if num.isdigit() and 1 <= int(num) <= len(tasks):
                removed = tasks.pop(int(num) - 1)
                print(f'Задача "{removed}" удалена!')
            else:
                print("Неверный номер задачи!")
        else:
            print("Список задач пуст!")
    elif choice == "4":
        print("Выход из программы.")
        break
    else:
        print("Нет такого пункта меню, попробуйте еще раз!")
