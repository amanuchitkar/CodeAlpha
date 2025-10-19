# Job Board Platform

A professional Django-based job board platform with comprehensive features for employers, candidates, and job applications.

## Features

### For Employers
- Create and manage company profiles
- Post job listings with detailed requirements
- View and manage job applications
- Track application status
- Receive notifications for new applications

### For Candidates
- Create professional profiles
- Upload and manage resumes
- Search and filter job listings
- Apply for jobs
- Track application status

### Admin Features
- Comprehensive admin panel
- Application statistics and reporting
- User management
- Content moderation

## Tech Stack

- **Backend**: Django 4.2.7
- **Database**: SQLite3
- **API**: Django REST Framework
- **Authentication**: JWT (Simple JWT)
- **Documentation**: drf-yasg (Swagger/OpenAPI)
- **File Handling**: Pillow for image processing

## Installation

### Prerequisites
- Python 3.8 or higher
- pip

### Setup Instructions

1. **Clone or download the project**

2. **Run the setup script**
   ```bash
   setup.bat
   ```
   This will:
   - Create a virtual environment
   - Install all dependencies
   - Create .env file
   - Run database migrations
   - Prompt you to create a superuser

3. **Configure environment variables**
   - Update the `.env` file with your settings if needed

4. **Start the server**
   ```bash
   run.bat
   ```

5. **Access the application**
   - API: http://localhost:8000/api/
   - Admin Panel: http://localhost:8000/admin/
   - API Documentation: http://localhost:8000/swagger/

## Manual Setup (Alternative)

If you prefer to run commands manually:

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate.bat

# Install dependencies
pip install -r requirements.txt

# Copy environment file
copy .env.example .env

# Navigate to project directory
cd job_board

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Start server
python manage.py runserver
```

## API Endpoints

### Authentication
- `POST /api/auth/register/` - Register new user
- `POST /api/auth/login/` - Login user
- `POST /api/auth/token/refresh/` - Refresh JWT token

### Employers
- `GET /api/employers/` - List all employers
- `POST /api/employers/` - Create employer profile
- `GET /api/employers/{id}/` - Get employer details
- `PUT /api/employers/{id}/` - Update employer profile
- `DELETE /api/employers/{id}/` - Delete employer profile

### Jobs
- `GET /api/jobs/` - List all jobs (with filters)
- `POST /api/jobs/` - Create job listing
- `GET /api/jobs/{id}/` - Get job details
- `PUT /api/jobs/{id}/` - Update job listing
- `DELETE /api/jobs/{id}/` - Delete job listing
- `GET /api/jobs/search/` - Search jobs with filters

### Candidates
- `GET /api/candidates/` - List all candidates
- `POST /api/candidates/` - Create candidate profile
- `GET /api/candidates/{id}/` - Get candidate details
- `PUT /api/candidates/{id}/` - Update candidate profile
- `DELETE /api/candidates/{id}/` - Delete candidate profile
- `POST /api/candidates/{id}/upload-resume/` - Upload resume

### Applications
- `GET /api/applications/` - List all applications
- `POST /api/applications/` - Submit job application
- `GET /api/applications/{id}/` - Get application details
- `PUT /api/applications/{id}/` - Update application status
- `DELETE /api/applications/{id}/` - Withdraw application
- `GET /api/applications/my-applications/` - Get user's applications
- `GET /api/applications/statistics/` - Get application statistics

## Database Models

### User (Extended Django User)
- Email, username, password
- User type (employer/candidate)

### Employer
- Company name, description
- Industry, website
- Contact information
- Logo

### Job Listing
- Title, description
- Requirements, responsibilities
- Salary range
- Location, job type
- Experience level
- Posted date, deadline

### Candidate
- Full name, email, phone
- Skills, experience
- Education
- Resume file
- Portfolio links

### Application
- Job reference
- Candidate reference
- Cover letter
- Application date
- Status (pending/reviewed/shortlisted/rejected/accepted)
- Employer notes

## Project Structure

```
Task 4/
├── job_board/              # Django project root
│   ├── manage.py          # Django management script
│   ├── job_board/         # Main project settings
│   ├── jobs/              # Jobs app
│   ├── employers/         # Employers app
│   ├── candidates/        # Candidates app
│   ├── applications/      # Applications app
│   ├── media/             # Uploaded files
│   ├── static/            # Static files
│   └── templates/         # HTML templates
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── .env                  # Environment variables (created on setup)
├── setup.bat             # Setup script
├── run.bat               # Run server script
└── README.md             # This file
```

## Development

### Running Tests
```bash
cd job_board
python manage.py test
```

### Creating Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Accessing Django Shell
```bash
python manage.py shell
```

## Contributing

This is a CodeAlpha internship project.

## License

MIT License
