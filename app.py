from flask import Flask, render_template, request, redirect, url_for, session, g, flash
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
import os

BASE_DIR = os.path.dirname(__file__)
DB_PATH = os.path.join(BASE_DIR, 'site.db')

app = Flask(__name__)
app.config['SECRET_KEY'] = 'replace-this-secret-for-production'
app.config['DATABASE'] = DB_PATH

# --- Database helpers ---
def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(app.config['DATABASE'])
        db.row_factory = sqlite3.Row
    return db

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

def query_db(query, args=(), one=False):
    cur = get_db().execute(query, args)
    rv = cur.fetchall()
    cur.close()
    return (rv[0] if rv else None) if one else rv

def execute_db(query, args=()):
    db = get_db()
    cur = db.execute(query, args)
    db.commit()
    cur.close()

# --- Authentication ---
def get_user_by_username(username):
    return query_db('SELECT * FROM users WHERE username = ?', [username], one=True)

def login_required(f):
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login', next=request.url))
        return f(*args, **kwargs)
    return decorated_function

# --- Routes ---
@app.route('/')
def index():
    # list of languages for the front page
    languages = [
        {'key':'html','name':'HTML','icon':'fab fa-html5'},
        {'key':'css','name':'CSS','icon':'fab fa-css3-alt'},
        {'key':'js','name':'JavaScript','icon':'fab fa-js'},
        {'key':'python','name':'Python','icon':'fab fa-python'},
        {'key':'java','name':'Java','icon':'fab fa-java'},
        {'key':'cpp','name':'C++','icon':'fas fa-code'},
        {'key':'kotlin','name':'Kotlin','icon':'fas fa-mobile-alt'},
    ]
    return render_template('index.html', languages=languages)

@app.route('/course/<lang>')
def course(lang):
    # minimal course content demo; in real app load from DB
    content = {
        'intro': f'مقدمة في {lang.upper()}',
        'examples': [
            {'title':'مثال 1', 'code':'// مثال بسيط'},
            {'title':'مثال 2', 'code':'// مثال عملي'}
        ],
        'links': [
            {'label':'المصدر الرسمي', 'url':'https://example.com'}
        ],
        'exercises': [
            {'q':'اكتب برنامج يطبع Hello World'},
        ]
    }
    return render_template('course.html', lang=lang, content=content)

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = get_user_by_username(username)
        if user and check_password_hash(user['password_hash'], password):
            session['user_id'] = user['id']
            session['username'] = user['username']
            flash('تم تسجيل الدخول بنجاح', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('اسم المستخدم أو كلمة المرور غير صحيحة', 'danger')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('تم تسجيل الخروج', 'info')
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    # show user info and admin panel if admin
    user = query_db('SELECT * FROM users WHERE id = ?', [session['user_id']], one=True)
    is_admin = (user['role'] == 'admin') if user else False
    return render_template('dashboard.html', user=user, is_admin=is_admin)

# Simple API to list courses (for dashboard)
@app.route('/api/courses')
@login_required
def api_courses():
    # demo static response
    courses = [
        {'id':1,'title':'مستوى مبتدئ: HTML & CSS'},
        {'id':2,'title':'مستوى متوسط: JavaScript'},
    ]
    from flask import jsonify
    return jsonify(courses)

if __name__ == '__main__':
    app.run(debug=True)
