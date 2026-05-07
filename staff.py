from person import Person  # correct — never from main


class Staff(Person):
    """Child of Person — adds role, department, and task management"""

    def __init__(self, name, age, role, department):
        super().__init__(name, age)  # call parent FIRST
        self.role = role             # e.g. Principal, Trainer
        self.department = department # e.g. Technology
        self._tasks = []             # private, starts empty

    def introduce(self):
        """Override — shows name, role, department, and task count"""
        print(f"Hi, I am {self.name}. I work as a {self.role} "
              f"in the {self.department} department. "
              f"I currently have {len(self._tasks)} task(s).")

    def manage(self):
        """Prints that the staff member is managing their department"""
        print(f"{self.name} is managing the {self.department} department.")

    def assign_task(self, task):
        """Appends a task to the staff member's task list"""
        self._tasks.append(task)
        print(f"Task '{task}' has been assigned to {self.name}.")

    def complete_task(self, task):
        """Removes a task from _tasks if it exists"""
        if task in self._tasks:
            self._tasks.remove(task)
            print(f"{self.name} has completed the task: '{task}'.")
        else:
            print(f"Task '{task}' was not found in {self.name}'s task list.")

    def pending_tasks(self):
        """Prints all pending tasks, numbered"""
        if not self._tasks:
            print(f"{self.name} has no pending tasks.")
        else:
            print(f"{self.name}'s pending tasks:")
            for i, task in enumerate(self._tasks, start=1):
                print(f"  {i}. {task}")

    def __str__(self):
        return f"Staff(name={self.name}, role={self.role}, dept={self.department})"
