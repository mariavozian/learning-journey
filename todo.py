while True:
    try:
        print("1 - Add task\n2 - Delete task\n3 - Nothing")
        command = int(input("Enrter a number of what you want: "))
    except ValueError:
        continue

    tasks = [] 

    with open('todo.txt') as file:
        for line in file:
            tasks.append(line.rstrip())

    if command == 1:
        while True:
            task = input("Enter task: ")
            if task != "" and task not in tasks:
                tasks.append(task)
            else:
                break

    if command == 2:
        while True:
            if tasks == []:
                print("You don`t have tasks")
                break
            for num, task in enumerate(tasks, start = 1):
                print(num, task)
            try:
                t = int(input("Enter number of task you want to delete: "))
                if 0 < t <= len(tasks):
                    del tasks[t-1]
                else:
                    continue
                if t == "":
                    break
            except ValueError:
                print("Enter number.")
            
            
    if command == 3:
        break

    for num, task in enumerate(tasks, start = 1):
        print(num, task)

    with open('todo.txt', 'w') as file:
        for task in tasks:
            file.write(f"{task}\n")

    