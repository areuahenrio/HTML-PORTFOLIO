class User:
    def __init__(self, name):
        self.name = name

    def notify(self, task, status):
        print(f"{self.name} assigned task: {task}")
        print(f"Task: {task} is now {status}")


class TaskManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.tasks = []
        return cls._instance

    def add_task(self, actual_task):
        self.tasks.append(actual_task)


class BaseFactoryClassTask:
    def __init__(self, name):
        self.name = name
        self.status = "Not started"
        self.user = None

    def assign_user_task(self, user):
        self.user = user
        print(f"{user.name} assigned task: {self.name}")

    def status_change(self, changed_status):
        self.status = changed_status
        print(f"Task status: {self.name} changed to: {self.status}")
        if self.user:
            self.user.notify(self.name, self.status)


class Design(BaseFactoryClassTask):
    pass

class Review(BaseFactoryClassTask):
    pass

class Deployment(BaseFactoryClassTask):
    pass


class FactoryTask:
    def task_creation(self, type, name):
        if type == "Design":
            return Design(name)
        elif type == "Review":
            return Review(name)
        elif type == "Deployment":
            return Deployment(name)
        else:
            raise ValueError("Unknown task type")


jordan = User("Jordan")
alice = User("Alice")

factory = FactoryTask()

task1 = factory.task_creation("Design", "Design UI")
task2 = factory.task_creation("Review", "Review UI")
task3 = factory.task_creation("Deployment", "Deploy UI")

task1.assign_user_task(jordan)
task2.assign_user_task(alice)
task3.assign_user_task(jordan)

manager = TaskManager()
manager.add_task(task1)
manager.add_task(task2)
manager.add_task(task3)

task1.status_change("In Progress")
task2.status_change("Completed")
task3.status_change("Completed")
