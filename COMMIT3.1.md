# SOLARPDF

**Версия: MVP v1.0**  
**Архитектура: Dashka-TZ v1.0**

## 🎯 Описание

SOLARPDF — модульная система обработки PDF с полной заменой macOS Shortcuts.

**Основные возможности:**
- ✅ PDF → PNG конвертация (200 dpi) — **РЕАЛИЗОВАНО**
- ⏳ PDF → JPEG конвертация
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
│   ├── converter_pdf_jpg.py       # ⏳ PDF → JPEG конвертер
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

**Пример 1: Базовая конвертация**
```python
from core.converter_pdf_png import pdf_to_png, save_png_pages

# Конвертация PDF → PNG (в памяти)
pages = pdf_to_png("document.pdf", dpi=200)
print(f"Конвертировано {len(pages)} страниц")

# Сохранение PNG на диск
saved_files = save_png_pages(pages, "output", prefix="page")
```

**Пример 2: Запуск демо**
```bash
python example_usage.py
```

Это запустит тестовую конвертацию `test.pdf` → PNG.

---

## 📊 Статус разработки

**COMMIT #1**: ✅ Структура проекта создана  
**COMMIT #2**: ✅ PDF → PNG конвертер реализован  
**COMMIT #3**: ✅ Рефакторинг структуры проекта  
**COMMIT #3.1**: ✅ HOTFIX - Переход на PyMuPDF (без внешних зависимостей!)  
**COMMIT #4**: ⏳ PDF → JPEG конвертер  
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

# Сохранение
saved_files: List[str] = save_png_pages(
    pages: List[bytes],      # PNG изображения в bytes
    output_dir: str,         # Директория для сохранения
    prefix: str = "page"     # Префикс имени файла
)
```

**Особенности:**
- ✅ Возвращает PNG в памяти (List[bytes])
- ✅ Формат RGBA
- ✅ Поддержка многостраничных PDF
- ✅ Полное логирование процесса
- ✅ Обработка ошибок (FileNotFoundError, ValueError)
- ✅ **Без внешних зависимостей** (использует PyMuPDF)
- ✅ Кроссплатформенность (macOS, Linux, Windows)
- ✅ Лучшая производительность и качество PNG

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