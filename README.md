## 📝 Resume Uploader API

Hi! I'm Sahil, and this is my Django RESTful API project for uploading and managing user resumes. I built this to showcase clean architecture, validation logic, and production-readiness for real-world deployment.

---

## 🚀 Features

- Upload resumes in `.pdf`, `.doc`, or `.docx` formats
- Validate file size (max 5MB) and file type
- Store user profile details: name, email, DOB, location, gender, state
- Admin interface for managing profiles
- REST endpoints for uploading and listing profiles

---

## 📦 Tech Stack

- Python 3.x
- Django 4.x
- Django REST Framework
- SQLite (default, can be swapped for PostgreSQL/MySQL)
- Admin Panel for model management

---

## 📁 Project Structure

resume_uploader_api/
├── api/
│   ├── admin.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
├── resume_uploader_api/
│   ├── settings.py
│   ├── urls.py
├── manage.py

---

## 🔧 How I Set It Up

- I cloned the repository :
git clone https://github.com/myusername/resume-uploader-api.git
cd resume-uploader-api


- I created and activated a virtual environment :
python -m venv venv
On Windows: venv\Scripts\activate

- I installed the dependencies :
pip install -r requirements.txt

- I applied migrations :
python manage.py makemigrations
python manage.py migrate

- I ran the development server :
python manage.py runserver


- I created a superuser to access the admin panel
python manage.py createsuperuser

- Then I visited http://localhost:8000/admin


✅ Validation Rules
- Resume file must be .pdf, .doc, or .docx
- Maximum file size: 5MB

📌 Notes
- Uploaded resumes are stored in the files/ directory
- Profiles are ordered by newest first (Meta.ordering = ['-id'])
- Admin panel displays all profile fields

📄 .gitignore
# Python
__pycache__/
*.py[cod]
*.sqlite3
*.log

# Django
*.db
*.env
*.bak
*.swp
media/
files/

# Virtual Environment
venv/

# IDEs
.vscode/
.idea/

# OS
.DS_Store
Thumbs.db

📦 requirements.txt
Django>=4.0,<5.0
djangorestframework>=3.14
Pillow>=10.0


📃 License
This project is licensed under the MIT License.
