class ToDoList:
    def __init__(self, todos, etodos, gowhere, idx, remove):
        self.todos, self.etodos, self.gowhere, self.idx, self.remove = todos, etodos, gowhere, idx, remove
        print("\n~~~~~~~~~~~~~~~~~~~~~~~TO-DO LIST TRACKER~~~~~~~~~~~~~~~~~~~~~~~")
        print("Welcome! Here is the menu:")
        self.show_menu()

    def show_menu(self):
        print("\nType the corresponding number shown for the corresponding action.")
        print("1. View to-do list")
        print("2. Add item to to-do list")
        print("3. Remove item from to-do list")
        print("4. Empty entire list")

        gowhere = input("Enter a number from 1-4:    ")
        if gowhere == "1":
            self.view_todo_list()
        elif gowhere == "2":
            self.add_todo_list()
        elif gowhere == "3":
           self. remove_todo_list()
        elif gowhere == "4":
            self.empty_todo_list()
        else:
            print("ERROR: Invalid input. Please try again.")
            self.show_menu()
    
    def view_todo_list(self):
        self.etodos.clear()
        for self.idx in self.todos:
            self.etodos.append(str(self.todos.index(self.idx) + 1) + "). " + self.idx)
        if self.etodos == []:
            print("\nYour current to-do list is empty.")
            self.show_menu()
        else:
            print("\nHere is your current to-do list:")
            for i in self.etodos:
                print(i) 
            self.show_menu()

    def add_todo_list(self):
        self.idx = input("\nWhat is the to-do to add to the list?   ")
        self.todos.append(self.idx)
        self.show_menu()

    def remove_todo_list(self):
        self.etodos.clear()
        for self.idx in self.todos:
            self.etodos.append(str(self.todos.index(self.idx) + 1) + "). " + self.idx)
        if self.etodos == []:
            print("\nYour current to-do list is empty.")
            self.show_menu()
        else:
            print("\nHere is your current to-do list:")
            for i in self.etodos:
                print(i) 
        self.remove = int(input("Enter to-do to be removed (corresponding number):    "))
        if self.remove < len(self.todos) + 1 and self.remove > 0:
            del self.todos[self.remove - 1]
            del self.etodos[self.remove - 1]
        self.show_menu()

    def empty_todo_list(self):
        self.todos.clear()
        print("\nYour entire to-do list has successfully been emptied!")
        self.show_menu()
 

todolist = ToDoList([], [], None, None, None)