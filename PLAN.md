# 🎬 خطة مشروع الريلز الدينية الاحترافية
## Quran Reels Generator - Professional Edition

---

## 📋 نظرة عامة (Overview)

مشروع احترافي لإنشاء فيديوهات قرآنية (ريلز) بجودة عالية، مع تكامل كامل مع Google Drive للرفع التلقائي.

### 🎯 الهدف الأساسي:
- إنشاء ريلز قرآنية احترافية بجودة 1080p
- دعم ترجمات إنجليزية متعددة
- رفع تلقائي إلى Google Drive
- واجهة مستخدم عصرية وسهلة الاستخدام
- تحسين الأداء مع نظام Cache

---

## ✨ المميزات المؤكدة (Confirmed Features)

### 🎬 مميزات الفيديو:
1. ✅ **ترجمة إنجليزية** - 3 خيارات:
   - Sahih International
   - Dr. Mustafa Khattab (The Clear Quran)
   - Pickthall

2. ✅ **Aspect Ratios متعددة**:
   - 9:16 (1080x1920) - للريلز/تيك توك/شورتس
   - 16:9 (1920x1080) - ليوتيوب
   - 1:1 (1080x1080) - لإنستجرام

3. ✅ **خلفيات متنوعة**:
   - طبيعة (Nature): سماء، بحر، جبال، غابات
   - مساجد (Mosques): الحرم، المسجد النبوي، الأقصى
   - أنماط إسلامية (Islamic Patterns): زخارف هندسية

4. ✅ **Watermark/Logo** قابل للتخصيص:
   - نص قابل للتعديل
   - موقع قابل للتغيير
   - خط وحجم قابل للتخصيص

5. ✅ **تأثيرات النص المتقدمة**:
   - Fade In/Out سلس
   - تظليل الكلمات مع القراءة (Karaoke Style)
   - حدود ذهبية حول النص
   - ظلال ناعمة (Soft Shadows)
   - تحكم في الخطوط والأحجام

6. ✅ **جودة ثابتة**: 1080p (Full HD)

---

### ⚙️ المميزات التقنية:

1. ✅ **Google Drive Integration**:
   - رفع تلقائي عبر Apps Script Web App
   - **بدون OAuth** - فقط URL
   - إنشاء مجلد "quran" تلقائياً
   - تنظيم الملفات حسب السورة: `quran/البقرة/`, `quran/آل_عمران/`
   - حفظ metadata للفيديوهات

2. ✅ **نظام Cache ذكي**:
   - حفظ الصوتيات المحملة
   - حفظ النصوص العربية
   - حفظ الترجمات الإنجليزية
   - تقليل استهلاك Bandwidth
   - تسريع الإنتاج

3. ✅ **Error Handling متقدم**:
   - إعادة المحاولة التلقائية (Auto-retry)
   - رسائل خطأ واضحة بالعربية
   - Fallback mechanisms
   - تسجيل شامل للأخطاء

4. ✅ **Progress Tracking دقيق**:
   - نسبة مئوية حقيقية للتقدم
   - وقت متوقع للإنجاز
   - سرعة المعالجة الحالية
   - تحديثات حية (Live Updates)

5. ✅ **Batch Processing**:
   - إنشاء عدة فيديوهات دفعة واحدة
   - قائمة انتظار (Queue System)
   - معالجة متتالية فعالة

6. ✅ **Logging شامل**:
   - سجلات مفصلة لكل عملية
   - تتبع الأخطاء والنجاحات
   - إحصائيات الأداء

---

### 🎨 واجهة المستخدم:

1. ✅ **تصميم مودرن**:
   - ألوان إسلامية راقية (ذهبي، أزرق داكن)
   - خطوط عربية جميلة
   - أيقونات واضحة
   - Animations سلسة

2. ✅ **Live Preview**:
   - معاينة الإعدادات قبل الإنشاء
   - عرض مثال للنص
   - معاينة الخلفية المختارة

3. ✅ **لوحة تحكم (Dashboard)**:
   - عدد الفيديوهات المنشأة
   - آخر فيديو تم إنشاؤه
   - المساحة المستخدمة
   - إحصائيات الاستخدام

4. ✅ **قوائم جاهزة (Quick Actions)**:
   - سورة كاملة
   - أشهر 10 آيات
   - آيات التسبيح
   - آيات الدعاء
   - آيات الرحمة
   - آيات الصبر

5. ✅ **Dark/Light Mode**:
   - تبديل سلس بين الوضعين
   - حفظ التفضيلات

6. ✅ **Theme Customization**:
   - 5 ثيمات إسلامية جاهزة
   - تخصيص الألوان
   - تخصيص الخطوط

7. ✅ **Responsive Design**:
   - يعمل على الموبايل
   - يعمل على التابلت
   - يعمل على الديسكتوب

---

### 🔐 الأمان والموثوقية:

1. ✅ **Environment Variables**:
   - حماية الـ API Keys
   - إعدادات قابلة للتخصيص
   - ملف `.env` منفصل

2. ✅ **Rate Limiting**:
   - حماية الـ APIs من الاستخدام المفرط
   - تأخير ذكي بين الطلبات

3. ✅ **Validation**:
   - التحقق من المدخلات
   - منع القيم غير الصحيحة
   - رسائل تحذير واضحة

---

## ❌ المميزات المحذوفة (حسب الطلب):

- ❌ Intro/Outro مخصص
- ❌ عرض معلومات السورة بشكل منفصل
- ❌ Particles Effects (نجوم، ذهب متساقط)
- ❌ جودات تصدير متعددة (ثابتة على 1080p)
- ❌ قوالب جاهزة متعددة (قالب واحد احترافي)

---

## 🏗️ البنية التقنية (Architecture)

### **Backend (Python - Flask):**
```
quran.py
├── Flask Server (Port 5000)
├── Video Processing Engine (MoviePy)
├── API Integration Layer
│   ├── everyayah.com (Audio)
│   └── alquran.cloud (Text)
├── Cache Manager
├── Google Drive Uploader
└── Progress Tracker
```

### **Frontend (HTML/CSS/JS):**
```
index.html
├── Modern UI Components
├── Real-time Progress Monitoring
├── Settings Panel
├── Dashboard
└── Theme System
```

### **Google Integration:**
```
apps-script.js (Google Apps Script)
├── File Upload Handler
├── Folder Creation
├── Metadata Management
└── Response Handler
```

---

## 📂 هيكل المشروع (Project Structure)

```
quran-reels/
│
├── quran.py                 # 🐍 Backend Server + Video Processing
├── index.html               # 🎨 Frontend UI
├── apps-script.js           # ☁️ Google Drive Integration
│
├── .env                     # 🔐 Environment Variables (user creates)
├── .env.example             # 📝 Example Configuration
├── README.md                # 📖 Documentation
├── PLAN.md                  # 📋 This File
│
├── backgrounds/             # 🖼️ Video Backgrounds
│   ├── nature/
│   │   ├── sky_01.mp4
│   │   ├── ocean_01.mp4
│   │   └── mountains_01.mp4
│   ├── mosques/
│   │   ├── mecca_01.mp4
│   │   └── medina_01.mp4
│   └── patterns/
│       └── islamic_01.mp4
│
├── fonts/                   # ✍️ Arabic Fonts
│   ├── Amiri-Regular.ttf
│   ├── Amiri-Bold.ttf
│   ├── Cairo-Regular.ttf
│   └── Cairo-Bold.ttf
│
├── cache/                   # 💾 Cache Storage
│   ├── audio/
│   ├── text_arabic/
│   └── text_english/
│
├── outputs/                 # 📹 Generated Videos (temporary)
│   └── videos/
│
└── logs/                    # 📋 Log Files
    └── app.log
```

---

## 🔌 APIs المستخدمة

### 1. **everyayah.com** (Audio API)
- **Purpose**: تحميل الصوتيات القرآنية
- **Format**: MP3 64kbps
- **URL Pattern**: `https://everyayah.com/data/{reciter_id}/{surah:03d}{ayah:03d}.mp3`
- **Reciters**: 11 قارئ

### 2. **api.alquran.cloud** (Text API)
- **Purpose**: جلب النصوص العربية والترجمات
- **Endpoints**:
  - Arabic: `/v1/ayah/{surah}:{ayah}/quran-uthmani`
  - Translation: `/v1/ayah/{surah}:{ayah}/en.{edition}`
- **Editions**: 
  - `en.sahih` (Sahih International)
  - `en.pickthall` (Pickthall)
  - `en.khattab` (Dr. Mustafa Khattab)

### 3. **Google Apps Script Web App**
- **Purpose**: رفع الفيديوهات إلى Google Drive
- **Method**: POST
- **No OAuth Required**: يعمل بـ URL مباشر

---

## 🚀 سير العمل (Workflow)

### **عملية إنشاء الفيديو:**

```
1. المستخدم يختار الإعدادات
   ↓
2. إرسال الطلب إلى Backend
   ↓
3. التحقق من Cache
   ├─ موجود → استخدامه
   └─ غير موجود → تحميل جديد
   ↓
4. تحميل الصوت من everyayah.com
   ↓
5. جلب النص العربي والترجمة من alquran.cloud
   ↓
6. اختيار خلفية عشوائية
   ↓
7. معالجة الفيديو (MoviePy)
   ├─ دمج الخلفية
   ├─ إضافة النص العربي
   ├─ إضافة الترجمة
   ├─ إضافة Watermark
   └─ إضافة الصوت
   ↓
8. حفظ الفيديو محلياً
   ↓
9. رفع إلى Google Drive
   ↓
10. إرسال رابط الفيديو للمستخدم
    ↓
11. تنظيف الملفات المؤقتة
```

---

## 🎨 التصميم والألوان

### **Color Palette:**
```css
--primary-gold: #d4af37        /* ذهبي أساسي */
--primary-gold-light: #f4d06f  /* ذهبي فاتح */
--primary-gold-dark: #aa8a2e   /* ذهبي غامق */
--bg-dark: #0a0a12             /* خلفية داكنة */
--bg-secondary: #12121d        /* خلفية ثانوية */
--bg-card: rgba(20,20,35,0.8)  /* بطاقة شفافة */
--text-primary: #ffffff        /* نص أبيض */
--text-secondary: rgba(255,255,255,0.7)
```

### **Typography:**
- **Arabic**: Amiri, Cairo
- **English**: Cairo, sans-serif
- **Sizes**: 
  - Title: 2.5rem
  - Subtitle: 1.2rem
  - Body: 1rem

---

## 🔧 متطلبات التشغيل

### **System Requirements:**
- **OS**: Linux (Ubuntu 20.04+, Debian 11+)
- **Python**: 3.8+
- **RAM**: 2GB minimum (4GB recommended)
- **Storage**: 5GB free space
- **FFmpeg**: Latest version
- **ImageMagick**: 7.0+

### **Python Packages:**
```txt
flask==3.0.0
flask-cors==4.0.0
moviepy==1.0.3
pillow==10.1.0
requests==2.31.0
python-dotenv==1.0.0
pydub==0.25.1
```

### **System Packages:**
```bash
ffmpeg
imagemagick
python3-pip
```

---

## 📝 إعداد المشروع (Setup Guide)

### **Step 1: تثبيت المتطلبات**
```bash
# Update system
sudo apt-get update

# Install system packages
sudo apt-get install -y python3 python3-pip ffmpeg imagemagick

# Install Python packages
pip3 install -r requirements.txt
```

### **Step 2: تحميل الخلفيات والخطوط**
```bash
# Download backgrounds (provided links)
mkdir -p backgrounds/{nature,mosques,patterns}
# [سيتم توفير روابط التحميل]

# Download fonts
mkdir -p fonts
# [سيتم توفير روابط التحميل]
```

### **Step 3: إعداد Google Apps Script**
1. افتح [Google Apps Script](https://script.google.com/)
2. إنشاء مشروع جديد
3. لصق كود `apps-script.js`
4. Deploy → New Deployment → Web App
5. نسخ الـ URL

### **Step 4: إعداد Environment Variables**
```bash
# Create .env file
cp .env.example .env

# Edit .env
nano .env
# Add your Google Apps Script URL
```

### **Step 5: تشغيل المشروع**
```bash
# Run the server
python3 quran.py

# Open browser
# http://localhost:5000
```

---

## 📊 الأداء والتحسينات

### **Performance Optimizations:**
1. ✅ **Caching**: تقليل 80% من الطلبات
2. ✅ **Compression**: تحسين سرعة الرفع
3. ✅ **Parallel Processing**: معالجة أسرع للـ Batch
4. ✅ **Smart Retries**: تقليل الفشل

### **Expected Performance:**
- **Single Video**: 2-3 دقائق
- **Batch (5 videos)**: 10-12 دقيقة
- **Cache Hit Rate**: 70-80%
- **Upload Speed**: 1-2 MB/s

---

## 🎯 حالات الاستخدام (Use Cases)

### **1. إنشاء فيديو واحد:**
- اختيار السورة والآية
- اختيار القارئ
- اختيار الترجمة
- اختيار Aspect Ratio
- إنشاء

### **2. إنشاء سورة كاملة:**
- اختيار "سورة كاملة"
- النظام يقسمها تلقائياً
- معالجة Batch

### **3. إنشاء مجموعة مواضيعية:**
- اختيار "آيات الصبر"
- النظام يجلب الآيات المناسبة
- إنشاء دفعة واحدة

---

## 🐛 استكشاف الأخطاء (Troubleshooting)

### **مشاكل شائعة:**

1. **"Failed to download audio"**
   - الحل: التحقق من الاتصال بالإنترنت
   - الحل: تجربة قارئ آخر

2. **"MoviePy error"**
   - الحل: التحقق من تثبيت FFmpeg
   - الحل: `sudo apt-get install ffmpeg`

3. **"Failed to upload to Drive"**
   - الحل: التحقق من Apps Script URL
   - الحل: التحقق من صلاحيات الـ Script

---

## 📈 خطط مستقبلية (Future Enhancements)

### **Version 2.0 (مستقبلاً):**
- [ ] GPU Acceleration
- [ ] Cloud Storage Integration (AWS S3)
- [ ] Advanced Analytics Dashboard
- [ ] Mobile App (React Native)
- [ ] AI-powered Background Selection
- [ ] Multi-language UI
- [ ] Social Media Auto-posting

---

## 📄 الترخيص (License)

هذا المشروع مفتوح المصدر ومجاني للاستخدام الشخصي والتعليمي.

**لا يجوز:**
- بيع المشروع
- استخدامه لأغراض تجارية دون إذن

**يجوز:**
- الاستخدام الشخصي
- التعديل والتطوير
- المشاركة مع الآخرين

---

## 🤲 دعاء

**اللهم اجعل هذا العمل خالصاً لوجهك الكريم، وصدقة جارية لنا ولوالدينا والمسلمين أجمعين.**

**اللهم انفع به وبارك فيه واجعله في ميزان حسناتنا يوم القيامة.**

**آمين يا رب العالمين** 🤲

---

## 👨‍💻 المطور

**Arabian AI School**
- YouTube: [@arabianAiSchool](https://youtube.com/@arabianAiSchool/)
- Instagram: [@arabianaischool](https://www.instagram.com/arabianaischool)
- Twitter: [@arabianaischool](https://twitter.com/arabianaischool)
- Facebook: [arabianaischool](https://www.facebook.com/arabianaischool)

---

**تم بحمد الله** ✨
**Date**: 2024
**Version**: 1.0.0
