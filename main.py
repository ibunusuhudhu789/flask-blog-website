from flask import Flask, render_template, redirect, url_for, request
from flask_bootstrap import Bootstrap
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired, URL
from flask_ckeditor import CKEditor, CKEditorField


app = Flask(__name__)
app.config['SECRET_KEY'] = '8BYkEfBA6O6donzWlSihBXox7C0sKR6b'
ckeditor = CKEditor(app)
Bootstrap(app)

# CONNECT TO DB
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///C:\\Users\\ibunu\Downloads\\002 Starting-Files-RESTful-blog-start\posts.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)


# CONFIGURE TABLE
class BlogPost(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(250), unique=True, nullable=False)
    subtitle = db.Column(db.String(250), nullable=False)
    date = db.Column(db.String(250), nullable=False)
    body = db.Column(db.Text, nullable=False)
    author = db.Column(db.String(250), nullable=False)
    img_url = db.Column(db.String(250), nullable=False)


# WTForm
class CreatePostForm(FlaskForm):
    title = CKEditorField("Blog Post Title", validators=[DataRequired()])
    subtitle = CKEditorField("Subtitle", validators=[DataRequired()])
    author = StringField("Your Name", validators=[DataRequired()])
    img_url = StringField("Blog Image URL", validators=[DataRequired(), URL()])
    body = CKEditorField("Blog Content", validators=[DataRequired()])
    date = StringField("Date", validators=[DataRequired()])
    submit = SubmitField("Submit Post")


@app.route('/')
def get_all_posts():
    posts = BlogPost.query.all()
    return render_template("index.html", all_posts=posts)


@app.route("/post/<int:index>")
def show_post(index):
    selected_post = db.session.get(BlogPost, index)
    return render_template("post.html", post=selected_post)


@app.route("/edit/<int:index>", methods=["GET", "POST"])
def edit_post(index):
    if request.method == "POST":
        title = request.form["title"]
        subtitle = request.form["subtitle"]
        author = request.form["author"]
        body = request.form["body"]
        date = request.form["date"]
        selected_post = db.session.get(BlogPost, index)
        selected_post.title = title
        selected_post.subtitle = subtitle
        selected_post.author = author
        selected_post.body = body
        selected_post.date = date
        db.session.commit()
        return redirect(url_for("get_all_posts"))
    form = CreatePostForm()
    return render_template("edit.html", form=form, key=index)


@app.route("/new_post", methods=["GET", "POST"])
def new_post():
    if request.method == "POST":
        title = request.form["title"]
        subtitle = request.form["subtitle"]
        body = request.form["body"]
        author = request.form["author"]
        date = request.form["date"]
        img_url = request.form["img_url"]
        new_blog_post = BlogPost(title=title, subtitle=subtitle, body=body, author=author, date=date, img_url=img_url)
        db.session.add(new_blog_post)
        db.session.commit()
        return redirect(url_for("get_all_posts"))
    form = CreatePostForm()
    return render_template("make-post.html", form=form)


@app.route("/delete/<int:index>")
def delete_post(index):
    selected_post = db.session.get(BlogPost, index)
    db.session.delete(selected_post)
    db.session.commit()
    return redirect(url_for("get_all_posts"))


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)