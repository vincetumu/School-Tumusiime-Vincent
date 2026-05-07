from person import Person


class Staff(Person):
    def __init__(self, name, age, role, department):
        super().__init__(name, age)  
        self.role = role             
        self.department = department 
        self._tasks = []             

    def introduce(self):
        print(f"Hi, I am {self.name}. I work as a {self.role} "
              f"in the {self.department} department. "
              f"I currently have {len(self._tasks)} task(s).")

    def manage(self):
        print(f"{self.name} is managing the {self.department} department.")

    def assign_task(self, task):
        self._tasks.append(task)
        print(f"Task '{task}' has been assigned to {self.name}.")

    def complete_task(self, task):
        if task in self._tasks:
            self._tasks.remove(task)
            print(f"{self.name} has completed the task: '{task}'.")
        else:
            print(f"Task '{task}' was not found in {self.name}'s task list.")

    def pending_tasks(self):
        if not self._tasks:
            print(f"{self.name} has no pending tasks.")
        else:
            print(f"{self.name}'s pending tasks:")
            for i, task in enumerate(self._tasks, start=1):
                print(f"  {i}. {task}")

    def __str__(self):
        return f"Staff(name={self.name}, role={self.role}, dept={self.department})"
