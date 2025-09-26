import sqlite3

# اسم قاعدة البيانات
DB_NAME = "users.db"

# الاتصال بقاعدة البيانات (لو مش موجودة هيعملها)
conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()

# إنشاء جدول المستخدمين
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
)
""")

# إدخال مستخدم افتراضي للتجربة
# هنا كلمة المرور هي البريد الإلكتروني (مثال)
cursor.execute(
    "INSERT OR IGNORE INTO users (username, password) VALUES (?, ?)",
    ("gerges", "01030650770"),
)

# حفظ التغييرات
conn.commit()
conn.close()

