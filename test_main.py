from main import Student

test_student = Student("Harshita", 12, 17, ["math", "science"])
test_student.write_student_details()

def test_add_class():
    test_student.add_class("english")
    assert "english" in test_student.classes

def test_remove_class():
    test_student.remove_class("math")
    assert "math" not in test_student.classes

def test_get_school_name():
    assert Student.get_school_name() == "ABC High School"

def test_file_creation():
    with open('student_details_Harshita.txt', 'r') as f:
        content = f.read()
        assert "Name: Harshita" in content
        assert "Grade: 12" in content