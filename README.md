# 🎬 أداة الريلز القرآنية الاحترافية
## Quran Reels Generator - Professional Edition

<div align="center">

![Version](https://img.shields.io/badge/version-1.0.0-gold)
![Python](https://img.shields.io/badge/python-3.8+-blue)
![License](https://img.shields.io/badge/license-Free-green)
![Status](https://img.shields.io/badge/status-active-success)

**أداة احترافية لإنشاء ريلز قرآنية بجودة عالية مع ترجمة إنجليزية ورفع تلقائي إلى Google Drive**

[Features](#-المميزات) • [Installation](#-التثبيت) • [Usage](#-الاستخدام) • [Configuration](#-الإعداد) • [Support](#-الدعم)

</div>

---

## 📋 جدول المحتويات

- [نظرة عامة](#-نظرة-عامة)
- [المميزات](#-المميزات)
- [المتطلبات](#-المتطلبات)
- [التثبيت](#-التثبيت)
- [الإعداد](#-الإعداد)
- [الاستخدام](#-الاستخدام)
- [الأسئلة الشائعة](#-الأسئلة-الشائعة)
- [استكشاف الأخطاء](#-استكشاف-الأخطاء)
- [المساهمة](#-المساهمة)
- [الترخيص](#-الترخيص)
- [الدعم](#-الدعم)

---

## 🌟 نظرة عامة

**أداة الريلز القرآنية الاحترافية** هي مشروع مفتوح المصدر يهدف إلى تسهيل إنشاء فيديوهات قرآنية احترافية (ريلز) بجودة عالية. الأداة مصممة خصيصاً للعمل على بيئة Linux (Google Cloud Console, GitHub Codespaces) وتدعم الرفع التلقائي إلى Google Drive.

### ✨ لماذا هذه الأداة؟

- ✅ **سهلة الاستخدام** - واجهة عصرية وبسيطة
- ✅ **جودة احترافية** - فيديوهات بدقة 1080p
- ✅ **ترجمات متعددة** - دعم 3 ترجمات إنجليزية
- ✅ **رفع تلقائي** - تكامل مباشر مع Google Drive
- ✅ **مجانية تماماً** - بدون تكاليف أو اشتراكات
- ✅ **صدقة جارية** - شارك الخير مع الآخرين

---

## 🎯 المميزات

### 🎬 مميزات الفيديو

- **جودة عالية**: فيديوهات بدقة 1080p Full HD
- **نسب عرض متعددة**:
  - 9:16 (ريلز/تيك توك/شورتس)
  - 16:9 (يوتيوب)
  - 1:1 (إنستجرام)
- **ترجمات إنجليزية**: 3 خيارات (Sahih International, Dr. Khattab, Pickthall)
- **خلفيات متنوعة**: طبيعة، مساجد، أنماط إسلامية
- **علامة مائية**: قابلة للتخصيص
- **تأثيرات نصية**: حدود ذهبية، ظلال، تلاشي سلس
- **11 قارئ**: اختر من أشهر القراء

### ⚙️ مميزات تقنية

- **نظام Cache ذكي**: يوفر 80% من وقت التحميل
- **Google Drive Integration**: رفع تلقائي بدون OAuth
- **Progress Tracking**: متابعة دقيقة للتقدم في الوقت الفعلي
- **Batch Processing**: إنشاء عدة فيديوهات دفعة واحدة
- **Error Handling**: معالجة أخطاء احترافية مع إعادة محاولة تلقائية
- **Logging شامل**: سجلات مفصلة لكل عملية

### 🎨 واجهة المستخدم

- **تصميم مودرن**: ألوان إسلامية راقية
- **Dark/Light Mode**: تبديل سلس بين الوضعين
- **Dashboard**: إحصائيات مباشرة
- **Quick Actions**: أزرار سريعة للسور الشائعة
- **Responsive**: يعمل على جميع الأجهزة
- **Animations**: تأثيرات حركية جميلة

---

## 💻 المتطلبات

### متطلبات النظام

- **نظام التشغيل**: Linux (Ubuntu 20.04+, Debian 11+)
- **Python**: 3.8 أو أحدث
- **RAM**: 2GB كحد أدنى (4GB موصى به)
- **Storage**: 5GB مساحة فارغة
- **الإنترنت**: اتصال مستقر

### البرامج المطلوبة

```bash
- Python 3.8+
- FFmpeg (latest)
- ImageMagick 7.0+
- pip (Python package manager)
```

---

## 🚀 التثبيت

### الخطوة 1: تحديث النظام

```bash
sudo apt-get update
sudo apt-get upgrade -y
```

### الخطوة 2: تثبيت المتطلبات الأساسية

```bash
# تثبيت Python و pip
sudo apt-get install -y python3 python3-pip

# تثبيت FFmpeg
sudo apt-get install -y ffmpeg

# تثبيت ImageMagick
sudo apt-get install -y imagemagick

# التحقق من التثبيت
python3 --version
ffmpeg -version
convert --version
```

### الخطوة 3: تحميل المشروع

```bash
# استنساخ المشروع (أو تحميل الملفات يدوياً)
mkdir quran-reels
cd quran-reels

# وضع الملفات: quran.py, index.html, apps-script.js
```

### الخطوة 4: تثبيت مكتبات Python

```bash
# تثبيت المكتبات المطلوبة
pip3 install flask==3.0.0
pip3 install flask-cors==4.0.0
pip3 install moviepy==1.0.3
pip3 install pillow==10.1.0
pip3 install requests==2.31.0
pip3 install python-dotenv==1.0.0
pip3 install pydub==0.25.1
```

أو استخدم ملف requirements.txt (إذا كان متوفراً):

```bash
pip3 install -r requirements.txt
```

### الخطوة 5: تحميل الخلفيات والخطوط

#### الخلفيات (Backgrounds):

```bash
# إنشاء المجلدات
mkdir -p backgrounds/nature
mkdir -p backgrounds/mosques
mkdir -p backgrounds/patterns

# تحميل خلفيات الطبيعة
cd backgrounds/nature
# ضع هنا ملفات فيديو (.mp4) للطبيعة (سماء، بحر، جبال)
# يمكنك استخدام مواقع مثل Pexels أو Pixabay

cd ../mosques
# ضع هنا فيديوهات المساجد

cd ../patterns
# ضع هنا فيديوهات الأنماط الإسلامية

cd ../..
```

**روابط مقترحة للخلفيات**:
- [Pexels Videos](https://www.pexels.com/videos/)
- [Pixabay Videos](https://pixabay.com/videos/)
- [Videvo](https://www.videvo.net/)

#### الخطوط (Fonts):

```bash
# إنشاء مجلد الخطوط
mkdir -p fonts

cd fonts

# تحميل خط Amiri
wget https://github.com/aliftype/amiri/releases/download/0.113/Amiri-0.113.zip
unzip Amiri-0.113.zip
mv Amiri-*.ttf .

# تحميل خط Cairo
wget https://github.com/Gue3bara/Cairo/releases/download/2.1.5/Cairo-v2.1.5.zip
unzip Cairo-v2.1.5.zip
mv Cairo-*.ttf .

# تنظيف
rm *.zip

cd ..
```

---

## ⚙️ الإعداد

### 1. إعداد Google Apps Script

#### خطوات التفصيلية:

1. **افتح Google Apps Script**:
   - اذهب إلى: https://script.google.com/
   - سجل الدخول بحساب Google

2. **إنشاء مشروع جديد**:
   - اضغط على "New Project"
   - سمّ المشروع: "Quran Reels Uploader"

3. **لصق الكود**:
   - احذف الكود الافتراضي
   - افتح ملف `apps-script.js`
   - انسخ كل المحتوى
   - الصقه في محرر Google Apps Script

4. **حفظ المشروع**:
   - اضغط على أيقونة الحفظ (💾)
   - أو Ctrl+S

5. **النشر (Deploy)**:
   - اضغط على **Deploy** ← **New Deployment**
   - اختر Type: **Web App**
   - الإعدادات:
     - Description: `Quran Reels Video Uploader`
     - Execute as: **Me** (بريدك الإلكتروني)
     - Who has access: **Anyone**
   - اضغط **Deploy**

6. **منح الأذونات**:
   - سيظهر تحذير أمني
   - اضغط **Review Permissions**
   - اختر حسابك
   - اضغط **Advanced** ← **Go to [Project Name] (unsafe)**
   - اضغط **Allow**

7. **نسخ Web App URL**:
   - بعد النشر، انسخ **Web App URL**
   - سيكون بهذا الشكل:
     ```
     https://script.google.com/macros/s/AKfycbx.../exec
     ```

### 2. إعداد ملف .env

```bash
# إنشاء ملف .env
nano .env
```

أضف المحتوى التالي:

```env
# Google Apps Script Web App URL
GOOGLE_APPS_SCRIPT_URL=https://script.google.com/macros/s/YOUR_SCRIPT_ID/exec

# Optional Settings
WATERMARK_TEXT=@YourChannel
DEFAULT_RESOLUTION=1080
CACHE_ENABLED=true
```

احفظ الملف: `Ctrl+X` ثم `Y` ثم `Enter`

### 3. إعداد الأذونات

```bash
# جعل quran.py قابل للتنفيذ
chmod +x quran.py

# التحقق من الأذونات
ls -la
```

---

## 🎮 الاستخدام

### تشغيل الخادم

```bash
# تشغيل الخادم
python3 quran.py
```

سترى رسالة:

```
==========================================
🎬 Quran Reels Generator - Professional Edition
==========================================
📁 Base Directory: /path/to/quran-reels
🎨 Backgrounds: /path/to/backgrounds
✍️  Fonts: /path/to/fonts
💾 Cache: /path/to/cache
📹 Outputs: /path/to/outputs
==========================================
🚀 Starting Flask server...
🌐 Open: http://localhost:5000
==========================================
```

### فتح الواجهة

1. **على نفس الجهاز**:
   ```
   http://localhost:5000
   ```

2. **من جهاز آخر** (نفس الشبكة):
   ```
   http://YOUR_IP:5000
   ```

3. **على Google Cloud** أو **GitHub Codespaces**:
   - استخدم الـ Port Forwarding
   - أو استخدم خدمة مثل ngrok:
   ```bash
   ngrok http 5000
   ```

### إنشاء فيديو

1. **اختر القارئ**: من قائمة 11 قارئ
2. **اختر الترجمة**: Sahih International أو غيرها
3. **اختر السورة**: من 1-114
4. **حدد الآيات**: آية البداية والنهاية
5. **اختر نسبة العرض**: 9:16، 16:9، أو 1:1
6. **اختر الخلفية**: طبيعة، مساجد، أو عشوائية
7. **تفعيل/تعطيل الترجمة**: حسب الحاجة
8. **أدخل العلامة المائية**: مثل @YourChannel
9. **اضغط "إنشاء الفيديو"**: وانتظر!

### استخدام الإجراءات السريعة

- **سورة كاملة**: يختار السورة بالكامل تلقائياً
- **أشهر الآيات**: آية الكرسي
- **آيات الصبر**: آيات الصبر من سورة البقرة
- **آيات الدعاء**: آيات الدعاء

---

## 📊 لوحة التحكم (Dashboard)

تعرض لوحة التحكم:

- **عدد الفيديوهات المنشأة**: إجمالي الفيديوهات
- **المساحة المستخدمة**: حجم الملفات بالـ MB
- **الملفات المحفوظة**: عدد الصوتيات في الـ Cache

---

## 🔧 الإعدادات المتقدمة

### تخصيص الألوان

يمكنك تغيير ثيم الألوان من واجهة المستخدم:
- ذهبي (افتراضي)
- أزرق
- أخضر
- بنفسجي
- وردي

### Dark/Light Mode

اضغط على أيقونة القمر/الشمس في الزاوية العلوية اليسرى للتبديل.

### تخصيص الخطوط

في ملف `quran.py`، يمكنك تغيير مسارات الخطوط:

```python
# في دالة create_text_overlay
arabic_font = str(FONTS_DIR / "Amiri-Bold.ttf")
english_font = str(FONTS_DIR / "Cairo-Regular.ttf")
```

### تخصيص الخلفيات

ضع ملفات الفيديو (.mp4) في:
- `backgrounds/nature/` - للطبيعة
- `backgrounds/mosques/` - للمساجد
- `backgrounds/patterns/` - للأنماط الإسلامية

---

## ❓ الأسئلة الشائعة

### 1. هل الأداة مجانية؟

نعم، تماماً! الأداة مفتوحة المصدر ومجانية للاستخدام الشخصي.

### 2. هل أحتاج إلى حساب Google Cloud؟

لا، فقط حساب Google عادي لاستخدام Google Drive.

### 3. كم يستغرق إنشاء فيديو؟

- فيديو واحد (5-7 آيات): 2-3 دقائق
- سورة كاملة: يعتمد على عدد الآيات

### 4. هل يمكنني استخدامها على Windows؟

الأداة مصممة للـ Linux، لكن يمكن تشغيلها على Windows باستخدام WSL2 أو Docker.

### 5. أين تُحفظ الفيديوهات؟

- محلياً: في `outputs/videos/`
- Google Drive: في `quran/[اسم السورة]/`

### 6. هل يمكنني تعطيل الرفع إلى Google Drive؟

نعم، فقط لا تضع `GOOGLE_APPS_SCRIPT_URL` في ملف `.env`.

### 7. كيف أمسح الـ Cache؟

من المتصفح، استخدم زر "Clear Cache" في لوحة التحكم (قريباً)، أو:

```bash
rm -rf cache/audio/*
rm -rf cache/text_*/*
```

### 8. هل يمكنني تغيير جودة الفيديو؟

حالياً الجودة ثابتة على 1080p. لتغييرها، عدّل في `quran.py`:

```python
ASPECT_RATIOS = {
    'reels': (720, 1280),  # 720p بدلاً من 1080p
    # ...
}
```

---

## 🐛 استكشاف الأخطاء

### خطأ: "Failed to download audio"

**الحل**:
1. تحقق من اتصال الإنترنت
2. جرب قارئ آخر
3. انتظر قليلاً وحاول مرة أخرى

### خطأ: "MoviePy error"

**الحل**:
```bash
# تحقق من FFmpeg
ffmpeg -version

# أعد التثبيت إذا لزم الأمر
sudo apt-get install --reinstall ffmpeg
```

### خطأ: "Failed to upload to Drive"

**الحل**:
1. تحقق من `GOOGLE_APPS_SCRIPT_URL` في `.env`
2. تأكد من نشر Apps Script بشكل صحيح
3. تحقق من أذونات Apps Script

### الخادم لا يعمل

**الحل**:
```bash
# تحقق من المنفذ
netstat -tuln | grep 5000

# إذا كان مشغولاً، استخدم منفذ آخر
python3 quran.py --port 8000
```

### خطأ: "No background videos found"

**الحل**:
```bash
# تحقق من وجود الخلفيات
ls backgrounds/nature/
ls backgrounds/mosques/
ls backgrounds/patterns/

# تأكد من أن الملفات بصيغة .mp4
```

### الخطوط لا تعمل

**الحل**:
```bash
# تحقق من وجود الخطوط
ls fonts/

# يجب أن ترى:
# Amiri-Bold.ttf
# Amiri-Regular.ttf
# Cairo-Bold.ttf
# Cairo-Regular.ttf

# أعد تحميلها إذا لزم الأمر
```

---

## 🤝 المساهمة

نرحب بمساهماتكم! إليك كيفية المساهمة:

1. Fork المشروع
2. إنشاء فرع جديد (`git checkout -b feature/AmazingFeature`)
3. Commit تغييراتك (`git commit -m 'Add some AmazingFeature'`)
4. Push إلى الفرع (`git push origin feature/AmazingFeature`)
5. فتح Pull Request

### أفكار للتطوير:

- [ ] دعم لغات أخرى (فرنسي، أردو، إلخ)
- [ ] تأثيرات فيديو إضافية
- [ ] تكامل مع YouTube API للرفع المباشر
- [ ] تطبيق موبايل
- [ ] دعم Windows

---

## 📄 الترخيص

هذا المشروع مفتوح المصدر ومجاني للاستخدام الشخصي والتعليمي.

**لا يجوز**:
- بيع المشروع
- استخدامه لأغراض تجارية دون إذن

**يجوز**:
- الاستخدام الشخصي
- التعديل والتطوير
- المشاركة مع الآخرين
- استخدامه في المشاريع التعليمية

---

## 💝 الدعم

### وسائل التواصل

- **YouTube**: [@arabianAiSchool](https://youtube.com/@arabianAiSchool/)
- **Instagram**: [@arabianaischool](https://www.instagram.com/arabianaischool)
- **Twitter**: [@arabianaischool](https://twitter.com/arabianaischool)
- **Facebook**: [arabianaischool](https://www.facebook.com/arabianaischool)

### الإبلاغ عن مشكلة

إذا واجهت أي مشكلة:
1. تحقق من [الأسئلة الشائعة](#-الأسئلة-الشائعة)
2. راجع [استكشاف الأخطاء](#-استكشاف-الأخطاء)
3. تواصل معنا عبر وسائل التواصل

---

## 🤲 دعاء

**اللهم اجعل هذا العمل خالصاً لوجهك الكريم، وصدقة جارية لنا ولوالدينا والمسلمين أجمعين.**

**اللهم انفع به وبارك فيه واجعله في ميزان حسناتنا يوم القيامة.**

**آمين يا رب العالمين** 🤲

---

## 📌 ملاحظات إضافية

### الأداء

- **الذاكرة**: يستهلك حوالي 500MB - 1GB RAM
- **المعالج**: يفضل معالج متعدد النوى
- **التخزين**: يحتاج 5GB على الأقل

### الأمان

- لا تشارك ملف `.env` مع أحد
- احفظ نسخة احتياطية من `apps-script.js`
- غيّر `WATERMARK_TEXT` لقناتك

### التحديثات

للحصول على آخر التحديثات:
```bash
# تحديث المكتبات
pip3 install --upgrade flask moviepy pillow requests

# تحقق من الإصدارات
pip3 list | grep -E "flask|moviepy|pillow|requests"
```

---

<div align="center">

## ⭐ إذا أعجبك المشروع، لا تنسى النجمة! ⭐

**تم التطوير بـ ❤️ بواسطة Arabian AI School**

**صدقة جارية | © 2024 جميع الحقوق محفوظة**

---

### 🌙 بارك الله فيكم

</div>
