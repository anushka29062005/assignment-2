#Name:- Anushka Gupta
#Enrollment:- 0103CS231074
#Batch:- 6(MTF)
#Batch time:- 12:10 pm - 1:50 pm
import webbrowser
logged_user = ''
logged=False

def register():
    global logged_user
    name = input("Enter your name: ")
    course = input("Enter your course: ")
    branch = input("Enter your branch: ")
    sem = input("Enter you semester: ")
    enroll = (input("Enter your enrollment number: "))
    password = input("Set a password: ")
    logged_user = {
        "name": name,
        "course": course,
        "branch":branch,
        "sem":sem,
        "enroll": enroll,
        "password": password
    }
    pass

def login():
    global logged_user, logged
    name = input("Enter your name: ")
    password = (input("Enter your password: "))
    if name==logged_user["name"] and password==logged_user["password"]:
        logged=True
        if logged:
            print("Logged in!")
    else:
        print("Invalid Login")
    pass

def show_profile():
    global logged_user, logged
    if logged:
        for key, value in logged_user.items():
            if key==logged_user["password"]:
                pass
            print(str(key)+" : "+str(value))
    else:
        print("Log in for details")
    pass

def update_profile():
    global logged_user, logged
    if logged:
        update=input('''
        1. Name
        2. Course
        3. Branch
        4. Semester
        5. Enrollment_number
        6. Password
        ''')
        if update=="Name":
            new_name=input("Enter the name: ")
            logged_user["name"]=new_name
        elif update=="Course":
            new_course=input("Enter the course: ")
            logged_user["course"]=new_course
        elif update=="Branch":
            new_branch=input("Enter your branch: ")
            logged_user["branch"]=new_branch
        elif update=="Semester":
            new_sem=input("Enter your semester: ")
            logged_user["sem"]=new_sem
        elif update=="Enrollment_number":
            new_enroll=input("Enter your enrollment: ")
            logged_user["enroll"]=new_enroll
        elif update=="Password":
            prev=input("Enter current password: ")
            if prev==logged_user["password"]:
                new_password=input("Set new password: ")
                logged_user["password"]=new_password
            else:
                print("Incorrect password")
        else:
            print("Invalid context")
    else:
        print("Not logged in")
    pass

def logout():
    global logged
    logged=False
    print("Logged out")
    pass

def terminate():
    exit()

def main():
    print("Welcome in LNCT")
    while True:
        response = input('''
        Choose option:
        1. Registration
        2. Login
        3. Profile
        4. Update profile
        5. Logout
        6. Exit

            select option 1/2/3/4/5/6/7: ''')

        if response == '1':
            register()
        elif response == '2':
            login()
        elif response == '3':
            show_profile()
        elif response == '4':
            update_profile()
        elif response == '5':
            logout()
        elif response == '6':
            terminate()
        else:
            print("Invalid Choice, Please select correct option")
            main()

main()