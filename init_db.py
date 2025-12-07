import sqlite3
import os
from werkzeug.security import generate_password_hash

BASE_DIR = os.path.dirname(__file__)
DB_PATH = os.path.join(BASE_DIR, 'site.db')

ADMIN_USERNAME = 'admin'
ADMIN_PASSWORD = 'rt45rots#'  # تغيير كلمة المرور موصى به بعد الإعداد

schema = '''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL DEFAULT 'user'
);

CREATE TABLE IF NOT EXISTS courses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    lang_key TEXT NOT NULL,
    title TEXT NOT NULL,
    level TEXT NOT NULL,
    content TEXT
);

CREATE TABLE IF NOT EXISTS progress (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    course_id INTEGER NOT NULL,
    completed INTEGER DEFAULT 0,
    FOREIGN KEY(user_id) REFERENCES users(id),
    FOREIGN KEY(course_id) REFERENCES courses(id)
);
'''

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()
cur.executescript(schema)

# Create admin if not exists
cur.execute('SELECT id FROM users WHERE username = ?', (ADMIN_USERNAME,))
row = cur.fetchone()
if row is None:
    pw_hash = generate_password_hash(ADMIN_PASSWORD)
    cur.execute('INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)', (ADMIN_USERNAME, pw_hash, 'admin'))
    print('تم إنشاء حساب المشرف ->', ADMIN_USERNAME)
else:
    print('حساب المشرف موجود بالفعل.')

conn.commit()
conn.close()
print('قاعدة البيانات مُهيأة في', DB_PATH)
