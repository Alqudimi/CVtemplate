from flask import Flask, render_template, request, redirect, url_for, jsonify, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from flask_wtf.csrf import CSRFProtect
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import os
from dotenv import load_dotenv
load_dotenv()
app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SESSION_SECRET')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///cv.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
csrf = CSRFProtect(app)
login_manager = LoginManager(app)
login_manager.login_view = 'admin_login'

class Admin(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)

class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    email = db.Column(db.String(200), nullable=False)
    phone = db.Column(db.String(50), nullable=False)

class Summary(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.Text, nullable=False)

class Education(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    degree = db.Column(db.String(200), nullable=False)
    field = db.Column(db.String(200))
    institution = db.Column(db.String(200), nullable=False)
    year = db.Column(db.String(100))
    order_index = db.Column(db.Integer, default=0)

class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(300), nullable=False)
    description = db.Column(db.Text, nullable=False)
    technologies = db.Column(db.Text, nullable=False)
    features = db.Column(db.Text)
    role = db.Column(db.Text)
    order_index = db.Column(db.Integer, default=0)

class SkillCategory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    category_name = db.Column(db.String(200), nullable=False)
    skills = db.Column(db.Text, nullable=False)
    order_index = db.Column(db.Integer, default=0)

@login_manager.user_loader
def load_user(user_id):
    return Admin.query.get(int(user_id))

@app.route('/')
def index():
    contact = Contact.query.first()
    summary = Summary.query.first()
    education = Education.query.order_by(Education.order_index).all()
    projects = Project.query.order_by(Project.order_index).all()
    skills = SkillCategory.query.order_by(SkillCategory.order_index).all()
    
    return render_template('index.html', 
                         contact=contact, 
                         summary=summary,
                         education=education,
                         projects=projects,
                         skills=skills)

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if current_user.is_authenticated:
        return redirect(url_for('admin_dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        admin = Admin.query.filter_by(username=username).first()
        
        if admin and check_password_hash(admin.password_hash, password):
            login_user(admin)
            return redirect(url_for('admin_dashboard'))
        else:
            flash('بيانات الدخول غير صحيحة', 'error')
    
    return render_template('admin_login.html')

@app.route('/admin/logout', methods=['POST'])
@login_required
def admin_logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/admin/dashboard')
@login_required
def admin_dashboard():
    contact = Contact.query.first()
    summary = Summary.query.first()
    education = Education.query.order_by(Education.order_index).all()
    projects = Project.query.order_by(Project.order_index).all()
    skills = SkillCategory.query.order_by(SkillCategory.order_index).all()
    
    return render_template('admin_dashboard.html',
                         contact=contact,
                         summary=summary,
                         education=education,
                         projects=projects,
                         skills=skills)

@app.route('/admin/contact/update', methods=['POST'])
@login_required
def update_contact():
    contact = Contact.query.first()
    if not contact:
        contact = Contact()
        db.session.add(contact)
    
    contact.name = request.form.get('name')
    contact.email = request.form.get('email')
    contact.phone = request.form.get('phone')
    db.session.commit()
    
    flash('تم تحديث معلومات الاتصال بنجاح', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/summary/update', methods=['POST'])
@login_required
def update_summary():
    summary = Summary.query.first()
    if not summary:
        summary = Summary()
        db.session.add(summary)
    
    summary.content = request.form.get('content')
    db.session.commit()
    
    flash('تم تحديث الملخص الاحترافي بنجاح', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/education/add', methods=['POST'])
@login_required
def add_education():
    education = Education(
        degree=request.form.get('degree'),
        field=request.form.get('field'),
        institution=request.form.get('institution'),
        year=request.form.get('year'),
        order_index=Education.query.count()
    )
    db.session.add(education)
    db.session.commit()
    
    flash('تم إضافة التعليم بنجاح', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/education/delete/<int:id>', methods=['POST'])
@login_required
def delete_education(id):
    education = Education.query.get_or_404(id)
    db.session.delete(education)
    db.session.commit()
    
    flash('تم حذف التعليم بنجاح', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/project/add', methods=['POST'])
@login_required
def add_project():
    project = Project(
        title=request.form.get('title'),
        description=request.form.get('description'),
        technologies=request.form.get('technologies'),
        features=request.form.get('features'),
        role=request.form.get('role'),
        order_index=Project.query.count()
    )
    db.session.add(project)
    db.session.commit()
    
    flash('تم إضافة المشروع بنجاح', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/project/update/<int:id>', methods=['POST'])
@login_required
def update_project(id):
    project = Project.query.get_or_404(id)
    project.title = request.form.get('title')
    project.description = request.form.get('description')
    project.technologies = request.form.get('technologies')
    project.features = request.form.get('features')
    project.role = request.form.get('role')
    db.session.commit()
    
    flash('تم تحديث المشروع بنجاح', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/project/delete/<int:id>', methods=['POST'])
@login_required
def delete_project(id):
    project = Project.query.get_or_404(id)
    db.session.delete(project)
    db.session.commit()
    
    flash('تم حذف المشروع بنجاح', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/skill/add', methods=['POST'])
@login_required
def add_skill():
    skill = SkillCategory(
        category_name=request.form.get('category_name'),
        skills=request.form.get('skills'),
        order_index=SkillCategory.query.count()
    )
    db.session.add(skill)
    db.session.commit()
    
    flash('تم إضافة المهارة بنجاح', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/skill/delete/<int:id>', methods=['POST'])
@login_required
def delete_skill(id):
    skill = SkillCategory.query.get_or_404(id)
    db.session.delete(skill)
    db.session.commit()
    
    flash('تم حذف المهارة بنجاح', 'success')
    return redirect(url_for('admin_dashboard'))

def init_db():
    with app.app_context():
        db.create_all()
        
        if not Admin.query.first():
            admin = Admin(
                username='admin',
                password_hash=generate_password_hash('admin123')
            )
            db.session.add(admin)
            db.session.commit()
            print("Admin user created: username='admin', password='admin123'")

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)
