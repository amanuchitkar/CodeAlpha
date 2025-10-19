# Job Board Platform - Manual Setup Commands

This guide provides step-by-step commands to set up and run the Job Board Platform manually on Windows.

## Prerequisites
- Python 3.8 or higher installed
- pip installed
- Git (optional)

## Step-by-Step Setup Commands

### 1. Navigate to the Project Directory
```powershell
cd "c:\Users\aman_\OneDrive\Documents\My Code\CodeAlpha\Task 4"
```

### 2. Create Virtual Environment
```powershell
python -m venv venv
```

### 3. Activate Virtual Environment
```powershell
.\venv\Scripts\activate.bat
```
Or in PowerShell:
```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Upgrade pip (Optional but Recommended)
```powershell
python -m pip install --upgrade pip
```

### 5. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 6. Create Environment File
```powershell
copy .env.example .env
```

### 7. Navigate to Django Project Directory
```powershell
cd job_board
```

### 8. Create Database Migrations
```powershell
python manage.py makemigrations employers
python manage.py makemigrations jobs
python manage.py makemigrations candidates
python manage.py makemigrations applications
```

### 9. Apply Migrations
```powershell
python manage.py migrate
```

### 10. Create Superuser (Admin Account)
```powershell
python manage.py createsuperuser
```
Follow the prompts to create an admin account:
- Username: admin (or your choice)
- Email: your-email@example.com
- Password: (enter a secure password)

### 11. Create Media Directory (for file uploads)
```powershell
mkdir media
mkdir media\resumes
mkdir media\employer_logos
```

### 12. Collect Static Files (Optional for development)
```powershell
python manage.py collectstatic --noinput
```

### 13. Run Development Server
```powershell
python manage.py runserver
```

The server will start at: http://127.0.0.1:8000/

## Accessing the Application

### API Endpoints
- **API Root**: http://localhost:8000/api/
- **Employers API**: http://localhost:8000/api/employers/
- **Jobs API**: http://localhost:8000/api/jobs/
- **Candidates API**: http://localhost:8000/api/candidates/
- **Applications API**: http://localhost:8000/api/applications/

### Admin Panel
- **URL**: http://localhost:8000/admin/
- **Login**: Use the superuser credentials you created in step 10

### API Documentation
- **Swagger UI**: http://localhost:8000/swagger/
- **ReDoc**: http://localhost:8000/redoc/

## Testing the API

### Using cURL (Windows PowerShell)

#### 1. Create an Employer Profile
```powershell
$body = @{
    username = "employer1"
    password = "SecurePass123"
    email = "employer@example.com"
    company_name = "Tech Corp"
    description = "Leading tech company"
    industry = "IT"
    contact_email = "contact@techcorp.com"
    city = "New York"
    country = "USA"
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://localhost:8000/api/employers/" -Method POST -Body $body -ContentType "application/json"
```

#### 2. Create a Candidate Profile
```powershell
$body = @{
    username = "candidate1"
    password = "SecurePass123"
    email = "candidate@example.com"
    full_name = "John Doe"
    phone = "+1234567890"
    skills = "Python, Django, REST API"
    experience_years = 3
    city = "San Francisco"
    country = "USA"
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://localhost:8000/api/candidates/" -Method POST -Body $body -ContentType "application/json"
```

#### 3. Get All Jobs
```powershell
Invoke-WebRequest -Uri "http://localhost:8000/api/jobs/" -Method GET
```

## Additional Useful Commands

### Create Sample Data (Django Shell)
```powershell
python manage.py shell
```
Then in the shell:
```python
from django.contrib.auth.models import User
from employers.models import Employer
from jobs.models import Job

# Create employer user
user = User.objects.create_user('employer1', 'employer@test.com', 'pass123')
employer = Employer.objects.create(
    user=user,
    company_name='Test Company',
    contact_email='contact@test.com',
    industry='IT'
)

# Create job
job = Job.objects.create(
    employer=employer,
    title='Python Developer',
    description='We are looking for a Python developer',
    requirements='3+ years Python experience',
    responsibilities='Develop web applications',
    job_type='FT',
    experience_level='MID',
    location='New York, NY',
    city='New York',
    country='USA'
)

print("Sample data created!")
exit()
```

### Run Tests
```powershell
python manage.py test
```

### Check for Migrations
```powershell
python manage.py showmigrations
```

### Create a New Migration
```powershell
python manage.py makemigrations
```

### Open Django Shell
```powershell
python manage.py shell
```

### Flush Database (Clear all data)
```powershell
python manage.py flush
```

### Run Specific App Tests
```powershell
python manage.py test employers
python manage.py test jobs
python manage.py test candidates
python manage.py test applications
```

## Troubleshooting

### If virtual environment activation fails:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### If port 8000 is already in use:
```powershell
python manage.py runserver 8080
```

### Reset Database:
```powershell
# Delete db.sqlite3 file
Remove-Item db.sqlite3
# Run migrations again
python manage.py migrate
python manage.py createsuperuser
```

### View Django Version:
```powershell
python -m django --version
```

### List Installed Packages:
```powershell
pip list
```

## Stopping the Server
Press `Ctrl + C` in the terminal where the server is running

## Deactivating Virtual Environment
```powershell
deactivate
```

## Quick Start (After Initial Setup)
```powershell
cd "c:\Users\aman_\OneDrive\Documents\My Code\CodeAlpha\Task 4"
.\venv\Scripts\activate.bat
cd job_board
python manage.py runserver
```

Or simply run:
```powershell
.\run.bat
```
