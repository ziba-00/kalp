class Student:
    def __init__(self, name, grades):
        self.__name = name
        self.__grades = []

    @property
    def name(self):
        return self.__name
    @name.setter
    def name(self, name):
        self.__name = name

    @property
    def grades(self):
        return self.__grades

    def add_grades(self, grade):
        if 0 <= grade <= 100:
            self.__grades.append(grade)
        else:
            print("hata! not 0 ile 100 arasinda olamli ")

student1 = Student("John", 70)
print(student1.name, student1.grades)
