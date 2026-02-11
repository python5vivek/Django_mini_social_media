# Django Mini Social Media

<div align="center">

Mini Social Media

</div>

---

## 🚀 What is this project?

This repository contains a mini social media application built using Django.

---

## ✨ Features

Based on the provided file structure, the application appears to support:

*   User authentication (implied by `login.html`, `signup.html` in `tamplates/`)
*   User profiles (implied by `profile.html` in `tamplates/`)
*   Content creation and display (implied by `home.html` in `tamplates/`)
*   Following/Unfollowing users (implied by `0002_alter_follow_unique_together.py` in `MediaApp/migrations/`)

---

## 🛠️ Tech Stack

*   **Python**
*   **Django**
*   **SQLite** (implied by `db.sqlite3`)

---

## 📂 Repository Structure

```
Django_mini_social_media/
├── MediaApp/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── migrations/
│   │   ├── 0001_initial.py
│   │   ├── 0002_alter_follow_unique_together.py
│   │   └── __init__.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── SocialMedia/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── tamplates/
│   ├── home.html
│   ├── login.html
│   ├── profile.html
│   └── signup.html
├── db.sqlite3
└── manage.py
```

---

## ⚠️ Notes and Limitations

*   The exact functionality and implementation details are not available without inspecting the code.
*   No setup or installation instructions are provided.
*   No information on deployment or usage is available.
*   The `__pycache__` directories and `.pyc` files are excluded from the structure summary as they are generated artifacts.