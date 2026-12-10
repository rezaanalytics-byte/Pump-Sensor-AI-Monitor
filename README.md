<img width="748" height="451" alt="image" src="https://github.com/user-attachments/assets/211b7204-e095-4a6e-9f2f-d76809b73ec5" /># 🔧 سیستم هوشمند پایش پمپ (Pump Sensor AI Monitor)

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![XGBoost](https://img.shields.io/badge/XGBoost-Latest-green.svg)](https://xgboost.readthedocs.io/)
[![PyQt5](https://img.shields.io/badge/PyQt5-5.15+-orange.svg)](https://www.riverbankcomputing.com/software/pyqt/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

سیستم هوشمند پایش پمپ صنعتی با قابلیت تشخیص خرابی و پیشنهاد بهینه‌سازی سنسورها با استفاده از یادگیری ماشین (XGBoost) و رابط کاربری دسکتاپ (PyQt5).

---

## 📖 درباره پروژه

این پروژه یک سیستم کامل برای پایش وضعیت پمپ‌های صنعتی است که با استفاده از داده‌های سنسورها، وضعیت پمپ را به صورت بلادرنگ تحلیل می‌کند و در صورت تشخیص خرابی، پیشنهادات عملی برای بهبود وضعیت ارائه می‌دهد.

### ویژگی‌های کلیدی:
- 🎯 **دقت بالا:** 99.70% Accuracy و 0.9778 F1-Score
- ⚡ **سریع و سبک:** استفاده از فقط 3 سنسور اصلی به جای 52 سنسور
- 🖥️ **رابط کاربری ساده:** طراحی شده برای اپراتورهای غیرمتخصص
- 💡 **پیشنهادات هوشمند:** راهنمایی گام‌به‌گام برای بهبود وضعیت
- 🤖 **مدل بهینه‌شده:** Hyperparameter Tuning با GridSearchCV

---

## 🚀 نصب و راه‌اندازی

### پیش‌نیازها:
- Python 3.8 یا بالاتر
- Git

### مراحل نصب:

1. **کلون کردن پروژه:**
```bash
git clone https://github.com/YOUR_USERNAME/Pump-Sensor-AI-Monitor.git
cd Pump-Sensor-AI-Monitor


ساخت محیط مجازی (اختیاری ولی توصیه‌شده):

python -m venv venv
venv\Scripts\activate  # در ویندوز

نصب کتابخانه‌ها:
pip install -r requirements.txt

آموزش مدل:

python train.py

اجرای برنامه:

python app.py



📊 نحوه استفاده

1. وارد کردن مقادیر سنسورها:
سه مقدار سنسور اصلی (sensor_04, sensor_10, sensor_11) را از نمایشگر پمپ بخوانید و در کادرهای مربوطه وارد کنید
.
2. بررسی وضعیت:
روی دکمه "🔍 بررسی وضعیت پمپ" کلیک کنید تا وضعیت فعلی پمپ (سالم/خراب) نمایش داده شود
.
3. دریافت پیشنهادات بهبود:
اگر پمپ در وضعیت غیرعادی باشد، روی دکمه "💡 پیشنهاد بهبود" کلیک کنید تا راهنمایی‌های لازم برای بهبود وضعیت نمایش داده شود

🧪 نمونه تست

حالت سالم (NORMAL):

sensor_04: 627.31
sensor_10: 40.76
sensor_11: 40.63

نتیجه: ✅ پمپ در وضعیت کاملاً سالم است

حالت خراب (ABNORMAL):
sensor_04: 203.96
sensor_10: 1.48
sensor_11: 0.20
نتیجه: ⚠️ پمپ در وضعیت غیرعادی است. دکمه "پیشنهاد بهبود" را بزنید.

🏗️ ساختار پروژه

Pump-Sensor-AI-Monitor/
├── data/                   # دیتاست خام (به صورت خودکار دانلود می‌شود)
├── models/                 # مدل آموزش‌دیده (فایل .joblib)
├── train.py                # اسکریپت آموزش و بهینه‌سازی مدل
├── app.py                  # رابط کاربری PyQt5
├── requirements.txt        # پیش‌نیازهای پایتون
├── .gitignore              # فایل‌های مستثنی از Git
└── README.md               # مستندات پروژه

🔬 جزئیات فنی

مدل هوش مصنوعی:
الگوریتم: XGBoost Classifier
بهینه‌سازی: GridSearchCV برای یافتن بهترین Hyperparameters
معیار ارزیابی: F1-Score (برای داده‌های نامتوازن)
ویژگی‌ها: فقط 3 سنسور اصلی از 52 سنسور (Feature Selection)

بهترین پارامترهای مدل:
{
    'learning_rate': 0.1,
    'max_depth': 7,
    'n_estimators': 300,
    'subsample': 0.8
}


نتایج ارزیابی:

Accuracy: 99.70%
F1-Score: 0.9778
AUC: 1.0000

📸 تصاویر

رابط کاربری

<img width="576" height="465" alt="image" src="https://github.com/user-attachments/assets/65f64f14-0f0a-4d01-850d-8e30a2b7bd27" />


🤝 مشارکت
مشارکت‌ها همیشه خوش‌آمد هستند! اگر ایده یا پیشنهادی دارید، لطفاً یک Issue باز کنید یا Pull Request بفرستید.


📄 مجوز
این پروژه تحت مجوز MIT منتشر شده است. برای جزئیات بیشتر به فایل LICENSE مراجعه کنید.
👨‍💻 نویسنده
Reza 
GitHub: @rezamousavi1


🙏 قدردانی
دیتاست: Pump Sensor Data از Kaggle
کتابخانه‌ها: XGBoost, scikit-learn, PyQt5







