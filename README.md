# 🕵️ PrivacySanitizer (CLI)

**Automatically sanitize your photos before sharing them online.**

PrivacySanitizer is a powerful command-line tool that protects your identity by stripping sensitive EXIF metadata and automatically blurring human faces using AI.

[![Author: zomurb](https://img.shields.io/badge/Author-zomurb-pink.svg)](https://github.com/zomurb)
[![Language: Python](https://img.shields.io/badge/Language-Python-blue.svg)](https://www.python.org/)
[![AI: Mediapipe](https://img.shields.io/badge/AI-Mediapipe-green.svg)](https://mediapipe.dev/)

---

## 🌍 Language / Язык
- [English](#-english-version)
- [Русский](#-русская-версия)

---

## 🇺🇸 English Version

### 🚀 Why PrivacySanitizer?
Every time you share a photo, you might be leaking your **home address** (via GPS tags), your **phone model**, and the **faces of innocent bystanders**. PrivacySanitizer is a one-stop solution to clean your media for safe public sharing.

### ✨ Key Features
- **AI Face Detection:** Automatically identifies all human faces and applies a Gaussian blur.
- **Deep Metadata Stripping:** Deletes EXIF, IPTC, and XMP data (GPS, timestamps, device IDs).
- **No Data Leakage:** Processes everything locally on your machine. No cloud, no uploads.

### 💻 Command Line Interface

| Argument | Description |
| :--- | :--- |
| `input` | Path to your image (JPG/PNG). |
| `--output` | Specify a custom name for the clean file. |
| `--no-blur` | Skip face detection and only remove metadata. |
| `--keep-metadata`| Blur faces but keep the EXIF data (not recommended). |

### 🛠 Examples

**1. Standard Cleaning (Recommended):**
*Removes all metadata and blurs all detected faces.*
```bash
python psan.py my_photo.jpg
```

**2. Metadata Only:**
*Keeps faces visible but strips GPS and device info.*
```bash
python psan.py my_photo.jpg --no-blur
```

**3. Custom Output:**
```bash
python psan.py vacation.jpg --output public_ready.jpg
```

---

## 🇷🇺 Русская Версия

### 🚀 Зачем нужен PrivacySanitizer?
Каждый раз, когда вы выкладываете фото, вы можете случайно раскрыть свой **домашний адрес** (через GPS-метки), **модель телефона** и **лица случайных прохожих**. PrivacySanitizer — это универсальное решение для подготовки ваших медиафайлов к безопасной публикации.

### ✨ Основные фичи
- **AI Детекция Лиц:** Автоматически находит все лица на фото и накладывает размытие (Gaussian Blur).
- **Глубокая очистка метаданных:** Полное удаление тегов EXIF, IPTC и XMP (координаты, время, ID устройства).
- **Локальная обработка:** Все вычисления происходят на вашем компьютере. Никаких облаков и утечек.

### 💻 Инструкция по применению

| Аргумент | Описание |
| :--- | :--- |
| `input` | Путь к вашему фото (JPG/PNG). |
| `--output` | Задать свое имя для очищенного файла. |
| `--no-blur` | Пропустить размытие лиц (только очистка данных). |
| `--keep-metadata`| Размыть лица, но оставить метаданные (не рекомендуется). |

### 🛠 Примеры команд

**1. Полная очистка (Рекомендуется):**
*Удаляет все скрытые данные и замазывает лица.*
```bash
python psan.py foto.jpg
```

**2. Только удаление данных:**
*Лица останутся четкими, но GPS и инфо о телефоне будут стерты.*
```bash
python psan.py foto.jpg --no-blur
```

**3. Сохранение под другим именем:**
```bash
python psan.py secret.jpg --output ready_to_post.jpg
```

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
