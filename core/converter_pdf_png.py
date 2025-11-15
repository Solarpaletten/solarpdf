"""
SOLARPDF PDF to PNG Converter
Конвертация PDF документов в PNG изображения (200 dpi)
Использует PyMuPDF (fitz) - без внешних зависимостей
"""

from typing import List
import os
import io
import fitz  # PyMuPDF
from PIL import Image
from core.logger import log, log_error, log_success


def _load_pdf(file_path: str) -> str:
    """
    Служебная функция: проверка существования PDF файла
    
    Args:
        file_path: путь к PDF файлу
    
    Returns:
        абсолютный путь к файлу
    
    Raises:
        FileNotFoundError: если файл не существует
        ValueError: если файл не PDF
    """
    log(f"Проверка файла: {file_path}")
    
    if not os.path.exists(file_path):
        log_error(f"Файл не найден: {file_path}")
        raise FileNotFoundError(f"PDF файл не найден: {file_path}")
    
    if not file_path.lower().endswith('.pdf'):
        log_error(f"Неверный формат файла: {file_path}")
        raise ValueError(f"Файл должен быть в формате PDF: {file_path}")
    
    abs_path = os.path.abspath(file_path)
    log(f"Файл найден: {abs_path}")
    return abs_path


def _pil_image_to_bytes(image: Image.Image) -> bytes:
    """
    Служебная функция: преобразование PIL Image в PNG bytes
    
    Args:
        image: PIL Image объект
    
    Returns:
        PNG изображение в виде bytes
    """
    # Конвертация в RGBA если необходимо
    if image.mode != 'RGBA':
        image = image.convert('RGBA')
    
    # Сохранение в BytesIO stream
    img_byte_arr = io.BytesIO()
    image.save(img_byte_arr, format='PNG')
    img_byte_arr.seek(0)
    
    return img_byte_arr.getvalue()


def pdf_to_png(file_path: str, dpi: int = 200) -> List[bytes]:
    """
    Конвертация PDF в список PNG изображений
    Использует PyMuPDF (fitz) - без внешних зависимостей
    
    Args:
        file_path: путь к PDF файлу
        dpi: разрешение (по умолчанию 200)
    
    Returns:
        список PNG изображений в виде bytes (каждая страница → PNG)
    
    Raises:
        FileNotFoundError: если файл не найден
        ValueError: если PDF пустой или повреждён
    """
    # Проверка файла
    abs_path = _load_pdf(file_path)
    
    try:
        log(f"Начало конвертации PDF → PNG (DPI: {dpi})")
        
        # Открытие PDF через PyMuPDF
        pdf_document = fitz.open(abs_path)
        
        if pdf_document.page_count == 0:
            log_error("PDF не содержит страниц")
            pdf_document.close()
            raise ValueError("PDF файл пустой или повреждён")
        
        log(f"Обнаружено страниц: {pdf_document.page_count}")
        
        # Расчёт zoom для требуемого DPI
        # PyMuPDF: zoom = dpi / 72 (72 dpi - базовое разрешение PDF)
        zoom = dpi / 72.0
        mat = fitz.Matrix(zoom, zoom)
        
        # Преобразование каждой страницы в PNG bytes
        png_bytes_list = []
        
        for page_num in range(pdf_document.page_count):
            log(f"Обработка страницы {page_num + 1}/{pdf_document.page_count}")
            
            # Получение страницы
            page = pdf_document[page_num]
            
            # Рендеринг страницы в pixmap с заданным DPI
            pix = page.get_pixmap(matrix=mat, alpha=True)
            
            # Конвертация pixmap в PIL Image
            img = Image.frombytes("RGBA", [pix.width, pix.height], pix.samples)
            
            # Конвертация PIL Image в PNG bytes
            png_data = _pil_image_to_bytes(img)
            png_bytes_list.append(png_data)
        
        # Закрытие PDF документа
        pdf_document.close()
        
        log_success(f"Конвертация завершена: {len(png_bytes_list)} страниц")
        return png_bytes_list
    
    except Exception as e:
        log_error(f"Ошибка при конвертации PDF: {str(e)}")
        raise


def save_png_pages(pages: List[bytes], output_dir: str, prefix: str = "page", source_filename: str = None) -> List[str]:
    """
    Сохранение PNG страниц на диск
    
    Args:
        pages: список PNG изображений в bytes
        output_dir: директория для сохранения
        prefix: префикс имени файла (по умолчанию "page", используется если source_filename не указан)
        source_filename: путь к исходному PDF файлу (если указан, имя берётся из него)
    
    Returns:
        список путей сохранённых файлов
    """
    # Создание выходной директории если не существует
    os.makedirs(output_dir, exist_ok=True)
    log(f"Сохранение {len(pages)} страниц в: {output_dir}")
    
    # Определение базового имени для файлов
    if source_filename:
        # Извлечение базового имени из исходного PDF файла
        base_name = os.path.splitext(os.path.basename(source_filename))[0]
        log(f"Использование имени из исходного файла: {base_name}")
    else:
        # Использование prefix по умолчанию (для обратной совместимости)
        base_name = prefix
        log(f"Использование префикса: {base_name}")
    
    saved_files = []
    
    for idx, png_data in enumerate(pages, 1):
        # Формирование имени файла: <имя_pdf>_<номер>.png
        filename = f"{base_name}_{idx}.png"
        filepath = os.path.join(output_dir, filename)
        
        # Запись PNG bytes на диск
        with open(filepath, 'wb') as f:
            f.write(png_data)
        
        saved_files.append(filepath)
        log(f"Сохранено: {filename}")
    
    log_success(f"Все страницы сохранены: {len(saved_files)} файлов")
    return saved_files