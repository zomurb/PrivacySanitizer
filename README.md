# 🕵️ PrivacySanitizer (CLI)

**Automatically sanitize your photos before sharing them online.**

PrivacySanitizer is a powerful command-line tool that protects your identity by stripping sensitive EXIF metadata and automatically blurring human faces using AI.

[![Author: zomurb](https://img.shields.io/badge/Author-zomurb-pink.svg)](https://github.com/zomurb)
[![Language: Python](https://img.shields.io/badge/Language-Python-blue.svg)](https://www.python.org/)
[![Telegram](https://img.shields.io/badge/Telegram-Contact-blue.svg)](https://t.me/zomurb)

---

## 🌍 Language / Язык
- [English](#-english-version)
- [Русский](#-русская-версия)

---

## 🇺🇸 English Version

### 🚀 Why PrivacySanitizer?
When you post a photo, you often share more than just an image. EXIF data contains your **exact GPS coordinates**, device info, and timestamps. Moreover, strangers' faces in the background can lead to privacy violations. PrivacySanitizer fixes this in one click.

### ✨ Key Features
- **AI Face Detection:** Uses Mediapipe to find and blur faces automatically.
- **Metadata Stripping:** Removes all EXIF tags (GPS, Camera Model, Software).
- **Quality Preservation:** Keeps the image sharp while protecting privacy.
- **Batch Processing Ready:** Easily integrated into scripts for bulk cleaning.

### 🛠 Installation & Usage
1. Clone the repo.
2. Setup environment:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   pip install opencv-python mediapipe Pillow numpy
   ```
3. Run the tool:
   ```bash
   python psan.py <path-to-image.jpg>
   ```

---

## 🇷🇺 Русская Версия

### 🚀 Зачем нужен PrivacySanitizer?
Публикуя фото, вы часто делитесь лишним. Данные EXIF содержат ваши **точные GPS-координаты**, инфо об устройстве и время съемки. Кроме того, лица случайных людей на фоне могут нарушать приватность. PrivacySanitizer решает эти проблемы одним кликом.

### ✨ Основные фичи
- **AI Детекция Лиц:** Использует нейросеть Mediapipe для автоматического размытия лиц.
- **Очистка Метаданных:** Полное удаление EXIF-тегов (GPS, модель камеры, софт).
- **Сохранение Качества:** Оставляет изображение четким, защищая только приватные зоны.
- **Работа из терминала:** Идеально подходит для автоматизации и быстрой очистки.

---

## 👶 Объяснение для 5-летнего
Представь, что твоя фотография — это конверт с письмом. 
1. На конверте снаружи написан твой домашний адрес (это **GPS-данные**). 
2. Внутри на фото есть люди, которые не хотели, чтобы их видели (это **лица прохожих**).
**PrivacySanitizer** — это волшебный ластик. Он стирает адрес с конверта и аккуратно закрашивает лица чужих людей, чтобы ты мог безопасно отправить письмо кому угодно!

---

## 👤 Author
**zomurb**
- GitHub: [@zomurb](https://github.com/zomurb)
- Telegram: [@zomurb](https://t.me/zomurb)

## 📄 License
This project is licensed under the ISC License.
