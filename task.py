from linked_list import *

class Task:
    def __init__(self, name):
        self.name = name
        self.complete = "Incomplete"

class ToDoList:
    def __init__(self, list_name):
        self.list_name = list_name
        self.task_list = LinkedList()

    def add_task(self, task_name):
        new_task = Task(task_name)
        self.task_list.append(new_task)