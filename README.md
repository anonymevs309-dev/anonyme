# LearnHub - منصة تعليم البرمجة (نسخة محلية)

هذه نسخة مبدئية لموقع تعليمي متكامل باستخدام Flask وSQLite. التصميم مظلم مع تأثيرات Matrix ولمسات حمراء.

الميزات:
- دورات متعددة اللغات (HTML, CSS, JavaScript, Python, Java, C++, Kotlin)
- تقسيم مستويات: مبتدئ، متوسط، متقدم
- لوحة تحكم للمستخدمين والمشرف
- حساب مشرف مبدئي: `admin` / `rt45rots#` (غيّر كلمة المرور بعد التثبيت)

تشغيل محلي (PowerShell على Windows):

```powershell
cd "c:\Users\frfix\Desktop\APK"
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python init_db.py
python app.py
```

ثم افتح: http://127.0.0.1:5000

نصائح أمنية:
- غير `app.config['SECRET_KEY']` قبل النشر.
- أنصح بتغيير كلمة مرور المشرف فوراً.

هذا المشروع هو نقطة بداية — يمكن توسيع الكثير: رفع المحتوى إلى DB، إضافة 2FA، رفع واجهة إدارة متقدمة، تسجيل الدورات، تتبع التقدّم بدقة، إلخ.
