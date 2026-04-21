class Student: 
    @classmethod
    def get_school_name(cls):
        return "ABC High School"

    def __init__(self, name, grade, age, classes): 
        self.name = name
        self.grade = grade
        self.age = age
        self.classes = classes

    def add_class(self, class_name): 
        self.classes.append(class_name)

    def remove_class(self, class_name): 
        self.classes.remove(class_name)

    def write_student_details(self): 
        with open(f'student_details_{self.name}.txt', 'w') as f: 
            f.write(f'Name: {self.name}\n')
            f.write(f'Grade: {self.grade}\n')
