tasks = []


def add_task(task):
    tasks.append(task)


add_task("学习 Git")

print("Todo App")
print("当前任务数量：", len(tasks))
print("任务列表：", tasks)

tasks = []


def add_task(task):
    tasks.append(task)


def delete_task(task):
    if task in tasks:
        tasks.remove(task)


add_task("学习 Git")
add_task("学习 Python")
delete_task("学习 Python")

print("Todo App - 任务管理工具")
print("当前任务数量：", len(tasks))
print("任务列表：", tasks)