import math

def create_file(s):
    with open("1.txt","a") as f:
        f.write(s['Name']+"\n")
        f.write(s["Student ID"]+"\n")
        f.write(str(s["Age"])+"\n")
        f.write(str(s["Attendance Percentage"])+"\n")
        f.write(str(s["Study Hours per Day"])+"\n")
        f.write(str(s["Previous Semester cgpa"])+"\n")

def add_student():
    while True:
        name=input("Enter student name:").strip()
        if name.replace(" ", "").isalpha():
            break
        else:
            print("Enter a valid input.")
    

    while True:
        student_id = input("Enter student ID:").strip()
        if student_id.isalnum():
            duplicate = False

            for x in student:
                if x["Student ID"] == student_id:
                    duplicate = True
                    break
            if duplicate:
                print("Student with this ID already exists.")
                print("Please try again.")
            else:
                break
        else:
            print("Please enter a valid ID ")
    while True:
        try:
            age = int(input("Enter age:"))
            if 0 < age <= 100:
                break
            else:
                print("Age must be between 1 and 100.")
        except ValueError:
            print("Enter a valid integer.")
    while True:
        try:
            attendance_percentage=float(input("Enter attendance percentage:"))
            if math.isfinite(attendance_percentage) and 0 <= attendance_percentage <= 100:
                break
            else:
                print("Attendance must be between 0 and 100.")
        except ValueError:
            print("Enter a valid input.")
    while True:
        try:
            study_hours_per_day=float(input("Enter study hours per day:"))
            if math.isfinite(study_hours_per_day) and 0 <= study_hours_per_day <= 24:
                break
            else:
                print("Study hours must be between 0 and 24.")
        except ValueError:
            print("Enter a valid input.")
    while True:
        try:
            previous_semester_cgpa=float(input("Enter previous semester cgpa:"))
            if math.isfinite(previous_semester_cgpa) and 0 <= previous_semester_cgpa <= 10:
                break
            else:
                print("CGPA must be between 0 and 10.")
        except ValueError:
            print("Enter a valid input.")    

    s={
        "Name": name,
        "Student ID": student_id,
        "Age": age,
        "Attendance Percentage": attendance_percentage,
        "Study Hours per Day": study_hours_per_day,
        "Previous Semester cgpa": previous_semester_cgpa
    }
    create_file(s)

    student.append(s)

def menu():
    print()
    print("======================================")
    print("    STUDENT PERFORMANCE ANALYZER")
    print("======================================")
    print()
    print("1. Add Student")
    print("2. View Student")
    print("3. Calculate Performance")
    print("4. Improvement Suggestions")
    print("5. Update data")
    print("6. Delete Student")
    print("7. Performance Summary")
    print("8. Exit")
    print()
    while True:
        try:
            x=int(input("Enter your choice:"))
            break
        except ValueError:
            print("Enter a valid integer.")
    return x
def extract():
    try:
        with open("1.txt","r" ) as f:
            while True:
                s={}
                s['Name']=(f.readline()).strip()
                if not s['Name']:
                    break 
                s['Student ID']=(f.readline()).strip()
                s['Age']=int((f.readline()).strip())
                s['Attendance Percentage']=float((f.readline()).strip())
                s['Study Hours per Day']=float((f.readline()).strip())
                s['Previous Semester cgpa']=float((f.readline()).strip())
                student.append(s)
    except FileNotFoundError:
        print("No previous records found.")
    except ValueError:
        print("1.txt is damaged. Please fix it before continuing.")
        raise SystemExit

def view_student():
    if not student:
        print("No student records found.")
        return
    for s in student:
        print(f"Name: {s['Name']}")
        print(f"Student ID: {s['Student ID']}")
        print(f"Age: {s['Age']}")
        print(f"Attendance Percentage: {s['Attendance Percentage']}")
        print(f"Study Hours per Day: {s['Study Hours per Day']}")
        print(f"Previous Semester cgpa: {s['Previous Semester cgpa']}")
        print()

def calculate_performance():
    if not student:
        print("No student data available.")
        return
    else:
        x=input("Enter student ID to calculate performance:").strip()
        for s in student:
            if s['Student ID']==x:
                print(s['Name'])
                if s['Previous Semester cgpa']>=9:
                    print("Academic Performance: Excellent")
                elif s['Previous Semester cgpa']>=8:
                    print("Academic Performance: Very Good")
                elif s['Previous Semester cgpa']>=7:
                    print("Academic Performance: Good")
                elif s['Previous Semester cgpa']>=6:
                    print("Academic Performance: Average")
                else:
                    print("Academic Performance: Poor")
                
                if s['Attendance Percentage']>=90:
                    print("Attendance Performance: Excellent")
                elif s['Attendance Percentage']>=70:
                    print("Attendance Performance: Satisfactory")
                else:
                    print("Attendance Performance: Low Attendance")
                
                if s['Study Hours per Day']>=5:
                    print("Study Performance: Very Good")
                elif s['Study Hours per Day']>=3:
                    print("Study Performance: Good")    
                elif s['Study Hours per Day']>=1:
                    print("Study Performance: Needs Improvement")
                else:
                    print("Study Performance: Very Low")
                break
        else:
            print("Student not found.")

def suggest_improvements():
    if not student:
        print("No student data available.")
        return
    else:
        x=input("Enter student ID to get improvement suggestions:").strip()
        for s in student:
            if s['Student ID']==x:
                test=False
                print(s['Name'])
                if s['Previous Semester cgpa']<7:
                    print("Improve academic performance")
                    test=True
                if s['Attendance Percentage']<75:
                    print("Attend classes regularly")
                    test=True
                if s['Study Hours per Day']<2:
                    print("Increase daily study hours")
                    test=True
                if not test:
                    print("No major improvements required. Keep up the good work!")
                    s['improvement_needed']=False
                else:
                    s['improvement_needed']=True
                break
        else:
            print("Student not found.")
def options():
    print("Student data:")
    print("1.Name")
    print("2.Age")
    print("3.Attendance Percentage")
    print("4.Study Hours per Day")
    print("5.Previous Semester cgpa")
    while True:
        try:
            y=int(input("Enter your choice:"))
            if y not in range(1,6):
                print("Invalid option")
            else:
                break
        except ValueError:
            print("Enter a valid integer.")
    return y

def save_all_students():
    with open("1.txt","w") as f:
        for s in student:
            f.write(s['Name']+"\n")
            f.write(s["Student ID"]+"\n")
            f.write(str(s["Age"])+"\n")
            f.write(str(s["Attendance Percentage"])+"\n")
            f.write(str(s["Study Hours per Day"])+"\n")
            f.write(str(s["Previous Semester cgpa"])+"\n")

def update():
    x=input("Enter the ID of the student you want to update:").strip()
    for s in student:
        if s['Student ID']==x:
            print("Student found")
            y=options()
            match y:
                case 1:
                    while True:
                        z=input("Enter student name:").strip()
                        if z.replace(" ", "").isalpha():
                            s['Name']=z
                            break
                        else:
                            print("Enter a valid name.")
                case 2:
                    while True:
                        try:
                            z=int(input("Enter age:"))
                            if 0 < z <= 100:
                                s['Age']=z
                                break
                            else:
                                print("Age must be between 1 and 100.")
                        except ValueError:
                            print("Enter a valid integer.")
                case 3:
                    while True:
                        try:
                            z=float(input("Enter attendance percentage:"))
                            if math.isfinite(z) and 0 <= z <= 100:
                                s['Attendance Percentage']=z
                                break
                            else:
                                print("Attendance must be between 0 and 100.")
                        except ValueError:
                            print("Enter a valid input.")
                case 4:
                    while True:
                        try:
                            z=float(input("Enter study hours per day:"))
                            if math.isfinite(z) and 0 <= z <= 24:
                                s['Study Hours per Day']=z
                                break
                            else:
                                print("Study hours must be between 0 and 24.")
                        except ValueError:
                            print("Enter a valid input.")
                case 5:
                    while True:
                        try:
                            z=float(input("Enter previous semester cgpa:"))
                            if math.isfinite(z) and 0 <= z <= 10:
                                s['Previous Semester cgpa']=z
                                break
                            else:
                                print("CGPA must be between 0 and 10.")
                        except ValueError:
                            print("Enter a valid input.")
            save_all_students()
            print("Student details updated successfully.")
            break
    else:
        print("Student not found.")

def delete_student():
    if not student:
        print("No student records found.")
        return

    x=input("Enter the Student ID:").strip()

    for s in student:
        if s['Student ID']==x:
            print("Name:", s['Name'])
            print("Student ID:", s['Student ID'])
            confirm=input("Are you sure you want to delete this student? (y/n):").strip().lower()
            if confirm=="y":
                student.remove(s)
                save_all_students()
                print("Student deleted successfully.")
            elif confirm=="n":
                print("Deletion cancelled.")
            break
    else:
        print("Student not found.")

def performance_summary():
    if not student:
        print("No student records found.")
        return

    print("\n===== PERFORMANCE SUMMARY =====")
    total_students=len(student)
    average_cgpa=sum(s["Previous Semester cgpa"] for s in student)/total_students
    average_attendance=sum(s["Attendance Percentage"] for s in student)/total_students
    highest=max(student, key=lambda s: s["Previous Semester cgpa"])
    lowest=min(student, key=lambda s: s["Previous Semester cgpa"])

    print("Total number of students:", total_students)
    print("Average CGPA: {:.2f}".format(average_cgpa))
    print("Highest CGPA:", highest["Previous Semester cgpa"])
    print("Name:", highest['Name'])
    print("Student ID:", highest["Student ID"])
    print("Lowest CGPA:", lowest["Previous Semester cgpa"])
    print("Name:", lowest['Name'])
    print("Student ID:", lowest["Student ID"])
    print("Average Attendance Percentage: {:.2f}".format(average_attendance))
  
student=[]
extract()
while 1:
    
    x=menu()
    if x==1:
        add_student()
    elif x==2:
        view_student()
    elif x==3:
        calculate_performance()
    elif x==4:
        suggest_improvements()
    elif x==5:
        update()
    elif x==6:
        delete_student()
    elif x==7:
        performance_summary()
    elif x==8:
        break 
    else:
        print("Invalid choice. Please try again.")
