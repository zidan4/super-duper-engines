from flask import Flask, flash, render_template, request, redirect, url_for
from wtforms import Form, StringField, SubmitField
from wtforms.validators import DataRequired
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'  # Replace with your database URI
app.secret_key = "your_secret_key_here"  # Replace with your own secret key

db = SQLAlchemy(app)

class myForm(Form):
    name = StringField('Name', validators=[DataRequired()])
    submit = SubmitField('Submit')


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

    def __repr__(self):
        return f'<User {self.name}>'

@app.route('/')
def index():
    return render_template('base.html', title='Formula App')


@app.route('/form', methods=['GET', 'POST'])
def form():
    name = None
    form = myForm(request.form)
    if request.method == 'POST' and form.validate():
        name = form.name.data
        form.name.data = ''
    return render_template('form.html', form=form, name=name)

@app.route('/users', methods=['GET'])
def users_list():
    users = User.query.all()
    return render_template('users.html', users=users)

@app.route('users/add', methods=['GET', 'POST'])
def users_add():
    form = myForm(request.form)
    if request.method == 'POST' and form.validate():
        name = form.name.data
        email = request.form.get('email') 

        new_user = User(name=name, email=email)
        db.session.add(new_user)
        db.session.commit()
        
        flash('User added successfully!', 'success')
        return redirect(url_for('users_list'))
    return render_template('add_user.html', form=form)