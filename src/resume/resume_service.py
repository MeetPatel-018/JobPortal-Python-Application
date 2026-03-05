from src.database.db_connection import db

def create_resume(email, user_dict):
    l = []
    query = "SELECT * FROM resume"

    try:
        cursor = db.get_cursor()
        cursor.execute(query)
        data = cursor.fetchall()
        for i in data:
            l.append(i[1])
        if email in l:
            print("\nResume Already Created")
        else:
            age = int(input("Enter your age: "))
            degree = input("Enter your degree: ")

            query = "INSERT INTO resume (name,email,mobile_no, age,degree) VALUES (%s,%s, %s, %s, %s)"

            cursor = db.get_cursor()
            cursor.execute(query, (user_dict['name'], email, user_dict['mobile'], age, degree))
            db.commit()
            print("Resume created successfully")

    except Exception as e:
        print(f"Error: {e}")
