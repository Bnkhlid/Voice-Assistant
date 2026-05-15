import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
import webbrowser as wb
import os
import random
import pyautogui
import pyjokes
import sys
import arabic_reshaper
from bidi.algorithm import get_display

# ضبط الترميز العربي في الكونسول
sys.stdout.reconfigure(encoding='utf-8')

# دالة لطباعة العربي مظبوط
def print_ar(text):
    reshaped_text = arabic_reshaper.reshape(text)
    bidi_text = get_display(reshaped_text)
    print(bidi_text)

# إعداد الصوت
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id if len(voices) > 1 else voices[0].id)
engine.setProperty('rate', 150)
engine.setProperty('volume', 1)

def speak(audio: str) -> None:
    engine.say(audio)
    engine.runAndWait()

def time() -> None:
    current_time = datetime.datetime.now().strftime("%I:%M:%S %p")
    speak(f"الساعة دلوقتي {current_time}")
    print_ar(f"الساعة دلوقتي {current_time}")

def date() -> None:
    now = datetime.datetime.now()
    speak(f"التاريخ النهارده {now.day}/{now.month}/{now.year}")
    print_ar(f"التاريخ النهارده {now.day}/{now.month}/{now.year}")

def wishme() -> None:
    speak("أهلاً بيك يا باشا!")
    print_ar("أهلاً بيك يا باشا!")

    hour = datetime.datetime.now().hour
    if 4 <= hour < 12:
        speak("صباح الفل!")
        print_ar("صباح الفل!")
    elif 12 <= hour < 16:
        speak("مساء الخير!")
        print_ar("مساء الخير!")
    elif 16 <= hour < 24:
        speak("مساء الفل!")
        print_ar("مساء الفل!")
    else:
        speak("تصبح على خير، أشوفك بكرة")
        print_ar("تصبح على خير، أشوفك بكرة")

    assistant_name = load_name()
    speak(f"{assistant_name} في خدمتك. قل لي تحب أعمل إيه؟")
    print_ar(f"{assistant_name} في خدمتك. قل لي تحب أعمل إيه؟")

# ✅ Screenshot محفوظ على Desktop (حل نهائي)
def screenshot() -> None:
    desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
    img_path = os.path.join(desktop_path, "screenshot.png")

    img = pyautogui.screenshot()
    img.save(img_path)

    speak("تم حفظ السكرين شوت على سطح المكتب")
    print_ar("تم حفظ السكرين شوت على سطح المكتب")

def takecommand() -> str:
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.pause_threshold = 1
        try:
            audio = r.listen(source, timeout=5)
        except sr.WaitTimeoutError:
            speak("انتهى الوقت. حاول مرة تانية.")
            return None

    try:
        query = r.recognize_google(audio, language="ar-EG")
        print_ar(f"أنت قلت: {query}")
        return query.lower()
    except sr.UnknownValueError:
        speak("معلش، مش فاهمك.")
        return None
    except sr.RequestError:
        speak("خدمة التعرف على الصوت مش متاحة دلوقتي.")
        return None
    except Exception as e:
        speak("حصل خطأ غير متوقع")
        print(f"Error: {e}")
        return None

def play_music(song_name=None) -> None:
    # هنا حط المسار اللي انت عايزه، مثلا Desktop\Memo-Music
    song_dir = os.path.join(os.path.expanduser("~"), "Desktop/Music")
    
    # لو المجلد مش موجود
    if not os.path.exists(song_dir):
        speak("مجلد الأغاني مش موجود.")
        print_ar("مجلد الأغاني مش موجود.")
        return

    # جلب كل الأغاني في المجلد
    songs = [f for f in os.listdir(song_dir) if f.lower().endswith(('.mp3', '.wav', '.m4a'))]

    # لو المستخدم كتب اسم أغنية
    if song_name:
        filtered_songs = [song for song in songs if song_name.lower() in song.lower()]
        if filtered_songs:
            songs = filtered_songs

    # تشغيل أغنية
    if songs:
        song = random.choice(songs)
        os.startfile(os.path.join(song_dir, song))
        speak(f"شغّل {song}")
        print_ar(f"شغّل {song}")
    else:
        speak("مش لاقي أي أغاني.")
        print_ar("مش لاقي أي أغاني.")


def set_name() -> None:
    speak("تحب تسمي المساعد إيه؟")
    name = takecommand()
    if name:
        with open("assistant_name.txt", "w", encoding="utf-8") as file:
            file.write(name)
        speak(f"تمام، هسميه {name}")
        print_ar(f"تمام، هسميه {name}")
    else:
        speak("مفهمتش الاسم.")
        print_ar("مفهمتش الاسم.")

def load_name() -> str:
    try:
        with open("assistant_name.txt", "r", encoding="utf-8") as file:
            return file.read().strip()
    except FileNotFoundError:
        return "Voice Assistant"

def search_wikipedia(query):
    try:
        speak("بدور على ويكيبيديا")
        result = wikipedia.summary(query, sentences=2)
        speak(result)
        print_ar(result)
    except wikipedia.exceptions.DisambiguationError:
        speak("فيه أكتر من نتيجة")
        print_ar("فيه أكتر من نتيجة")
    except Exception:
        speak("مش لاقي معلومات")
        print_ar("مش لاقي معلومات")

if __name__ == "__main__":
    wishme()

    while True:
        query = takecommand()
        if not query:
            continue

        if "الساعة" in query:
            time()
        elif "التاريخ" in query or "النهارده" in query:
            date()
        elif "ويكيبيديا" in query:
            search_wikipedia(query.replace("ويكيبيديا", "").strip())
        elif "شغل" in query or "أغنية" in query:
            play_music(query)
        elif "افتح يوتيوب" in query:
            wb.open("https://youtube.com")
        elif "افتح جوجل" in query:
            wb.open("https://google.com")
        elif "غير اسمك" in query:
            set_name()
        elif "سكرين شوت" in query:
            screenshot()
        elif "نكتة" in query:
            joke = pyjokes.get_joke()
            speak(joke)
            print_ar(joke)
        elif "اقفل الجهاز" in query:
            speak("هقفل الجهاز")
            os.system("shutdown /s /f /t 1")
            break
        elif "إعادة تشغيل" in query:
            speak("هعمل إعادة تشغيل")
            os.system("shutdown /r /f /t 1")
            break
        elif "اطفي" in query or "خروج" in query:
            speak("مع السلامة")
            break
