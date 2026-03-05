from src.database.db_connection import db
from src.resume.resume_service import create_resume

def create_account_user():
    try :
        name = input("Enter your name: ")
        email = input("Enter your email: ")
        while True:
            password = input("Set your password: ")
            if len(password) >= 8:
                break
            else:
                print("Password must be at least 8 characters long")
        flag = True
        mobile = 0
        while flag:
            mobile = input("Enter your mobile number: ")

            if len(mobile) == 10 and mobile[0] != '0':
                is_valid = True
                for char in mobile:
                    if  char.isalpha():
                        is_valid = False
                        print("\n----------------------------------------------------")
                        print("\nPlease Enter a Valid Number. Don't Write Alphabets.")
                        print("\nRe-Enter Your Mobile Number:")
                        break

                if is_valid:
                    flag = False
            else:
                print("\n----------------------------------------------------")
                print("\nPlease Enter a 10-Digit Number That Does Not Start With 0.")
                print("\nRe-Enter Your Mobile Number:")

        query = "INSERT INTO user (name, email, password,mobile_no) VALUES (%s, %s, %s,%s)"
        cursor = db.get_cursor()
        cursor.execute(query, (name, email, password, mobile))
        db.commit()
        print("Account created successfully")


    except ValueError as e :
        print("Error : ",e)

def login_user(email):
    query = "SELECT * FROM user where email=%s"

    try:
        cursor = db.get_cursor()
        cursor.execute(query, (email,))
        data = cursor.fetchall()
        d = {}
        for i in data:
            d['email'] = i[2]
            d['password'] = i[3]
            d['name'] = i[1]
            d['mobile']=i[4]
        if email in d.values():
            while True:
                password = input("Enter your password: ")
                if d['password'] == password:
                    print("\nLogin Successful")
                    return d
                else:
                    print("\nIncorrect Password")
        else:
            print("\nEmail Does Not Exist")
    except ValueError as e :
        print("Error : ",e)
    except Exception as e:
        print(f"Error: {e}")

    return False

def view_jobs():
    try:
        print("\nSearch Jobs:")
        print("1. Search by Location")
        print("2. Search by Post")
        print("3. View All Jobs")
        choice = int(input("Enter your choice: "))

        if choice == 1:
            location = input("Enter location: ")
            query = "SELECT * FROM company WHERE location = %s"
            p = (location,)
        elif choice == 2:
            post = input("Enter post: ")
            query = "SELECT * FROM company WHERE post = %s"
            p = (post,)
        else:
            query = "SELECT * FROM company"
            p = ()

        cursor = db.get_cursor()
        cursor.execute(query, p)
        data = cursor.fetchall()
        if data:
            for i in data:
                print(f"ID: {i[0]}, Company: {i[1]}, Post: {i[2]}, Location: {i[3]}, Salary: {i[4]}")
        else:
            print("No job Available")

    except ValueError as e :
        print("Error : ",e)
    except Exception as e:
        print(f"Error: {e}")

def ApplyForJob(email):
    query = "SELECT * FROM company"
    try:
        cursor = db.get_cursor()
        cursor.execute(query)
        data = cursor.fetchall()
        d={}
        if data:
            for i in data:
                print(f"ID: {i[0]}, Company: {i[1]}, Post: {i[2]}, Location: {i[3]}, Salary: {i[4]}")
                d[i[0]]=i[1]

            c_id = int(input("Enter Company  Id: "))
            query = "INSERT INTO applications( c_id, c_name, seeker_email, application_date) VALUES (%s,%s,%s,CURRENT_DATE)"
            cursor = db.get_cursor()
            cursor.execute(query, (c_id, d[c_id], email))
            db.commit()
            print("Application Send Successfully")
        else :
            print('Table Data does not Exists')
    except Exception as e:
        print(f"Error: {e}")

def job_seeker_menu(email, user_dict):
    while True:
        try :
            print("\nJob Seeker Menu:")
            print("1. Create Resume")
            print("2. View Jobs")
            print("3. Apply For Job")
            print("4. Exit")
            choice = int(input("Enter your choice: "))

            if choice == 1:
                create_resume(email, user_dict)
            elif choice == 2:
                view_jobs()
            elif choice == 3:
                ApplyForJob(email)
            elif choice == 4:
                break
            else:
                print("Enter a valid input")

        except ValueError as e :
            print("Error : ",e)

def job_seeker():
    while True:
        try :
            print("\n1. Create Account")
            print("2. Login")
            print("3. Exit")
            choice = int(input("Enter your choice: "))

            if choice == 1:
                create_account_user()
            elif choice == 2:
                email = input("Enter your email: ")
                user_dict = login_user(email)
                if user_dict:
                    job_seeker_menu(email, user_dict)
            elif choice == 3:
                break
            else:
                print("Enter a valid input")
        except ValueError as e :
            print("Error : ",e)
