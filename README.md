# Storage Lab portal Booking System

## Project Overview
The Storage Lab Portal is Fig. 1 a DevOpsSec [1]
and cloud-based web application built with Django and hosted on
AWSElastic [2]. It gives users a central place to view available lab
infrastructure, make bookings, and manage their reservations.
Administrators get access to a dedicated management panel
where they can add new services, manage user accounts, and view
or override bookings. The data is stored in a Neon PostgreSQL
[3]database, which is an external cloud-hosted database that
keeps data intact even when the application server restarts. On
the security and automation side, the application is deployed
through a CI/CD pipeline built with GitHub Actions. Every time
I push the code to the main branch, the pipeline automatically
runs Bandit for static security analysis and Pytest for functional
testing. Only if both pass does the deployment to AWS proceed.
This shift-left approach to security meant I was catching real
vulnerabilities, like a hard coded Django SECRET KEY and
missing CSRF tokens, during development rather than after
going live


## Architecture
- **Framework:** Django (Python 3.9)
- **Cloud Provider:** AWS (Elastic Beanstalk)
- **Database:** Neon PostgreSQL (Decoupled & Encrypted)
- **Infrastructure:** Amazon EBS (Block Storage)

# DevSecOps Pipeline (CI/CD)
This project implements a robust CI/CD pipeline using **GitHub Actions** to ensure code quality and security before deployment.

## Quality & Security Gates:
1. **Pylint:** Automated static code analysis to enforce PEP 8 coding standards and maintainability.
2. **Bandit (SAST):** Static Application Security Testing to scan for vulnerabilities, hardcoded secrets, and insecure configurations.
3. **Automated Deployment:** Verified code is automatically deployed to AWS Elastic Beanstalk only after passing all security and quality checks.

##Key Features
- **Full CRUD Functionality:** Create, Read, Update, and Delete lab bookings.
- **Form Validation:** Real-time validation for user inputs (Email, Dates, and Slot Timings).
- **Responsive UI:** Built with Bootstrap for management access across devices.

## Installation & Local Setup
1. Clone the repository: `git clone https://github.com/Leena890/StorageLab-Portal.git`
2. Create virtual environment: `python -m venv env`
3. Install dependencies: `pip install -r requirements.txt`
4. Run migrations: `python manage.py migrate`
5. Start server: `python manage.py runserver`

---
**Developed by:** Leena
**Academic Institution:** National College of Ireland (NCI)


## Clone Repository
git clone https://github.com/Leena890/StorageLab-Portal.git
Create Virtual Environment

python -m venv venv
source venv/bin/scripts/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt