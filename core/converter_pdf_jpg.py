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


def _pil_image_to_bytes(image: Image.Image, quality: int = 95) -> bytes:
    """
    Служебная функция: преобразование PIL Image в JPEG bytes
    
    Args:
        image: PIL Image объект
        quality: качество JPEG (1-100, по умолчанию 95)
    
    Returns:
        JPEG изображение в виде bytes
    """
    # Конвертация в RGB (JPEG не поддерживает RGBA)
    if image.mode in ('RGBA', 'LA', 'P'):
        # Создание белого фона
        background = Image.new('RGB', image.size, (255, 255, 255))
        if image.mode == 'P':
            image = image.convert('RGBA')
        background.paste(image, mask=image.split()[-1] if image.mode in ('RGBA', 'LA') else None)
        image = background
    elif image.mode != 'RGB':
        image = image.convert('RGB')
    
    # Сохранение в BytesIO stream
    img_byte_arr = io.BytesIO()
    image.save(img_byte_arr, format='JPEG', quality=quality)
    img_byte_arr.seek(0)
    
    return img_byte_arr.getvalue()


def pdf_to_jpg(file_path: str, dpi: int = 200, quality: int = 95) -> List[bytes]:
    """
    Конвертация PDF в список JPEG изображений
    Использует PyMuPDF (fitz) - без внешних зависимостей
    
    Args:
        file_path: путь к PDF файлу
        dpi: разрешение (по умолчанию 200)
        quality: качество JPEG (1-100, по умолчанию 95)
    
    Returns:
        список JPEG изображений в виде bytes (каждая страница → JPEG)
    
    Raises:
        FileNotFoundError: если файл не найден
        ValueError: если PDF пустой или повреждён
    """
    # Проверка файла
    abs_path = _load_pdf(file_path)
    
    try:
        log(f"Начало конвертации PDF → JPEG (DPI: {dpi}, Quality: {quality})")
        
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
        
        # Преобразование каждой страницы в JPEG bytes
        jpg_bytes_list = []
        
        for page_num in range(pdf_document.page_count):
            log(f"Обработка страницы {page_num + 1}/{pdf_document.page_count}")
            
            # Получение страницы
            page = pdf_document[page_num]
            
            # Рендеринг страницы в pixmap с заданным DPI
            pix = page.get_pixmap(matrix=mat, alpha=False)  # JPEG не поддерживает alpha
            
            # Конвертация pixmap в PIL Image
            img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
            
            # Конвертация PIL Image в JPEG bytes
            jpg_data = _pil_image_to_bytes(img, quality=quality)
            jpg_bytes_list.append(jpg_data)
        
        # Закрытие PDF документа
        pdf_document.close()
        
        log_success(f"Конвертация завершена: {len(jpg_bytes_list)} страниц")
        return jpg_bytes_list
    
    except Exception as e:
        log_error(f"Ошибка при конвертации PDF: {str(e)}")
        raise


def save_jpg_pages(pages: List[bytes], output_dir: str, prefix: str = "page", source_filename: str = None) -> List[str]:
    """
    Сохранение JPEG страниц на диск
    
    Args:
        pages: список JPEG изображений в bytes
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
    
    for idx, jpg_data in enumerate(pages, 1):
        # Формирование имени файла: <имя_pdf>_<номер>.jpg
        filename = f"{base_name}_{idx}.jpg"
        filepath = os.path.join(output_dir, filename)
        
        # Запись JPEG bytes на диск
        with open(filepath, 'wb') as f:
            f.write(jpg_data)
        
        saved_files.append(filepath)
        log(f"Сохранено: {filename}")
    
    log_success(f"Все страницы сохранены: {len(saved_files)} файлов")
    return saved_files