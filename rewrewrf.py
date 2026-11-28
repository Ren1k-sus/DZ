class Task:
    def __init__(self, title, description, deadline):
        self.title = title
        self.description = description
        self.deadline = deadline
        self.is_done = False

    def mark_done(self):
        self.is_done = True

    def __str__(self):
        status = "Виконано" if self.is_done else "Не виконано"
        return f"[{status}] {self.title} (до {self.deadline}) - {self.description}"


class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def remove_task(self, title):
        self.tasks = [t for t in self.tasks if t.title != title]

    def complete_task(self, title):
        for task in self.tasks:
            if task.title == title:
                task.mark_done()

    def show_tasks(self):
        if not self.tasks:
            print("Завдань немає.")
            return
        for task in self.tasks:
            print(task)


manager = TaskManager()

t1 = Task("Зробити ДЗ", "Написати два класи на Python", "сьогодні")
t2 = Task("Купити хліб", "Зайти в магазин після уроків", "завтра")

manager.add_task(t1)
manager.add_task(t2)
manager.show_tasks()

print("---")
manager.complete_task("Зробити ДЗ")
manager.remove_task("Купити хліб")
manager.show_tasks()