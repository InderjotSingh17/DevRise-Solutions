# 📁 DevRise Solutions - Project Structure

```
devrise_project/                    ← Main project folder (copy this entire folder to VS Code)
│
├── 📄 manage.py                    ← Django command-line tool
├── 📄 requirements.txt             ← Python dependencies (only Django)
├── 📄 README.md                    ← Full documentation
├── 📄 QUICKSTART.md                ← Quick start guide
├── 📄 .gitignore                   ← Git ignore file
├── 💾 db.sqlite3                   ← Database (auto-created)
│
├── 📁 devrise/                     ← Django project settings
│   ├── __init__.py
│   ├── settings.py                ← ⚙️ Main settings (SECRET_KEY, DEBUG, etc.)
│   ├── urls.py                    ← Main URL routing
│   ├── wsgi.py                    ← Web server gateway
│   └── asgi.py                    ← Async server gateway
│
├── 📁 website/                     ← Your website app
│   ├── __init__.py
│   ├── models.py                  ← 📊 Contact form database model
│   ├── views.py                   ← 🎯 Page logic (home page, contact)
│   ├── urls.py                    ← App URL patterns
│   ├── admin.py                   ← 👨‍💼 Admin panel configuration
│   ├── apps.py
│   ├── tests.py
│   │
│   └── 📁 templates/
│       └── 📁 website/
│           └── home.html          ← 🎨 YOUR LOVABLE FRONTEND (HTML)
│
└── 📁 static/                      ← Static files (CSS, JS, images, videos)
    ├── 📁 css/
    │   └── styles.css             ← 🎨 YOUR LOVABLE STYLES (exact CSS)
    │
    ├── 📁 js/
    │   └── main.js                ← ⚡ YOUR LOVABLE JAVASCRIPT
    │
    └── 📁 videos/
        └── README.md              ← Instructions for adding hero video
```

## 🎯 Key Files to Know

### Files You'll Edit Most:

1. **`website/templates/website/home.html`**
   - Your main webpage
   - All the content from Lovable
   - Change text, images, sections here

2. **`static/css/styles.css`**
   - All the styling
   - Colors, fonts, animations
   - Exact copy from Lovable

3. **`static/js/main.js`**
   - JavaScript functionality
   - Animations, particles, counters
   - Exact copy from Lovable

### Configuration Files:

4. **`devrise/settings.py`**
   - Django settings
   - Database configuration
   - Security settings
   - You might change: DEBUG, ALLOWED_HOSTS, SECRET_KEY

5. **`website/models.py`**
   - Database structure
   - Contact form fields
   - Stores: name, email, company, message

6. **`website/views.py`**
   - Page logic
   - Handles what happens when someone visits a page
   - Contact form processing

## 🔄 How It Works Together

```
User visits localhost:8000
          ↓
    devrise/urls.py (routes to website app)
          ↓
    website/urls.py (routes to home view)
          ↓
    website/views.py (renders template)
          ↓
    website/templates/website/home.html
          ↓
    Loads static/css/styles.css
    Loads static/js/main.js
          ↓
    Beautiful website appears! 🎉
```

## 💾 Database Flow

```
User fills contact form
          ↓
    JavaScript sends to Django
          ↓
    website/views.py receives it
          ↓
    website/models.py saves to database
          ↓
    db.sqlite3 stores it
          ↓
    Admin can view in /admin panel
```

## 🎨 Static Files Flow

```
Browser requests /static/css/styles.css
          ↓
    Django serves from static/ folder
          ↓
    CSS loads and styles the page
```

## 📝 What Each Folder Does

- **devrise/** = Django project configuration
- **website/** = Your actual website app (pages, logic, database)
- **static/** = Files that don't change (CSS, JS, images, videos)
- **templates/** = HTML files that Django renders

## 🚀 Common Tasks

**Change website content:**
→ Edit `website/templates/website/home.html`

**Change colors/styling:**
→ Edit `static/css/styles.css`

**Add new page:**
1. Add view in `website/views.py`
2. Add URL in `website/urls.py`
3. Create template in `templates/website/`

**View contact submissions:**
1. Run `python manage.py createsuperuser`
2. Visit `http://localhost:8000/admin`

**Add hero video:**
→ Place `hero-video.mp4` in `static/videos/`

## 🎯 Copy & Paste Ready!

**Just copy the entire `devrise_project` folder to VS Code and you're done!**

No complex build process, no npm, no webpack - just pure Django + your Lovable frontend!

---

*All your Lovable design is preserved exactly as-is in the templates and static files.*
