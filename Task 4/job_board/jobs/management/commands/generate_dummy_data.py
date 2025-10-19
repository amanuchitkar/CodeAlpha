from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from employers.models import Employer
from jobs.models import Job
from candidates.models import Candidate
from applications.models import Application
from datetime import datetime, timedelta
import random


class Command(BaseCommand):
    help = 'Generate 50 dummy data entries for all models'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.SUCCESS('Starting to generate dummy data...'))

        # Clear existing data (optional - comment out if you want to keep existing data)
        self.stdout.write('Clearing existing data...')
        Application.objects.all().delete()
        Job.objects.all().delete()
        Candidate.objects.all().delete()
        Employer.objects.all().delete()
        User.objects.filter(is_superuser=False).delete()

        # Sample data
        companies = [
            'TechCorp Solutions', 'Digital Innovations Inc', 'CloudSoft Technologies',
            'DataDrive Systems', 'WebWorks Global', 'CodeCraft Labs', 'ByteBuilders Co',
            'PixelPerfect Studios', 'CyberSphere Enterprises', 'NexGen Software',
            'SmartApps Inc', 'FutureTech Holdings', 'AlphaByte Corporation',
            'BetaCloud Services', 'GammaCode Solutions', 'DeltaData Systems',
            'EpsilonTech Group', 'ZetaWeb Solutions', 'EtaSoft Innovations',
            'ThetaTech Partners', 'IotaCloud Systems', 'KappaDev Labs',
            'LambdaTech Solutions', 'MuSoft Corporation', 'NuTech Enterprises',
            'XiCode Systems', 'OmicronSoft Inc', 'PiTech Solutions',
            'RhoCloud Services', 'SigmaData Corp', 'TauTech Group',
            'UpsilonSoft Labs', 'PhiTech Solutions', 'ChiCode Systems',
            'PsiSoft Enterprises', 'OmegaTech Corporation', 'Quantum Solutions',
            'Neural Networks Inc', 'AI Innovators Ltd', 'Machine Learning Co',
            'Deep Learning Systems', 'Blockchain Solutions', 'CryptoTech Inc',
            'FinTech Innovations', 'HealthTech Systems', 'EduTech Solutions',
            'RetailTech Corp', 'AgriTech Innovations', 'AutoTech Systems',
            'AeroTech Solutions'
        ]

        industries = ['IT', 'FIN', 'HEALTH', 'EDU', 'RETAIL', 'MFG', 'CONS', 'HOSP', 'OTHER']
        
        cities = [
            'New York', 'San Francisco', 'Los Angeles', 'Chicago', 'Boston',
            'Seattle', 'Austin', 'Denver', 'Atlanta', 'Miami', 'Dallas',
            'Phoenix', 'Portland', 'San Diego', 'Washington DC', 'Philadelphia',
            'Houston', 'Detroit', 'Minneapolis', 'Tampa', 'Nashville',
            'Charlotte', 'Indianapolis', 'Columbus', 'Jacksonville'
        ]

        job_titles = [
            'Senior Python Developer', 'Full Stack Engineer', 'DevOps Engineer',
            'Data Scientist', 'Machine Learning Engineer', 'Frontend Developer',
            'Backend Developer', 'Software Architect', 'Cloud Solutions Architect',
            'QA Engineer', 'Product Manager', 'Scrum Master', 'UI/UX Designer',
            'Mobile Developer', 'Database Administrator', 'Security Engineer',
            'Site Reliability Engineer', 'Business Analyst', 'Technical Lead',
            'Engineering Manager', 'Systems Administrator', 'Network Engineer',
            'AI Research Engineer', 'Blockchain Developer', 'Game Developer',
            'Embedded Systems Engineer', 'Solutions Engineer', 'Sales Engineer',
            'Technical Writer', 'Support Engineer', 'Integration Specialist',
            'Platform Engineer', 'Release Engineer', 'Performance Engineer',
            'Automation Engineer', 'Build Engineer', 'Infrastructure Engineer',
            'Application Developer', 'Web Developer', 'API Developer',
            'React Developer', 'Angular Developer', 'Vue.js Developer',
            'Django Developer', 'Flask Developer', 'Node.js Developer',
            'Java Developer', '.NET Developer', 'Go Developer', 'Rust Developer'
        ]

        skills_list = [
            'Python, Django, REST API, PostgreSQL',
            'JavaScript, React, Node.js, MongoDB',
            'Java, Spring Boot, Microservices, AWS',
            'C#, .NET Core, Azure, SQL Server',
            'PHP, Laravel, MySQL, Redis',
            'Ruby, Rails, PostgreSQL, Heroku',
            'Go, Kubernetes, Docker, gRPC',
            'TypeScript, Angular, RxJS, Firebase',
            'Vue.js, Vuex, Nuxt.js, GraphQL',
            'Swift, iOS, UIKit, Core Data',
            'Kotlin, Android, Jetpack, Room',
            'React Native, Expo, Firebase',
            'Flutter, Dart, BLoC, Provider',
            'Machine Learning, TensorFlow, PyTorch',
            'Data Science, Pandas, NumPy, Scikit-learn',
            'DevOps, Jenkins, GitLab CI, Ansible',
            'AWS, Lambda, EC2, S3, CloudFormation',
            'Azure, Functions, Kubernetes, DevOps',
            'GCP, Cloud Run, BigQuery, Firestore',
            'Docker, Kubernetes, Helm, Istio'
        ]

        candidate_names = [
            'John Smith', 'Sarah Johnson', 'Michael Brown', 'Emily Davis',
            'David Wilson', 'Jessica Martinez', 'James Anderson', 'Jennifer Taylor',
            'Robert Thomas', 'Linda Jackson', 'William White', 'Patricia Harris',
            'Richard Clark', 'Barbara Lewis', 'Joseph Robinson', 'Elizabeth Walker',
            'Charles Hall', 'Susan Allen', 'Thomas Young', 'Margaret King',
            'Daniel Wright', 'Dorothy Lopez', 'Matthew Hill', 'Lisa Scott',
            'Anthony Green', 'Nancy Adams', 'Mark Baker', 'Karen Nelson',
            'Donald Carter', 'Betty Mitchell', 'Steven Perez', 'Sandra Roberts',
            'Paul Turner', 'Ashley Phillips', 'Andrew Campbell', 'Kimberly Parker',
            'Joshua Evans', 'Donna Edwards', 'Kenneth Collins', 'Michelle Stewart',
            'Kevin Morris', 'Carol Rogers', 'Brian Reed', 'Amanda Cook',
            'George Morgan', 'Melissa Bell', 'Edward Murphy', 'Deborah Bailey',
            'Ronald Rivera', 'Stephanie Cooper'
        ]

        # Create 50 Employers
        self.stdout.write('Creating 50 employers...')
        employers = []
        for i in range(50):
            user = User.objects.create_user(
                username=f'employer{i+1}',
                email=f'employer{i+1}@example.com',
                password='password123',
                first_name='Employer',
                last_name=f'{i+1}'
            )
            
            employer = Employer.objects.create(
                user=user,
                company_name=companies[i],
                description=f'Leading company in {random.choice(industries)} sector. We provide innovative solutions and cutting-edge technology.',
                industry=random.choice(industries),
                website=f'https://www.{companies[i].lower().replace(" ", "")}.com',
                company_size=random.choice(['1-10', '11-50', '51-200', '201-500', '501-1000', '1000+']),
                contact_email=f'contact@{companies[i].lower().replace(" ", "")}.com',
                contact_phone=f'+1-555-{random.randint(100, 999)}-{random.randint(1000, 9999)}',
                address=f'{random.randint(100, 9999)} Business Ave',
                city=random.choice(cities),
                state='CA' if random.random() > 0.5 else 'NY',
                country='USA',
                postal_code=f'{random.randint(10000, 99999)}',
                verified=random.choice([True, False])
            )
            employers.append(employer)
        
        self.stdout.write(self.style.SUCCESS(f'✓ Created {len(employers)} employers'))

        # Create 50 Jobs
        self.stdout.write('Creating 50 jobs...')
        jobs = []
        job_types = ['FT', 'PT', 'CONTRACT', 'TEMP', 'INTERN', 'REMOTE']
        experience_levels = ['ENTRY', 'MID', 'SENIOR', 'LEAD', 'EXEC']
        
        for i in range(50):
            employer = random.choice(employers)
            job = Job.objects.create(
                employer=employer,
                title=job_titles[i],
                description=f'We are looking for a talented {job_titles[i]} to join our growing team. This is an exciting opportunity to work on cutting-edge projects.',
                requirements=f'• 3+ years of experience\n• Strong problem-solving skills\n• Excellent communication\n• Team player\n• Bachelor\'s degree in Computer Science or related field',
                responsibilities=f'• Design and develop software solutions\n• Collaborate with cross-functional teams\n• Write clean, maintainable code\n• Participate in code reviews\n• Mentor junior developers',
                job_type=random.choice(job_types),
                experience_level=random.choice(experience_levels),
                salary_min=random.randint(60000, 100000),
                salary_max=random.randint(100000, 200000),
                salary_currency='USD',
                salary_period='yearly',
                location=f'{random.choice(cities)}, USA',
                city=random.choice(cities),
                state=random.choice(['CA', 'NY', 'TX', 'FL', 'IL', 'WA', 'MA']),
                country='USA',
                is_remote=random.choice([True, False]),
                skills_required=random.choice(skills_list),
                benefits='• Health insurance\n• 401(k) matching\n• Flexible work hours\n• Remote work options\n• Professional development budget',
                is_active=random.choice([True, True, True, False]),  # 75% active
                application_deadline=datetime.now().date() + timedelta(days=random.randint(7, 90)),
                vacancies=random.randint(1, 5)
            )
            jobs.append(job)
        
        self.stdout.write(self.style.SUCCESS(f'✓ Created {len(jobs)} jobs'))

        # Create 50 Candidates
        self.stdout.write('Creating 50 candidates...')
        candidates = []
        for i in range(50):
            user = User.objects.create_user(
                username=f'candidate{i+1}',
                email=f'candidate{i+1}@example.com',
                password='password123',
                first_name=candidate_names[i].split()[0],
                last_name=candidate_names[i].split()[1]
            )
            
            candidate = Candidate.objects.create(
                user=user,
                full_name=candidate_names[i],
                phone=f'+1-555-{random.randint(100, 999)}-{random.randint(1000, 9999)}',
                headline=random.choice([
                    'Full Stack Developer', 'Software Engineer', 'DevOps Specialist',
                    'Data Scientist', 'Frontend Developer', 'Backend Developer',
                    'Mobile Developer', 'Cloud Architect', 'QA Engineer'
                ]),
                summary=f'Experienced professional with {random.randint(2, 10)} years in software development. Passionate about building scalable applications and learning new technologies.',
                skills=random.choice(skills_list),
                experience_years=random.randint(0, 15),
                education=f'Bachelor of Science in Computer Science from {random.choice(["MIT", "Stanford", "UC Berkeley", "Carnegie Mellon", "Georgia Tech"])}, {random.randint(2010, 2022)}',
                portfolio_url=f'https://portfolio.{candidate_names[i].lower().replace(" ", "")}.dev',
                linkedin_url=f'https://linkedin.com/in/{candidate_names[i].lower().replace(" ", "")}',
                github_url=f'https://github.com/{candidate_names[i].lower().replace(" ", "")}',
                city=random.choice(cities),
                state=random.choice(['CA', 'NY', 'TX', 'FL', 'IL', 'WA', 'MA']),
                country='USA',
                desired_job_type=random.choice(['Full Time', 'Part Time', 'Contract', 'Remote']),
                desired_salary_min=random.randint(70000, 120000),
                willing_to_relocate=random.choice([True, False])
            )
            candidates.append(candidate)
        
        self.stdout.write(self.style.SUCCESS(f'✓ Created {len(candidates)} candidates'))

        # Create 50 Applications
        self.stdout.write('Creating 50 applications...')
        statuses = ['PENDING', 'REVIEWED', 'SHORTLISTED', 'INTERVIEW', 'OFFERED', 'ACCEPTED', 'REJECTED', 'WITHDRAWN']
        applications = []
        
        # Ensure we have active jobs for applications
        active_jobs = [job for job in jobs if job.is_active]
        if not active_jobs:
            active_jobs = jobs[:25]  # Use first 25 jobs if none are active
        
        for i in range(50):
            job = random.choice(active_jobs)
            candidate = random.choice(candidates)
            
            # Check if application already exists
            if Application.objects.filter(job=job, candidate=candidate).exists():
                continue
            
            application = Application.objects.create(
                job=job,
                candidate=candidate,
                cover_letter=f'Dear Hiring Manager,\n\nI am writing to express my strong interest in the {job.title} position at {job.employer.company_name}. With my background in software development and passion for technology, I believe I would be a great fit for your team.\n\nThank you for considering my application.\n\nBest regards,\n{candidate.full_name}',
                expected_salary=random.randint(80000, 150000),
                available_from=datetime.now().date() + timedelta(days=random.randint(0, 60)),
                status=random.choice(statuses),
                employer_notes=random.choice([
                    'Strong candidate, proceed to interview',
                    'Good technical skills',
                    'Needs more experience',
                    'Excellent communication skills',
                    'Great cultural fit',
                    ''
                ])
            )
            applications.append(application)
        
        self.stdout.write(self.style.SUCCESS(f'✓ Created {len(applications)} applications'))

        # Summary
        self.stdout.write(self.style.SUCCESS('\n' + '='*60))
        self.stdout.write(self.style.SUCCESS('✓ DUMMY DATA GENERATION COMPLETE!'))
        self.stdout.write(self.style.SUCCESS('='*60))
        self.stdout.write(f'Total Employers: {Employer.objects.count()}')
        self.stdout.write(f'Total Jobs: {Job.objects.count()}')
        self.stdout.write(f'Total Candidates: {Candidate.objects.count()}')
        self.stdout.write(f'Total Applications: {Application.objects.count()}')
        self.stdout.write(self.style.SUCCESS('='*60))
        self.stdout.write(self.style.WARNING('\nLogin Credentials:'))
        self.stdout.write('Employers: employer1-employer50 / password: password123')
        self.stdout.write('Candidates: candidate1-candidate50 / password: password123')
        self.stdout.write(self.style.SUCCESS('\nYou can now access the admin panel or API to view the data!'))
        self.stdout.write('Admin: http://localhost:8000/admin/')
        self.stdout.write('API: http://localhost:8000/swagger/')
