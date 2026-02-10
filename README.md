# DevRise Solutions - Django Website

A professional consulting company website built with Django backend and the exact Lovable frontend design.

## 🚀 Project Structure

```
devrise_project/
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies (only Django)
├── db.sqlite3               # SQLite database (created after setup)
├── devrise/                 # Main Django project
│   ├── __init__.py
│   ├── settings.py         # Project settings
│   ├── urls.py             # Main URL configuration
│   ├── wsgi.py
│   └── asgi.py
├── website/                # Website app
│   ├── __init__.py
│   ├── models.py          # Contact form model
│   ├── views.py           # View functions
│   ├── urls.py            # App URLs
│   ├── admin.py           # Admin configuration
│   ├── apps.py
│   ├── tests.py
│   └── templates/
│       └── website/
│           └── home.html  # Main homepage (exact Lovable design)
└── static/                # Static files
    ├── css/
    │   └── styles.css    # Complete stylesheet
    ├── js/
    │   └── main.js       # JavaScript functionality
    └── videos/           # Place your hero video here
```

## 📋 Prerequisites

**IMPORTANT:** You only need Python 3.8+ installed. Django will be installed as part of setup.

## 🛠️ Setup Instructions

### Step 1: Copy the Project

1. Copy the entire `devrise_project` folder to your desired location on your laptop
2. Open a terminal/command prompt in that folder

### Step 2: Install Django (One-time only)

**For Windows:**
```bash
python -m pip install -r requirements.txt
```

**For Mac/Linux:**
```bash
python3 -m pip install -r requirements.txt
```

This only installs Django (about 10-15 MB), no other dependencies needed!

### Step 3: Initialize the Database

**For Windows:**
```bash
python manage.py migrate
```

**For Mac/Linux:**
```bash
python3 manage.py migrate
```

### Step 4: Create Admin User (Optional)

To access the admin panel and view contact submissions:

**For Windows:**
```bash
python manage.py createsuperuser
```

**For Mac/Linux:**
```bash
python3 manage.py createsuperuser
```

Follow the prompts to create your admin account.

### Step 5: Run the Development Server

**For Windows:**
```bash
python manage.py runserver
```

**For Mac/Linux:**
```bash
python3 manage.py runserver
```

### Step 6: View Your Website

Open your web browser and go to:
```
http://localhost:8000
```

To access the admin panel:
```
http://localhost:8000/admin
```

## 🎨 Customization

### Adding a Hero Video

1. Place your video file in `static/videos/` folder
2. Name it `hero-video.mp4` (or update the path in `home.html`)
3. Refresh the browser

### Updating Content

Edit `website/templates/website/home.html` to modify:
- Company name and branding
- Services and descriptions
- Statistics
- About section
- Industries
- Insights/blog posts
- Footer information

### Styling Changes

Edit `static/css/styles.css` to modify:
- Colors (CSS variables at the top of the file)
- Fonts
- Spacing and layout
- Animations

### Adding Contact Form Functionality

The contact form is already set up in the backend. To make it functional:

1. Add a form to your HTML where needed
2. The `ContactSubmission` model stores: name, email, company, message
3. View submissions in the admin panel at `/admin`

## 📱 Features

- ✅ Fully responsive design (mobile, tablet, desktop)
- ✅ Modern animations and effects
- ✅ Contact form with database storage
- ✅ Admin panel for managing submissions
- ✅ Particle canvas animations
- ✅ Scroll animations
- ✅ Animated statistics counters
- ✅ Mobile navigation menu
- ✅ Video background support

## 🔧 Troubleshooting

### "Django not found" error
Run the install command again:
```bash
python -m pip install -r requirements.txt
```

### Port 8000 already in use
Stop any other Django servers or use a different port:
```bash
python manage.py runserver 8080
```

### Static files not loading
Run this command:
```bash
python manage.py collectstatic
```

### Database errors
Delete `db.sqlite3` and run migrations again:
```bash
python manage.py migrate
```

## 📝 Notes

- The database file `db.sqlite3` will be created automatically
- Static files are served automatically in development mode
- No need to install npm, node, or any other tools
- The exact Lovable frontend design is preserved

## 🚀 Going to Production

When you're ready to deploy:

1. Set `DEBUG = False` in `devrise/settings.py`
2. Update `ALLOWED_HOSTS` with your domain
3. Set a strong `SECRET_KEY`
4. Use a production database (PostgreSQL recommended)
5. Set up a web server (Nginx + Gunicorn recommended)

## 📧 Support

For Django-specific questions, visit: https://docs.djangoproject.com

## 🎯 Quick Commands Reference

| Command | Purpose |
|---------|---------|
| `python manage.py runserver` | Start development server |
| `python manage.py migrate` | Apply database changes |
| `python manage.py createsuperuser` | Create admin account |
| `python manage.py collectstatic` | Collect static files |
| `python manage.py makemigrations` | Create new migrations |

---

**Made with Django** 🐍 | **Frontend by Lovable** ✨
