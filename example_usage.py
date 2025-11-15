"""
Пример использования SOLARPDF PDF → PNG/JPEG конвертера
Демонстрация новой системы именования файлов
"""

from core.converter_pdf_png import pdf_to_png, save_png_pages
from core.converter_pdf_jpg import pdf_to_jpg, save_jpg_pages

# ============================================================
# ПРИМЕР 1: PDF → PNG с именем из исходного файла
# ============================================================
print("=" * 60)
print("ПРИМЕР 1: PDF → PNG (имя из исходного файла)")
print("=" * 60)

try:
    # Конвертация PDF в PNG
    pages = pdf_to_png("test.pdf", dpi=200)
    
    # Сохранение с именем из исходного файла: test_1.png, test_2.png, ...
    saved_files = save_png_pages(pages, "output", source_filename="test.pdf")
    
    print(f"\n✓ Конвертировано страниц: {len(pages)}")
    print(f"✓ Созданные файлы:")
    for file in saved_files:
        print(f"  → {file}")
except Exception as e:
    print(f"\n✗ Ошибка: {e}")

print("\n")

# ============================================================
# ПРИМЕР 2: PDF → JPEG с именем из исходного файла
# ============================================================
print("=" * 60)
print("ПРИМЕР 2: PDF → JPEG (имя из исходного файла)")
print("=" * 60)

try:
    # Конвертация PDF в JPEG
    pages = pdf_to_jpg("test.pdf", dpi=200, quality=95)
    
    # Сохранение с именем из исходного файла: test_1.jpg, test_2.jpg, ...
    saved_files = save_jpg_pages(pages, "output", source_filename="test.pdf")
    
    print(f"\n✓ Конвертировано страниц: {len(pages)}")
    print(f"✓ Созданные файлы:")
    for file in saved_files:
        print(f"  → {file}")
except Exception as e:
    print(f"\n✗ Ошибка: {e}")

print("\n")

# ============================================================
# ПРИМЕР 3: Старый метод (для обратной совместимости)
# ============================================================
print("=" * 60)
print("ПРИМЕР 3: Старый метод с prefix (обратная совместимость)")
print("=" * 60)

try:
    # Конвертация
    pages = pdf_to_png("test.pdf")
    
    # Сохранение со старым префиксом: page_1.png, page_2.png, ...
    saved_files = save_png_pages(pages, "output_old", prefix="page")
    
    print(f"\n✓ Конвертировано страниц: {len(pages)}")
    print(f"✓ Созданные файлы (старый формат):")
    for file in saved_files:
        print(f"  → {file}")
except Exception as e:
    print(f"\n✗ Ошибка: {e}")

print("\n")
print("=" * 60)
print("Примеры завершены!")
print("=" * 60)