class StudentGrader:
    def __init__(self):
        self.students = {}

    def add_student(self, name):
        self.students[name] = []
        print(f"Student '{name}' added!")

    def add_score(self, name, score):
        if name in self.students:
            self.students[name].append(score)
            print(f"Score {score} added for '{name}'!")
        else:
            print("Student not found!")

    def calculate_average(self, name):
        if name in self.students:
            scores = self.students[name]
            if scores:
                average = sum(scores) / len(scores)
                return average
            else:
                return 0
        else:
            print("Student not found!")

    def display_results(self):
        for name, scores in self.students.items():
            average = self.calculate_average(name)
            print(f"Student: {name}, Scores: {scores}, Average: {average:.2f}")

def main():
    grader = StudentGrader()
    while True:
        print("\n1. Add Student")
        print("2. Add Score")
        print("3. Display Results")
        print("4. Quit")
        choice = input("Choose: ")
        if choice == "1":
            name = input("Enter student name: ")
            grader.add_student(name)
        elif choice == "2":
            name = input("Enter student name: ")
            score = float(input("Enter score: "))
            grader.add_score(name, score)
        elif choice == "3":
            grader.display_results()
        elif choice == "4":
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
