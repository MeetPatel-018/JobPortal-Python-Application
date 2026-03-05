# Job Portal Python Application

A professional console-based Job Portal system built with Python and MySQL, designed to connect recruiters with job seekers efficiently.

## 📋 Features

### For Recruiters
- **Secure Login**: Authentication system for recruiters
- **Job Management**: Add, update, and delete job postings
- **Company Details**: View and manage company information
- **Application Tracking**: Monitor job applications from candidates

### For Job Seekers
- **Account Management**: Create and login to personal accounts
- **Resume Building**: Create and manage professional resumes
- **Job Search**: Search jobs by location, post, or view all available positions
- **Job Applications**: Apply for multiple job positions with ease

## 🛠️ Technologies Used

- **Backend**: Python 3.x
- **Database**: MySQL
- **Database Management**: XAMPP (phpMyAdmin)
- **Architecture**: Modular, service-oriented design

## 📁 Project Structure

```
JobPortalPython/
│
├── src/
│   ├── main.py                     # Main entry point with user type selection
│   ├── recruiter/
│   │     └── recruiter_service.py  # Recruiter-specific functionality
│   ├── jobseeker/
│   │     └── jobseeker_service.py # Job seeker functionality
│   ├── resume/
│   │     └── resume_service.py    # Resume management
│   └── database/
│         └── db_connection.py     # Database connection handling
│
├── database_sql/
│     └── project_database.sql      # Complete database setup script
│
└── README.md                       # This documentation file
```

## 🚀 Setup Instructions

### Prerequisites

1. **Python 3.x** installed on your system
2. **XAMPP** installed (for Apache and MySQL)
3. **MySQL Connector** for Python

### Step 1: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 2: Set Up Environment

1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Update the `.env` file with your database credentials if different from defaults

### Step 3: Start XAMPP

1. Open XAMPP Control Panel
2. Start **Apache** and **MySQL** services
3. Verify both services are running (green indicator)

### Step 4: Import Database

1. Open your web browser
2. Navigate to `http://localhost/phpmyadmin`
3. Click on **Import** tab
4. Choose the `database_sql/project_database.sql` file
5. Click **Go** to import the database

### Step 5: Configure Database Credentials

The database connection is configured in `src/database/db_connection.py` and reads from `.env` file:

```python
# Default values from .env
host='localhost',
database='job_portal',
user='root',
password=''  # Default XAMPP password is empty
```

If you have different MySQL credentials, update the `.env` file accordingly.

### Step 6: Run the Application

Navigate to the project directory and run:

```bash
cd JobPortalPython/src
python main.py
```

## 📊 Database Schema

### Tables Overview

1. **user**: Stores job seeker accounts
   - `id`, `name`, `email`, `password`, `mobile_no`

2. **company**: Stores job postings
   - `C_id`, `c_name`, `post`, `location`, `salary`

3. **resume**: Stores job seeker resumes
   - `R_id`, `name`, `email`, `mobile_no`, `age`, `degree`

4. **applications**: Tracks job applications
   - `A_id`, `c_id`, `c_name`, `seeker_email`, `application_date`, `status`

### Database Features

- **Foreign Keys**: Ensures data integrity
- **Indexes**: Optimized for performance
- **Stored Procedures**: For efficient data retrieval
- **Triggers**: For automated data validation
- **Views**: For simplified complex queries

## 🔄 Project Workflow

### Recruiter Workflow
1. Login with recruiter credentials
2. Access recruiter menu
3. View company details
4. Add/update/delete job postings
5. View applications from job seekers

### Job Seeker Workflow
1. Create account or login
2. Build professional resume
3. Search for jobs (by location/post)
4. Apply for desired positions
5. Track application status

## 🎯 Default Credentials

Default credentials are provided in `.env.example` file. Copy it to `.env` and use for testing.

### Recruiter Login
- **Email**: See `.env` file
- **Password**: See `.env` file

### Sample Job Seekers (for testing)
- **john.doe@email.com** / `password123`
- **jane.smith@email.com** / `password456`
- **mike.johnson@email.com** / `password789`

## 📝 Usage Examples

### Adding a New Job Posting (Recruiter)
```
1. Login as Recruiter
2. Select "Add Job Opening"
3. Enter:
   - Company Name: Tech Solutions Inc.
   - Job Post: Software Developer
   - Location: New York
   - Salary: 75000
```

### Creating Resume (Job Seeker)
```
1. Login as Job Seeker
2. Select "Create Resume"
3. Enter:
   - Age: 28
   - Degree: Bachelor of Computer Science
```

### Searching Jobs (Job Seeker)
```
1. Login as Job Seeker
2. Select "View Jobs"
3. Choose search option:
   - 1: Search by Location
   - 2: Search by Post
   - 3: View All Jobs
```

## 🐛 Troubleshooting

### Common Issues

1. **Database Connection Error**
   - Ensure XAMPP MySQL service is running
   - Verify database credentials in `db_connection.py`
   - Check if `job_portal` database exists

2. **Import Error**
   - Install required libraries: `pip install mysql-connector-python`
   - Verify Python path and project structure

3. **Module Import Issues**
   - Ensure you're running from `src/` directory
   - Check all Python files are in correct folders

### Getting Help

1. Check XAMPP services status
2. Verify database import was successful
3. Review error messages in console
4. Ensure all dependencies are installed

## 🔧 Development Notes

### Code Architecture
- **Modular Design**: Separated concerns into different modules
- **Service Layer**: Business logic isolated in service files
- **Database Layer**: Centralized database connection handling
- **Main Controller**: Entry point with user type selection

### Best Practices
- Error handling with try-catch blocks
- Input validation for user data
- Secure password handling
- Database connection management

## 📈 Future Enhancements

- [ ] Web-based interface
- [ ] Email notifications
- [ ] Advanced search filters
- [ ] Application status tracking
- [ ] Company profiles
- [ ] Skill-based matching
- [ ] Interview scheduling

## 📄 License

This project is open-source and available under the MIT License.

## 👥 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📞 Support

For any questions or issues, please:
- Check the troubleshooting section
- Review the database setup
- Verify all prerequisites are met

---

**Happy Job Hunting!** 🎉
