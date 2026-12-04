def output_tasks():
    for num, task in enumerate(tasks, start = 1):
        print(num, task)

def load_tasks():
    tasks = []
    try:
        with open('todo.txt') as file:
                for line in file:
                    tasks.append(line.rstrip())
    except FileNotFoundError:
        pass
    return tasks

def save_tasks(tasks):
    with open('todo.txt', 'w') as file:
            for task in tasks:
                file.write(f"{task}\n")

while True:
    try:
        print("1 - Add task\n2 - Delete task\n3 - Nothing")
        command = int(input("Enrter a number of what you want: "))
    except ValueError:
        continue

    tasks = load_tasks()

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

            output_tasks()

            t = input("Enter number of task you want to delete: ")
            if t == "":
                break

            try:
                t = int(t)
            except ValueError:
                print("Enter number.")
                continue
            
            if 0 < t <= len(tasks):
                del tasks[t-1]
            else:
                print("No such task.")
            
            
    if command == 3:
        break

    output_tasks()

    save_tasks(tasks)


    