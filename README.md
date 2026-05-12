# Flask Blog Website

A modern blog website built using Flask, SQLite, WTForms, and CKEditor.  
This project allows users to create, edit, view, and delete blog posts with a clean and responsive interface.

---

# Features

- Create new blog posts
- Edit existing blog posts
- Delete blog posts
- View all blog posts
- Rich text editor using CKEditor
- SQLite database integration
- Responsive UI using Bootstrap
- Dynamic routing with Flask
- Safe HTML rendering for blog content

---

# Technologies Used

- Python
- Flask
- Flask-WTF
- Flask-Bootstrap
- Flask-CKEditor
- Flask-SQLAlchemy
- SQLite
- HTML5
- CSS3
- Bootstrap

---

# Project Structure

```bash
├── static/
│   ├── css/
│   ├── js/
│   └── vendor/
│
├── templates/
│   ├── index.html
│   ├── post.html
│   ├── make-post.html
│   ├── edit.html
│   ├── about.html
│   ├── contact.html
│   ├── header.html
│   └── footer.html
│
├── posts.db
├── main.py
└── README.md
```

---

# Installation

## Clone the repository

```bash
git clone https://github.com/your-username/flask-blog-website.git
```

---

## Navigate to the project folder

```bash
cd flask-blog-website
```

---

## Install dependencies

```bash
pip install flask
pip install flask-bootstrap
pip install flask-sqlalchemy
pip install flask-wtf
pip install flask-ckeditor
```

---

# Run the Application

```bash
python main.py
```

Then open:

```bash
http://127.0.0.1:5000
```

---

# Database

This project uses SQLite database.

Database file:

```bash
posts.db
```

---

# Routes

| Route | Description |
|---|---|
| `/` | Home page |
| `/post/<id>` | View a single blog post |
| `/new_post` | Create a new blog post |
| `/edit/<id>` | Edit blog post |
| `/delete/<id>` | Delete blog post |
| `/about` | About page |
| `/contact` | Contact page |

---

# CKEditor Integration

CKEditor is used to create rich blog content with formatting support such as:

- Bold text
- Italics
- Headings
- Paragraphs
- Lists
- Rich text formatting

---

# Screenshots

## Home Page

Displays all blog posts dynamically.

## Post Page

Displays full blog content with image and author details.

## Create Post Page

Allows users to create a new blog post using CKEditor.

---

# About The Project

This project was built to practice:

- Flask routing
- CRUD operations
- Database management
- Form handling
- Dynamic templates
- Rich text editor integration
- Backend web development

---

# Author

Ibunu Suhudhu

---

# License

This project is created for learning and educational purposes.