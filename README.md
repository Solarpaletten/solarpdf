# 🌞 SOLARPDF

**Модульная система обработки PDF без внешних зависимостей**

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![PyMuPDF](https://img.shields.io/badge/PyMuPDF-1.23.0+-green.svg)](https://pymupdf.readthedocs.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## 🎯 О проекте

SOLARPDF - это мощная и простая Python библиотека для работы с PDF документами. Проект создан для полной замены macOS Shortcuts и сторонних сервисов при работе с PDF файлами.

### ✨ Ключевые преимущества:

- ✅ **Без внешних зависимостей** - не требует Poppler, ImageMagick или других системных утилит
- ✅ **Кроссплатформенность** - работает одинаково на macOS, Linux и Windows
- ✅ **Умное именование** - выходные файлы наследуют имя исходного PDF
- ✅ **Высокая производительность** - использует PyMuPDF для быстрой обработки
- ✅ **Простой API** - интуитивно понятный интерфейс

---

## 🚀 Возможности

### Реализовано:

- ✅ **PDF → PNG** - конвертация в высококачественные PNG изображения (200 DPI)
- ✅ **PDF → JPEG** - конвертация с настраиваемым качеством (1-100)
- ✅ **Умное именование** - `document.pdf` → `document_1.png`, `document_2.png`, ...
- ✅ **Пакетная обработка** - обработка многостраничных PDF
- ✅ **Полное логирование** - отслеживание всех операций

### В разработке:

- ⏳ **Video → GIF** - создание анимированных GIF из видео
- ⏳ **PDF Splitter** - разделение PDF на отдельные страницы
- ⏳ **CLI интерфейс** - работа из командной строки
- ⏳ **macOS Quick Actions** - интеграция с Finder
- ⏳ **PDF подпись** - добавление цифровых подписей, печатей и QR-кодов

---

## 📦 Установка

### Требования:

- Python 3.8 или выше
- pip

### Установка через pip:

```bash
# Клонировать репозиторий
git clone https://github.com/Solarpaletten/solarpdf.git
cd solarpdf

# Установить зависимости
pip install -r requirements.txt
```

**Всё!** Никаких системных зависимостей не требуется.

---

## 💡 Быстрый старт

### Пример 1: PDF → PNG

```python
from core.converter_pdf_png import pdf_to_png, save_png_pages

# Конвертация PDF в PNG (в памяти)
pages = pdf_to_png("document.pdf", dpi=200)
print(f"Конвертировано {len(pages)} страниц")

# Сохранение с умным именованием: document_1.png, document_2.png, ...
saved_files = save_png_pages(pages, "output", source_filename="document.pdf")
```

### Пример 2: PDF → JPEG

```python
from core.converter_pdf_jpg import pdf_to_jpg, save_jpg_pages

# Конвертация PDF в JPEG (настраиваемое качество)
pages = pdf_to_jpg("document.pdf", dpi=200, quality=95)

# Сохранение с умным именованием: document_1.jpg, document_2.jpg, ...
saved_files = save_jpg_pages(pages, "output", source_filename="document.pdf")
```

### Пример 3: Запуск демо

```bash
python example_usage.py
```

---

## 📖 Документация API

### PDF → PNG Converter

```python
from core.converter_pdf_png import pdf_to_png, save_png_pages

# Конвертация
pages: List[bytes] = pdf_to_png(
    file_path: str,  # Путь к PDF файлу
    dpi: int = 200   # Разрешение (по умолчанию 200)
)

# Сохранение
saved_files: List[str] = save_png_pages(
    pages: List[bytes],           # PNG изображения в bytes
    output_dir: str,              # Директория для сохранения
    prefix: str = "page",         # Префикс (если source_filename не указан)
    source_filename: str = None   # Путь к исходному PDF (для умного именования)
)
```

**Особенности PNG:**
- Формат: RGBA
- Поддержка прозрачности
- Lossless сжатие
- Идеально для документов и UI

### PDF → JPEG Converter

```python
from core.converter_pdf_jpg import pdf_to_jpg, save_jpg_pages

# Конвертация
pages: List[bytes] = pdf_to_jpg(
    file_path: str,    # Путь к PDF файлу
    dpi: int = 200,    # Разрешение (по умолчанию 200)
    quality: int = 95  # Качество JPEG 1-100 (по умолчанию 95)
)

# Сохранение
saved_files: List[str] = save_jpg_pages(
    pages: List[bytes],           # JPEG изображения в bytes
    output_dir: str,              # Директория для сохранения
    prefix: str = "page",         # Префикс (если source_filename не указан)
    source_filename: str = None   # Путь к исходному PDF (для умного именования)
)
```

**Особенности JPEG:**
- Формат: RGB (прозрачность конвертируется в белый фон)
- Настраиваемое качество (1-100)
- Lossy сжатие
- Меньший размер файлов
- Идеально для фотографий и сканов

---

## 📁 Структура проекта

```
SOLARPDF/
├── core/                          # Ядро библиотеки
│   ├── __init__.py
│   ├── converter_pdf_png.py       # PDF → PNG конвертер
│   ├── converter_pdf_jpg.py       # PDF → JPEG конвертер
│   ├── converter_pdf_gif.py       # Video → GIF (в разработке)
│   ├── pdf_splitter.py            # PDF разделитель (в разработке)
│   ├── utils.py                   # Утилиты
│   └── logger.py                  # Система логирования
│
├── cli/                           # CLI интерфейс (в разработке)
│   ├── __init__.py
│   └── solarpdf.py
│
├── ui/                            # UI интеграции (в разработке)
│   ├── mac_quick_actions/         # macOS Quick Actions
│   └── menu_bar_app/              # Menu Bar приложение
│
├── integration/                   # Интеграции с ОС (в разработке)
│   ├── finder_actions/            # Finder интеграция
│   └── automator_workflows/       # Automator workflows
│
├── tests/                         # Тесты
│   └── __init__.py
│
├── example_usage.py               # Примеры использования
├── requirements.txt               # Python зависимости
├── .gitignore                     # Git ignore
└── README.md                      # Этот файл
```

---

## 🛠️ Разработка

### Запуск тестов:

```bash
python -m pytest tests/
```

### Проверка кода:

```bash
python -m py_compile core/*.py
```

---

## 🌟 Примеры использования

### Пакетная обработка:

```python
import glob
from core.converter_pdf_png import pdf_to_png, save_png_pages

# Обработка всех PDF в директории
for pdf_file in glob.glob("documents/*.pdf"):
    pages = pdf_to_png(pdf_file)
    save_png_pages(pages, "output", source_filename=pdf_file)
```

### Обработка с разным разрешением:

```python
from core.converter_pdf_jpg import pdf_to_jpg, save_jpg_pages

# Низкое разрешение для предпросмотра
pages_low = pdf_to_jpg("document.pdf", dpi=72, quality=70)
save_jpg_pages(pages_low, "preview", source_filename="document.pdf")

# Высокое разрешение для печати
pages_high = pdf_to_jpg("document.pdf", dpi=300, quality=95)
save_jpg_pages(pages_high, "print", source_filename="document.pdf")
```

---

## 🤝 Вклад в проект

Мы приветствуем ваш вклад! Пожалуйста:

1. Fork репозитория
2. Создайте feature branch (`git checkout -b feature/amazing-feature`)
3. Commit изменения (`git commit -m 'Add amazing feature'`)
4. Push в branch (`git push origin feature/amazing-feature`)
5. Откройте Pull Request

---

## 📋 Roadmap

### Q1 2025:
- [ ] CLI интерфейс
- [ ] Video → GIF конвертер
- [ ] PDF Splitter
- [ ] Юнит-тесты

### Q2 2025:
- [ ] macOS Quick Actions
- [ ] PDF подпись и печати
- [ ] QR-код генерация
- [ ] Automator workflows

### Q3 2025:
- [ ] Windows integration
- [ ] Batch processing UI
- [ ] Cloud storage integration

---

## 📝 Лицензия

Этот проект распространяется под лицензией MIT. См. файл `LICENSE` для подробностей.

---

## 👥 Команда

**SOLARPDF SuperTeam:**
- **Dashka** - Senior Tech Lead & Architect
- **Claude** - Core Developer & Engineer
- **Leanid** - Project Architect & Quality Assurance

---

## 💬 Поддержка

Если у вас есть вопросы или предложения:
- 🐛 [Создайте Issue](https://github.com/Solarpaletten/solarpdf/issues)
- 💡 [Обсудите в Discussions](https://github.com/Solarpaletten/solarpdf/discussions)

---

## 🙏 Благодарности

- [PyMuPDF](https://pymupdf.readthedocs.io/) - за отличную библиотеку работы с PDF
- [Pillow](https://python-pillow.org/) - за обработку изображений
- Всем контрибьюторам и пользователям проекта!

---

**© 2024 SOLARPDF Team | Космический корабль IT | AI | Solar 🚀**

Made with ❤️ by Solarpaletten 
