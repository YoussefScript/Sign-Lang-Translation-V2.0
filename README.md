# V2.0 Live Sign Language Translator | نظام ترجمة لغة الإشارة المباشر

[English Version](#english) | [النسخة العربية](#arabic)

---

<a name="english"></a>
## English

This project provides a complete pipeline to collect your own sign language gestures, train a Machine Learning model (Random Forest), and test them in real-time with both on-screen text translation and text-to-speech output.

### Prerequisites

1. Ensure you have Python installed. You can check this by running `python --version`.
2. Use Python 3.9 or Python 3.10 (recommended).
3. Setup a virtual environment and install dependencies:

```bash
python -m venv myenv
.\myenv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### How to use

This project exists in 3 key steps:

#### 1. Collect Data (`collect_data.py`)
This script activates your webcam to collect image snapshots of your hand gestures. It organizes them automatically.
- Run `python collect_data.py`.
- Enter the name of the sign you are going to perform (e.g., `Hello`, `Thank You`, `Help`).
- Look at the webcam window. When you form the sign with your hand, press **`S`** to start the capture.
- Move your hand slightly, closer or further from the camera while it captures exactly 100 images to make the model smarter.
- Repeat this step for every different sign you want your model to learn (you need at least 2 signs to train a model properly).

#### 2. Train the Model (`train.py`)
This script analyzes all the images you collected and tries to learn patterns representing the signs using MediaPipe's hand tracking mapping and a Random Forest Classifier.
- Run `python train.py`.
- It will read from the `data/` folder, extract structural information from your hands, and save a trained model as `model.p`. 
- You will see the accuracy percentage printed on your screen.

#### 3. Real-Time Translation & Speech (`live_translation.py`)
This script turns your webcam into a live translator.
- Run `python live_translation.py`.
- Display your hand gestures to the camera.
- The system will outline your hand, interpret it, display the text on screen, and physically speak the translation out loud using `pyttsx3`.
- The system includes a 3-second timeout before repeating the word verbally.
- Press **`Q`** to exit the camera anytime.

---

**OR use `app.py`** to access all features from a single menu.

---

<a name="arabic"></a>
## النسخة العربية

يوفر هذا المشروع نظاماً متكاملاً لجمع إيماءات لغة الإشارة الخاصة بك، وتدريب نموذج تعلم آلي (Random Forest)، واختبارها في الوقت الفعلي مع ترجمة نصية على الشاشة ومخرجات صوتية.

### المتطلبات الأساسية

1. تأكد من تثبيت Python. يمكنك التحقق من ذلك عن طريق تشغيل `python --version`.
2. استخدم Python 3.9 أو 3.10 (موصى به).
3. قم بإعداد بيئة افتراضية وتثبيت المكتبات المطلوبة:

```bash
python -m venv myenv
.\myenv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### كيفية الاستخدام

يتكون هذا المشروع من 3 خطوات رئيسية:

#### 1. جمع البيانات (`collect_data.py`)
يقوم هذا السكريبت بتنشيط كاميرا الويب لجمع لقطات لإيماءات يدك وتنظيمها تلقائياً.
- قم بتشغيل `python collect_data.py`.
- أدخل اسم الإشارة (مثلاً: `Hello`, `Thank You`, `Help`).
- انظر إلى نافذة الكاميرا، وعندما تشكل الإشارة بيدك، اضغط على **`S`** لبدء الالتقاط.
- قم بتحريك يدك قليلاً (تقريبها أو إبعادها) بينما يلتقط السكريبت 100 صورة لجعل النموذج أكثر ذكاءً.
- كرر هذه الخطوة لكل إشارة مختلفة تريد تعلمها (تحتاج إلى إشارتين على الأقل لتدريب النموذج بشكل صحيح).

#### 2. تدريب النموذج (`train.py`)
يحلل هذا السكريبت جميع الصور التي جمعتها ويتعلم الأنماط التي تمثل الإشارات باستخدام تتبع اليد من MediaPipe وتصنيف Random Forest.
- قم بتشغيل `python train.py`.
- سيقرأ البيانات من مجلد `data/` ويحفظ النموذج المدرب كـ `model.p`.
- ستظهر نسبة الدقة (Accuracy) على الشاشة.

#### 3. الترجمة المباشرة والكلام (`live_translation.py`)
يحول هذا السكريبت كاميرا الويب الخاصة بك إلى مترجم مباشر.
- قم بتشغيل `python live_translation.py`.
- اعرض إيماءات يدك للكاميرا.
- سيقوم النظام بتحديد يدك، تفسيرها، عرض النص على الشاشة، ونطق الترجمة بصوت عالٍ.
- يتضمن النظام مهلة 3 ثوانٍ قبل تكرار الكلمة صوتياً.
- اضغط على **`Q`** للخروج من الكاميرا في أي وقت.

---

**أو يمكنك استخدام `app.py`** للوصول إلى جميع الخيارات من قائمة واحدة.
