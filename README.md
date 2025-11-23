# تشخیص و پیش‌بینی افسردگی در دانشجویان با استفاده از یادگیری ماشین

این پروژه یک سیستم تشخیص و پیش‌بینی افسردگی در دانشجویان با استفاده از الگوریتم درخت تصمیم (Decision Tree) است. این پروژه با استفاده از Python و کتابخانه‌های یادگیری ماشین توسعه یافته است.

## 📋 فهرست مطالب

- [ویژگی‌ها](#ویژگی‌ها)
- [نیازمندی‌ها](#نیازمندی‌ها)
- [نصب](#نصب)
- [نحوه استفاده](#نحوه-استفاده)
- [ساختار پروژه](#ساختار-پروژه)
- [خروجی‌های پروژه](#خروجی‌های-پروژه)
- [مشارکت](#مشارکت)
- [مجوز](#مجوز)

## ✨ ویژگی‌ها

- 🔍 **تحلیل جامع داده‌ها**: تحلیل بیش از 27,000 نمونه دانشجویی
- 📊 **تجسم داده‌ها**: تولید نمودارها و جداول متعدد برای درک بهتر داده‌ها
- 🤖 **مدل یادگیری ماشین**: استفاده از الگوریتم درخت تصمیم برای پیش‌بینی
- 📈 **تحلیل اهمیت ویژگی‌ها**: شناسایی مهم‌ترین عوامل مؤثر بر افسردگی
- 📝 **مقاله کامل**: شامل مقاله فارسی با پیشینه پژوهش و تحلیل نتایج

## 🔧 نیازمندی‌ها

برای اجرای این پروژه، نیاز به موارد زیر دارید:

- Python 3.8 یا بالاتر
- pip (مدیر بسته Python)

### کتابخانه‌های مورد نیاز

- pandas >= 1.5.0
- numpy >= 1.23.0
- matplotlib >= 3.6.0
- seaborn >= 0.12.0
- scikit-learn >= 1.2.0

## 📦 نصب

### 1. کلون کردن مخزن

```bash
git clone https://github.com/YOUR_USERNAME/student-depression-detection.git
cd student-depression-detection
```

### 2. ایجاد محیط مجازی (Virtual Environment)

**روش 1: استفاده از venv (پیشنهادی)**

```bash
python3 -m venv venv
```

**روش 2: استفاده از virtualenv**

```bash
pip install virtualenv
virtualenv venv
```

### 3. فعال‌سازی محیط مجازی

**در Linux/Mac:**
```bash
source venv/bin/activate
```

**در Windows:**
```bash
venv\Scripts\activate
```

### 4. نصب کتابخانه‌ها

```bash
pip install -r requirements.txt
```

یا در صورت عدم وجود فایل requirements.txt:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

## 🚀 نحوه استفاده

### روش 1: اجرای مستقیم

```bash
python depression_detection.py
```

### روش 2: استفاده از اسکریپت (Linux/Mac)

```bash
chmod +x run.sh
./run.sh
```

### روش 3: اجرا در محیط مجازی

```bash
source venv/bin/activate  # یا venv\Scripts\activate در Windows
python depression_detection.py
```

## 📁 ساختار پروژه

```
student-depression-detection/
│
├── depression_detection.py          # کد اصلی پروژه
├── Student Depression Dataset.csv   # مجموعه داده
├── requirements.txt                 # لیست کتابخانه‌های مورد نیاز
├── README.md                        # این فایل
├── README_FA.md                     # راهنمای فارسی (راهنمای قدیمی)
├── article.md                       # مقاله کامل پروژه
├── run.sh                           # اسکریپت اجرا (Linux/Mac)
│
├── literature/                      # مقالات مرتبط
│   ├── [10 فایل PDF مقالات]
│   └── ...
│
└── [خروجی‌های تولید شده]
    ├── *.png                        # نمودارها
    └── *.csv                        # جداول آماری
```

## 📊 خروجی‌های پروژه

پس از اجرای پروژه، فایل‌های زیر تولید می‌شوند:

### نمودارهای مدل (Model Visualizations)

1. **decision_tree.png** - نمایش درخت تصمیم آموزش دیده
2. **feature_importance.png** - اهمیت نسبی ویژگی‌های مختلف
3. **confusion_matrix.png** - ماتریس درهم‌ریختگی مدل
4. **class_distribution.png** - توزیع کلاس‌های افسردگی

### نمودارهای تحلیل داده (Data Analysis Visualizations)

5. **correlation_matrix.png** - ماتریس همبستگی بین متغیرها
6. **age_distribution.png** - توزیع سن بر اساس وضعیت افسردگی
7. **gender_depression.png** - مقایسه افسردگی بین زنان و مردان
8. **cgpa_distribution.png** - توزیع معدل بر اساس وضعیت افسردگی
9. **academic_pressure_depression.png** - رابطه فشار تحصیلی و افسردگی
10. **sleep_duration.png** - رابطه مدت زمان خواب و افسردگی

### جداول آماری (Statistical Tables)

11. **summary_statistics.csv** - آمار توصیفی متغیرهای اصلی
12. **depression_cross_tabulation.csv** - جدول متقاطع برای تحلیل روابط

## 📖 توضیحات کد

### بخش‌های اصلی کد

1. **بارگذاری داده‌ها**: خواندن فایل CSV و نمایش اطلاعات اولیه
2. **پیش‌پردازش**: حذف داده‌های گمشده و تبدیل متغیرهای کیفی به کمی
3. **تقسیم داده‌ها**: تقسیم به مجموعه آموزشی (80%) و آزمایشی (20%)
4. **آموزش مدل**: آموزش مدل درخت تصمیم با پارامترهای بهینه
5. **ارزیابی مدل**: محاسبه دقت و سایر معیارهای ارزیابی
6. **تجسم نتایج**: تولید نمودارها و جداول

### پارامترهای مدل

```python
model = DecisionTreeClassifier(
    max_depth=4,              # حداکثر عمق درخت
    min_samples_split=20,     # حداقل نمونه برای تقسیم
    random_state=42           # برای تکرارپذیری نتایج
)
```

## 🔍 تحلیل نتایج

### مهم‌ترین عوامل مؤثر بر افسردگی

بر اساس تحلیل اهمیت ویژگی‌ها، مهم‌ترین عوامل عبارتند از:

1. **فشار تحصیلی** - مهم‌ترین عامل پیش‌بینی کننده
2. **مدت زمان خواب** - خواب ناکافی خطر افسردگی را افزایش می‌دهد
3. **معدل (CGPA)** - عملکرد تحصیلی با سلامت روان ارتباط دارد
4. **استرس مالی** - مشکلات مالی تأثیر قابل توجهی دارند
5. **سابقه خانوادگی** - وجود سابقه بیماری روانی در خانواده

## 📝 مقاله

مقاله کامل این پروژه در فایل `article.md` موجود است که شامل:

- چکیده
- مقدمه
- پیشینه پژوهش (با استفاده از 10 مقاله مرتبط)
- روش‌شناسی
- نتایج و تحلیل
- بحث و نتیجه‌گیری
- مراجع

## ⚠️ نکات مهم

- **مجموعه داده**: فایل `Student Depression Dataset.csv` باید در همان پوشه کد اصلی باشد
- **محیط مجازی**: توصیه می‌شود از محیط مجازی استفاده کنید تا از تداخل با سایر پروژه‌ها جلوگیری شود
- **نمودارها**: همه نمودارها به صورت PNG با کیفیت بالا ذخیره می‌شوند
- **داده‌های خروجی**: فایل‌های CSV خروجی را می‌توانید با Excel یا Google Sheets باز کنید

## 🐛 رفع مشکلات

### مشکل: ModuleNotFoundError

**راه حل:**
```bash
pip install -r requirements.txt
```

### مشکل: FileNotFoundError برای فایل CSV

**راه حل:** مطمئن شوید فایل `Student Depression Dataset.csv` در همان پوشه `depression_detection.py` است.

### مشکل: نمودارها نمایش داده نمی‌شوند

**راه حل:** اگر از محیط سرور استفاده می‌کنید، ممکن است نیاز به تنظیم backend برای matplotlib داشته باشید:
```python
import matplotlib
matplotlib.use('Agg')
```

## 🤝 مشارکت

مشارکت‌ها، پیشنهادات و گزارش باگ‌ها خوش‌آمد هستند! لطفاً:

1. این مخزن را Fork کنید
2. یک شاخه جدید ایجاد کنید (`git checkout -b feature/AmazingFeature`)
3. تغییرات خود را Commit کنید (`git commit -m 'Add some AmazingFeature'`)
4. به شاخه Push کنید (`git push origin feature/AmazingFeature`)
5. یک Pull Request باز کنید

## 📄 مجوز

این پروژه تحت مجوز MIT منتشر شده است. برای جزئیات بیشتر فایل `LICENSE` را ببینید.

## 👤 نویسنده

- **نام شما** - [GitHub](https://github.com/YOUR_USERNAME)

## 🙏 تشکر

- از پلتفرم [Kaggle](https://www.kaggle.com/datasets/hopesb/student-depression-dataset) برای ارائه مجموعه داده
- از تمام محققانی که مقالات مرتبط را منتشر کرده‌اند

## 📚 منابع

- [scikit-learn Documentation](https://scikit-learn.org/stable/)
- [pandas Documentation](https://pandas.pydata.org/docs/)
- [matplotlib Documentation](https://matplotlib.org/stable/contents.html)

## 📧 تماس

برای سوالات یا پیشنهادات، می‌توانید یک Issue در GitHub باز کنید.

---

⭐ اگر این پروژه برای شما مفید بود، لطفاً یک ستاره به آن بدهید!

