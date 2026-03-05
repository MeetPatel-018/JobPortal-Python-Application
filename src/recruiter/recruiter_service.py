from src.database.db_connection import db

def recruiter_login():
    Email = 'meet@gmail.com'
    Password = '12345678'

    email = input("Enter your email : ")

    if email == Email:
        while True:
            password = input("Enter your password : ")
            if password == Password:
                return True
            else:
                print("Enter a valid password")
    else:
        print("Enter a valid email")
    return False

def view_company():
    query = "SELECT * FROM company"
    try:
        cursor = db.get_cursor()
        cursor.execute(query)
        data = cursor.fetchall()

        if data:
            for i in data:
                print(f"ID: {i[0]}, Company: {i[1]}, Post: {i[2]}, Location: {i[3]}, Salary: {i[4]}")
    except Exception as e:
        print(f"Error: {e}")

def add_job_opening():
    try :
        company_name = input("Enter company name: ")
        post = input("Enter job post: ")
        location = input("Enter job location: ")
        salary = float(input("Enter job salary: "))

        query = "INSERT INTO company (c_name, post, location, salary) VALUES (%s, %s, %s, %s)"

        cursor = db.get_cursor()
        cursor.execute(query, (company_name, post, location, salary))
        db.commit()
        print("Job opening added successfully")
    except ValueError as e :
        print("Error : ",e)
    except Exception as e:
        print(f"Error: {e}")

def update_job_opening():
    query = "SELECT * FROM company"
    try:
        cursor = db.get_cursor()
        cursor.execute(query)
        data = cursor.fetchall()
        if data:
            for i in data:
                print(f"ID: {i[0]}, Company: {i[1]}, Post: {i[2]}, Location: {i[3]}, Salary: {i[4]}")
            company_id = int(input("Enter the Job ID to update: "))
            new_post = input("Enter the new job post: ")
            new_salary = float(input("Enter the new job salary: "))

            query = "UPDATE company SET post = %s, salary = %s WHERE C_id = %s"

            cursor = db.get_cursor()
            cursor.execute(query, (new_post, new_salary, company_id))
            db.commit()
            if cursor.rowcount > 0:
                print("Job opening updated successfully")
            else:
                print("Company ID not found")
        else :
            print('Table Data does not Exists')
    except Exception as e:
            print(f"Error: {e}")

def delete_job_opening():
    try:
        query='select  * from company'
        cursor = db.get_cursor()
        cursor.execute(query)
        data = cursor.fetchall()

        if data:
            for i in data:
                print(f"ID: {i[0]}, Company: {i[1]}, Post: {i[2]}, Location: {i[3]}, Salary: {i[4]}")
            company_id = int(input("Enter the job ID to delete: "))
            query = "DELETE FROM company WHERE C_id = %s"
            cursor = db.get_cursor()
            cursor.execute(query, (company_id,))
            db.commit()
            if cursor.rowcount > 0:
                print("Job opening deleted successfully")
            else:
                print("Company ID not found")
        else :
            print('Table Data does not Exists')
    except Exception as e:
        print(f"Error: {e}")

def view_application():
    query = "SELECT * FROM applications"
    try:
        cursor = db.get_cursor()
        cursor.execute(query)
        data = cursor.fetchall()
        if data:
            for i in data:
                print(f"A_ID: {i[0]}, Company_Id: {i[1]}, Company_Name: {i[2]}, seekar_mail: {i[3]},Date: {i[4]}")
        else :
            print('Table Data does not Exists')
    except Exception as e:
        print(f"Error: {e}")

def recruiter_menu():
    while True:
        try :
            print("\nRecruiter Menu:")
            print("1. View Company Details")
            print("2. Add Job Opening")
            print("3. Update Job Opening")
            print("4. Delete Job Opening")
            print("5. View Applications")
            print("6. Exit")
            choice = int(input("Enter your choice: "))
            if choice == 1:
                view_company()
            elif choice == 2:
                add_job_opening()
            elif choice == 3:
                update_job_opening()
            elif choice == 4:
                delete_job_opening()
            elif choice == 5:
                view_application()
            elif choice == 6:
                break
            else:
                print("Enter a valid input")
        except ValueError as e :
            print("Error : ",e)
