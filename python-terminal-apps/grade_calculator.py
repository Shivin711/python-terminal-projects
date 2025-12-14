# PROCEDURAL FORMAT VERSION:

"""
assignment_scores, test_scores, assign_av, test_av, exam_score = [], [], 0, 0, 0
print("\nWELCOME TO THE GRADE CALCULATOR!\n")
print("Please enter all percentages in between 0 and 100, and the three beginning inputs must add up to 100.")


def list_assignment_scores():
    num = int(input("How many assignments did you have?    "))
    score = int(input("What is a score you got for an assignment?   "))
    assignment_scores.append(score)
    for i in range(num - 1):
        score = int(input("What is another score you got for an assignment?    "))
        assignment_scores.append(score)
    calculate_assignment_scores()


def calculate_assignment_scores():
    global assign_av
    for i in assignment_scores:
        assign_av += i
    assign_av = assign_av / len(assignment_scores)
    assign_av = round(assign_av, 2)
    print(f"The average of your assignment scores is {assign_av}.")
    list_test_scores()


def list_test_scores():
    num = int(input("How many tests did you have?    "))
    score = int(input("What is a score you got for a test?   "))
    test_scores.append(score)
    for i in range(num - 1):
        score = int(input("What is another score you got for a test?    "))
        test_scores.append(score)
    calculate_test_scores()


def calculate_test_scores():
    global test_av
    for i in test_scores:
        test_av += i
    test_av = test_av / len(test_scores)
    test_av = round(test_av, 2)
    print(f"The average of your tests scores is {test_av}.")
    calculate_final_exam()


def calculate_final_exam():
    global exam_score
    exam_score = int(input("What did you get on the final exam?   "))
    calculate_grade_num()


def calculate_grade_num():
    global assign_full, test_full, exam_full
    assign_full, test_full = round(assign_dec * assign_av, 2), round(test_dec * test_av, 2)
    exam_full = round(exam_dec * exam_score)
    grade_num = assign_full + test_full + exam_full
    print(f"\nYour final grade is {grade_num}!")


def menu():
    global assign_dec, test_dec, exam_dec
    assign_dec = int(input("What percent of your grade are your assignments?    ")) / 100
    test_dec = int(input("What percent of your grade are your tests?   ")) /100
    exam_dec = int(input("What percent of your grade is your exam?   ")) / 100

    if assign_dec < 0 or assign_dec > 1 or test_dec < 0 or test_dec > 1 or exam_dec < 0 or exam_dec > 1:
        print("Invalid inputs. Please try again.")
        menu()
    elif assign_dec + test_dec + exam_dec != 1:
        print("Invalid inputs. Please try again.")
        menu()

    list_assignment_scores()

menu()
"""


# OOP FORMAT VERSION:

class GradeCalculator():
    def __init__(self, assignment_scores = [], test_scores = [], assign_av = 0, test_av = 0, exam_score = 0):
        self.assignment_scores = assignment_scores
        self.test_scores = test_scores 
        self.assign_av = assign_av
        self.test_av = test_av
        self.exam_score = exam_score
        print("\nWELCOME TO THE GRADE CALCULATOR!\n")
        print("Please enter all percentages in between 0 and 100, and the three beginning inputs must add up to 100.")
        self.menu()


    def list_assignment_scores(self):
        self.num = int(input("How many assignments did you have?    "))
        self.score = int(input("What is a score you got for an assignment?   "))
        self.assignment_scores.append(self.score)
        for i in range(self.num - 1):
            self.score = int(input("What is another score you got for an assignment?    "))
            self.assignment_scores.append(self.score)
        self.calculate_assignment_scores()


    def calculate_assignment_scores(self):
        for i in self.assignment_scores:
            self.assign_av += i
        self.assign_av = self.assign_av / len(self.assignment_scores)
        self.assign_av = round(self.assign_av, 2)
        print(f"The average of your assignment scores is {self.assign_av}.")
        self.list_test_scores()


    def list_test_scores(self):
        self.num = int(input("How many tests did you have?    "))
        self.score = int(input("What is a score you got for a test?   "))
        self.test_scores.append(self.score)
        for i in range(self.num - 1):
            self.score = int(input("What is another score you got for a test?    "))
            self.test_scores.append(self.score)
        self.calculate_test_scores()


    def calculate_test_scores(self):
        for i in self.test_scores:
            self.test_av += i
        self.test_av = self.test_av / len(self.test_scores)
        self.test_av = round(self.test_av, 2)
        print(f"The average of your tests scores is {self.test_av}.")
        self.calculate_final_exam()


    def calculate_final_exam(self):
        self.exam_score = int(input("What did you get on the final exam?   "))
        self.calculate_grade_num()


    def calculate_grade_num(self):
        self.assign_full, self.test_full = round(self.assign_dec * self.assign_av, 2), round(self.test_dec * self.test_av, 2)
        self.exam_full = round(self.exam_dec * self.exam_score)
        self.grade_num = self.assign_full + self.test_full + self.exam_full
        print(f"\nYour final grade is {self.grade_num}!")


    def menu(self):
        self.assign_dec = int(input("What percent of your grade are your assignments?    ")) / 100
        self.test_dec = int(input("What percent of your grade are your tests?   ")) /100
        self.exam_dec = int(input("What percent of your grade is your exam?   ")) / 100

        if self.assign_dec < 0 or self.assign_dec > 1 or self.test_dec < 0 or self.test_dec > 1 or self.exam_dec < 0 or self.exam_dec > 1:
            print("Invalid inputs. Please try again.")
            self.menu()
        elif self.assign_dec + self.test_dec + self.exam_dec != 1:
            print("Invalid inputs. Please try again.")
            self.menu()
        self.list_assignment_scores()

calc = GradeCalculator()