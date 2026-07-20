tasks = []


def add_task(task):
    tasks.append(task)


add_task("学习 Git")

print("Todo App")
print("当前任务数量：", len(tasks))
print("任务列表：", tasks)

def delete_task(task):
    tasks.remove(task)