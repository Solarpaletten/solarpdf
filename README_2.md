# SOLARPDF

**Версия: MVP v1.0**  
**Архитектура: Dashka-TZ v1.0**

## 🎯 Описание

SOLARPDF — модульная система обработки PDF с полной заменой macOS Shortcuts.

**Основные возможности:**
- ✅ PDF → PNG конвертация (200 dpi) — **РЕАЛИЗОВАНО**
- ✅ PDF → JPEG конвертация (200 dpi, quality 95) — **РЕАЛИЗОВАНО**
- ✅ Умное именование файлов (по имени исходного PDF) — **РЕАЛИЗОВАНО**
- ⏳ PDF → GIF (5 сек, автокроп)
- ⏳ Разделение PDF на страницы
- ⏳ Интеграция с Finder Quick Actions
- ⏳ CLI интерфейс
- ⏳ Система плагинов Solar

---

## 📁 Структура проекта

```
SOLARPDF/
├── core/                          # ✅ Ядро приложения
│   ├── __init__.py
│   ├── converter_pdf_png.py       # ✅ PDF → PNG конвертер (ГОТОВ)
│   ├── converter_pdf_jpg.py       # ✅ PDF → JPEG конвертер (ГОТОВ)
│   ├── converter_pdf_gif.py       # ⏳ Video/PNG → GIF конвертер
│   ├── pdf_splitter.py            # ⏳ Разделение PDF на страницы
│   ├── utils.py                   # ⏳ Утилиты
│   └── logger.py                  # ✅ Система логирования (ГОТОВ)
│
├── cli/                           # ⏳ Command Line Interface
│   ├── __init__.py
│   └── solarpdf.py                # ⏳ Главный CLI скрипт
│
├── ui/                            # ⏳ Пользовательский интерфейс
│   ├── mac_quick_actions/         # ⏳ Finder Quick Actions
│   └── menu_bar_app/              # ⏳ Menu Bar приложение (будущее)
│
├── integration/                   # ⏳ Интеграции с macOS
│   ├── finder_actions/            # ⏳ Интеграция с Finder
│   └── automator_workflows/       # ⏳ Automator workflows
│
├── tests/                         # ⏳ Тесты
│   └── __init__.py
│
├── example_usage.py               # ✅ Пример использования
├── test.pdf                       # ✅ Тестовый PDF файл
├── requirements.txt               # ✅ Python зависимости
├── .gitignore                     # ✅ Git ignore
└── README.md                      # ✅ Этот файл
```

---

## 🚀 Быстрый старт

### 1. Установка зависимостей

**Python пакеты (всё что нужно!):**
```bash
pip install -r requirements.txt
```

**Всё!** PyMuPDF не требует внешних зависимостей (Poppler, ImageMagick и т.д.).  
Проект работает "из коробки" на macOS, Linux и Windows.

### 2. Использование

**Пример 1: Конвертация PDF → PNG**
```python
from core.converter_pdf_png import pdf_to_png, save_png_pages

# Конвертация PDF → PNG (в памяти)
pages = pdf_to_png("document.pdf", dpi=200)
print(f"Конвертировано {len(pages)} страниц")

# Сохранение PNG с умным именованием: document_1.png, document_2.png, ...
saved_files = save_png_pages(pages, "output", source_filename="document.pdf")
```

**Пример 2: Конвертация PDF → JPEG**
```python
from core.converter_pdf_jpg import pdf_to_jpg, save_jpg_pages

# Конвертация PDF → JPEG (в памяти)
pages = pdf_to_jpg("document.pdf", dpi=200, quality=95)

# Сохранение JPEG с умным именованием: document_1.jpg, document_2.jpg, ...
saved_files = save_jpg_pages(pages, "output", source_filename="document.pdf")
```

**Пример 3: Запуск демо**
```bash
python example_usage.py
```

Это запустит тестовую конвертацию `test.pdf` → PNG и JPEG с новой системой именования.

---

## 📊 Статус разработки

**COMMIT #1**: ✅ Структура проекта создана  
**COMMIT #2**: ✅ PDF → PNG конвертер реализован  
**COMMIT #3**: ✅ Рефакторинг структуры проекта  
**COMMIT #3.1**: ✅ HOTFIX - Переход на PyMuPDF (без внешних зависимостей!)  
**COMMIT #4.1**: ✅ Умное именование файлов + PDF → JPEG конвертер  
**COMMIT #5**: ⏳ Video → GIF конвертер  
**COMMIT #6**: ⏳ PDF Splitter  
**COMMIT #7**: ⏳ CLI интерфейс  
**COMMIT #8**: ⏳ macOS интеграция  

---

## 🔧 API

### PDF → PNG Converter

```python
from core.converter_pdf_png import pdf_to_png, save_png_pages

# Конвертация
pages: List[bytes] = pdf_to_png(
    file_path: str,  # Путь к PDF файлу
    dpi: int = 200   # Разрешение (по умолчанию 200)
)

# Сохранение с умным именованием
saved_files: List[str] = save_png_pages(
    pages: List[bytes],           # PNG изображения в bytes
    output_dir: str,              # Директория для сохранения
    prefix: str = "page",         # Префикс (используется если source_filename не указан)
    source_filename: str = None   # Путь к исходному PDF (для умного именования)
)
```

### PDF → JPEG Converter

```python
from core.converter_pdf_jpg import pdf_to_jpg, save_jpg_pages

# Конвертация
pages: List[bytes] = pdf_to_jpg(
    file_path: str,    # Путь к PDF файлу
    dpi: int = 200,    # Разрешение (по умолчанию 200)
    quality: int = 95  # Качество JPEG 1-100 (по умолчанию 95)
)

# Сохранение с умным именованием
saved_files: List[str] = save_jpg_pages(
    pages: List[bytes],           # JPEG изображения в bytes
    output_dir: str,              # Директория для сохранения
    prefix: str = "page",         # Префикс (используется если source_filename не указан)
    source_filename: str = None   # Путь к исходному PDF (для умного именования)
)
```

**Умное именование файлов:**
- С `source_filename="document.pdf"` → `document_1.png`, `document_2.png`, ...
- Без `source_filename` → `page_1.png`, `page_2.png`, ...

**Особенности PNG:**
- ✅ Возвращает PNG в памяти (List[bytes])
- ✅ Формат RGBA
- ✅ Поддержка многостраничных PDF
- ✅ Полное логирование процесса
- ✅ Обработка ошибок (FileNotFoundError, ValueError)
- ✅ **Без внешних зависимостей** (использует PyMuPDF)
- ✅ Кроссплатформенность (macOS, Linux, Windows)
- ✅ Лучшая производительность и качество PNG

**Особенности JPEG:**
- ✅ Возвращает JPEG в памяти (List[bytes])
- ✅ Формат RGB (с белым фоном для прозрачных PDF)
- ✅ Настраиваемое качество (1-100)
- ✅ Меньший размер файлов при high quality
- ✅ Идеально для фотографий и сканов
- ✅ Та же производительность что и PNG

---

## 👥 Команда

- **Dashka** — супер-сеньор, архитектор решений
- **Claude** — инженер-разработчик
- **Leanid** — архитектор, ревью кода

---

## 📋 Требования

- Python 3.8+
- macOS 12.0+ (или Linux/Windows)
- PyMuPDF >= 1.23.0 ✅ (без внешних зависимостей!)
- Pillow >= 10.0.0

**Нет необходимости в Poppler, ImageMagick или других системных утилитах!**

---

## 🧪 Тестирование

Проект включает тестовый PDF файл (`test.pdf`) для проверки функциональности.

```bash
# Запуск примера использования
python example_usage.py

# Ожидаемый результат:
# - Конвертация test.pdf (2 страницы)
# - Создание директории output/
# - Сохранение page_001.png, page_002.png
```

---

## 📝 Примечания

- Все импорты используют абсолютные пути: `from core.module import ...`
- .pyc файлы игнорируются через .gitignore
- Логи выводятся в формате `[SOLARPDF]`, `[SOLARPDF ✓]`, `[SOLARPDF ERROR]`
- PDF файлы не коммитятся в репозиторий (кроме test.pdf для демо)

---

**© 2024 SOLARPDF Team | Космический корабль IT | AI | Solar 🚀**