#  LOCAL SCOPE 

def student_marks():
    marks = 85     
    print("Student Marks:", marks)
student_marks()
print()


#ENCLOSING SCOPE 

def college():
    college_name = "ABC College"   
    def department():
        department="CSE"
        print("College Name:", college_name)
        print("Department:", department)
    department()
college()

print()


#GLOBAL SCOPE 

city = "Chennai"   

def show_city():
    print("City:", city)

show_city()
print()

def outer():
    y = 25    # enclosing variable

    def inner():
        print(y)

    inner()

outer()