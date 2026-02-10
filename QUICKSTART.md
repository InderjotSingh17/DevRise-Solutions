# 🚀 QUICK START GUIDE - DevRise Solutions Website

## ⚡ Get Your Website Running in 3 Minutes!

### Step 1: Copy the Project
1. Download and extract the `devrise_project` folder to your laptop
2. Open Terminal (Mac/Linux) or Command Prompt (Windows)
3. Navigate to the project folder:
   ```
   cd path/to/devrise_project
   ```

### Step 2: Install Django (One Time Only)
```bash
# Windows:
python -m pip install -r requirements.txt

# Mac/Linux:
python3 -m pip install -r requirements.txt
```
*This installs only Django - about 10-15 MB, takes 1-2 minutes*

### Step 3: Set Up Database
```bash
# Windows:
python manage.py migrate

# Mac/Linux:
python3 manage.py migrate
```

### Step 4: Run Your Website!
```bash
# Windows:
python manage.py runserver

# Mac/Linux:
python3 manage.py runserver
```

### Step 5: View It
Open your browser and go to:
```
http://localhost:8000
```

## 🎉 That's It! Your Website is Running!

---

## 🔧 Optional: Create Admin Account

To access the admin panel and manage contact form submissions:

```bash
# Windows:
python manage.py createsuperuser

# Mac/Linux:
python3 manage.py createsuperuser
```

Then visit: `http://localhost:8000/admin`

---

## 📝 What You Got

✅ **Complete Django Backend**
   - Contact form functionality
   - Database for storing submissions
   - Admin panel for management

✅ **Exact Lovable Frontend**
   - All your HTML, CSS, and JavaScript
   - Responsive design
   - Animations and effects
   - Particle canvas
   - Everything works!

✅ **No Additional Downloads Needed**
   - Only Django (already included)
   - No npm, node, webpack, etc.
   - Works on Windows, Mac, Linux

---

## 🎨 Customization

**Change Content:** Edit `website/templates/website/home.html`
**Change Styles:** Edit `static/css/styles.css`
**Add Video:** Place video in `static/videos/` as `hero-video.mp4`

---

## 📱 Features Included

- Mobile responsive
- Contact form with database
- Admin panel
- Animated statistics
- Scroll animations
- Particle effects
- Mobile menu
- Professional design

---

## ❓ Troubleshooting

**"Django not found"?**
→ Run: `python -m pip install Django`

**Port already in use?**
→ Run: `python manage.py runserver 8080`

**Static files not loading?**
→ Make sure you're in the project folder
→ Run: `python manage.py collectstatic --noinput`

---

## 📧 Need Help?

Check the full README.md file for detailed documentation!

---

**Made with Django 🐍 | Frontend by Lovable ✨**
