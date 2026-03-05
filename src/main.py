from src.recruiter.recruiter_service import recruiter_login, recruiter_menu
from src.jobseeker.jobseeker_service import job_seeker

def main_menu():
    while True:
        try:
            print("\nAre you:")
            print("1. Recruiter")
            print("2. Job Seeker")
            print("3. Exit")
            choice = int(input("Enter your choice: "))

            if choice == 1:
                if recruiter_login():
                    recruiter_menu()
            elif choice == 2:
                job_seeker()
            elif choice == 3:
                print("Thank you")
                break
            else:
                print("Enter a valid input")

        except ValueError as e:
            print("Error: ", e)

if __name__ == "__main__":
    main_menu()
