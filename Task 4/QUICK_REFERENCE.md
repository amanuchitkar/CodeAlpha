# ⚡ Quick Reference - Job Board Platform

## 🚀 Quick Start

### First Time Setup
```powershell
cd "c:\Users\aman_\OneDrive\Documents\My Code\CodeAlpha\Task 4"
.\setup.bat
```

### Daily Usage
```powershell
.\run.bat
```

---

## 📋 Essential Commands

### 1️⃣ Setup (First Time Only)
```powershell
# Navigate to project
cd "c:\Users\aman_\OneDrive\Documents\My Code\CodeAlpha\Task 4"

# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\activate.bat

# Install dependencies
pip install -r requirements.txt

# Create environment file
copy .env.example .env

# Go to Django project
cd job_board

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser
```

### 2️⃣ Run Server
```powershell
# Make sure you're in Task 4 directory
cd "c:\Users\aman_\OneDrive\Documents\My Code\CodeAlpha\Task 4"

# Activate virtual environment
.\venv\Scripts\activate.bat

# Go to project directory
cd job_board

# Start server
python manage.py runserver
```

### 3️⃣ Access the Platform
- **Admin Panel**: http://localhost:8000/admin/
- **API Docs**: http://localhost:8000/swagger/
- **API Root**: http://localhost:8000/api/

---

## 🔑 Admin Panel

**URL**: http://localhost:8000/admin/

**First Time Login**:
1. Create superuser: `python manage.py createsuperuser`
2. Enter username, email, password
3. Login at /admin/

**Features**:
- Manage all employers, jobs, candidates, applications
- View statistics
- Bulk actions
- Advanced filtering

---

## 📡 Quick API Tests

### Create Employer
```powershell
# Using Invoke-WebRequest (PowerShell)
$body = @{
    username = "employer1"
    password = "SecurePass123"
    email = "employer@example.com"
    company_name = "Tech Corp"
    contact_email = "contact@techcorp.com"
    industry = "IT"
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://localhost:8000/api/employers/" `
    -Method POST `
    -Body $body `
    -ContentType "application/json"
```

### Create Candidate
```powershell
$body = @{
    username = "candidate1"
    password = "SecurePass123"
    email = "candidate@example.com"
    full_name = "John Doe"
    phone = "+1234567890"
    skills = "Python, Django"
    experience_years = 3
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://localhost:8000/api/candidates/" `
    -Method POST `
    -Body $body `
    -ContentType "application/json"
```

### Get All Jobs
```powershell
Invoke-WebRequest -Uri "http://localhost:8000/api/jobs/" -Method GET
```

---

## 🛠️ Useful Django Commands

### Database
```powershell
# Make migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Show migrations status
python manage.py showmigrations

# Reset database (delete db.sqlite3 first)
python manage.py migrate
```

### User Management
```powershell
# Create superuser
python manage.py createsuperuser

# Change user password
python manage.py changepassword <username>
```

### Development
```powershell
# Run server
python manage.py runserver

# Run on different port
python manage.py runserver 8080

# Run tests
python manage.py test

# Django shell
python manage.py shell
```

### Static Files
```powershell
# Collect static files
python manage.py collectstatic
```

---

## 📁 Important Files

| File | Purpose |
|------|---------|
| `setup.bat` | Automated first-time setup |
| `run.bat` | Quick server start |
| `.env` | Environment configuration |
| `requirements.txt` | Python dependencies |
| `job_board/manage.py` | Django management |
| `job_board/job_board/settings.py` | Django settings |

---

## 🔍 Common Issues & Solutions

### Issue: Port already in use
```powershell
# Use different port
python manage.py runserver 8080
```

### Issue: Virtual environment won't activate
```powershell
# PowerShell execution policy
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Issue: Database locked
```powershell
# Stop server (Ctrl+C)
# Delete db.sqlite3
# Run migrations again
python manage.py migrate
```

### Issue: Missing dependencies
```powershell
pip install -r requirements.txt
```

---

## 📊 API Endpoints Cheat Sheet

### Employers
- `GET /api/employers/` - List
- `POST /api/employers/` - Create
- `GET /api/employers/{id}/` - Detail
- `GET /api/employers/me/` - My profile

### Jobs
- `GET /api/jobs/` - List
- `POST /api/jobs/` - Create
- `GET /api/jobs/search/?q=python` - Search
- `GET /api/jobs/{id}/` - Detail

### Candidates
- `GET /api/candidates/` - List
- `POST /api/candidates/` - Create
- `POST /api/candidates/{id}/upload_resume/` - Upload resume
- `GET /api/candidates/me/` - My profile

### Applications
- `GET /api/applications/` - List
- `POST /api/applications/` - Apply
- `GET /api/applications/my_applications/` - My applications
- `GET /api/applications/statistics/` - Stats

---

## 🎯 Workflow Examples

### Employer Posts a Job
1. Create employer account: `POST /api/employers/`
2. Login to get employer profile
3. Create job: `POST /api/jobs/`
4. View applications: `GET /api/jobs/{id}/applications/`

### Candidate Applies for Job
1. Create candidate account: `POST /api/candidates/`
2. Upload resume: `POST /api/candidates/{id}/upload_resume/`
3. Browse jobs: `GET /api/jobs/`
4. Apply: `POST /api/applications/`
5. Track status: `GET /api/applications/my_applications/`

---

## 💡 Tips

1. **Use Swagger** for interactive API testing: http://localhost:8000/swagger/
2. **Use Admin Panel** for quick data management
3. **Check MANUAL_COMMANDS.md** for detailed steps
4. **Read PROJECT_SUMMARY.md** for complete overview
5. **Open API_GUIDE.html** in browser for API reference

---

## 🎓 Documentation Files

- `README.md` - Complete documentation
- `PROJECT_SUMMARY.md` - Project overview
- `MANUAL_COMMANDS.md` - Detailed Windows commands
- `API_GUIDE.html` - API reference (open in browser)
- `QUICK_REFERENCE.md` - This file

---

**Happy Coding! 🚀**
