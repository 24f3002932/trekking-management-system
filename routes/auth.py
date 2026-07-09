from flask import render_template, redirect, request, session, flash, Blueprint
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/')
def index():
    return redirect('/login')


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        user = User.query.filter_by(email=email).first()

        if not user:
            flash('Invalid email', 'danger')
            return redirect('/login')
        
        if not user.check_password(password):
            flash('Invalid password', 'danger')
            return redirect('/login')
        
        if user.is_blacklisted:
            flash('Your account has been blacklisted. Please contact support.', 'danger')
            return redirect('/login')
        
        if user.is_approved == False and user.role == 'staff':
            flash('Your account is pending approval. Please wait for admin approval.', 'warning')
            return redirect('/login')

        if user.role == 'user' and user.check_password(password):
            session['user_id'] = user.id
            session['user_role'] = user.role
            session['user_name'] = user.name
            #flash('Login successful!', 'success')
            return redirect('/user/dashboard')
        
        if user.role == 'staff' and user.check_password(password) and user.is_approved:
            session['user_id'] = user.id
            session['user_role'] = user.role
            session['user_name'] = user.name
            #flash('Login successful!', 'success')
            return redirect('/staff/dashboard')
        
        if user.role == 'admin' and user.check_password(password):
            session['user_id'] = user.id
            session['user_role'] = user.role
            session['user_name'] = user.name
            #flash('Login successful!', 'success')
            return redirect('/admin/dashboard')
    return render_template('auth/login.html')

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        role = request.form.get('role')

        new_user = User.query.filter_by(email=email).first()

        if new_user:
            flash('Email already exists', 'danger')
            return redirect('/register')
        
        user = User(
            name=name,
            email=email,
            passhash=generate_password_hash(password),
            role=role,
        )

        if role == "user":
            user.is_approved = True

        db.session.add(user)
        db.session.commit()

        flash('Registration successful! Login to continue.', 'success')
        return redirect('/login')    

    return render_template('auth/register.html')

@auth_bp.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'success')
    return redirect('/login')