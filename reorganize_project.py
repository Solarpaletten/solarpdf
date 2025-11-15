#!/usr/bin/env python3
"""
Скрипт реорганизации проекта SOLARPDF
Переносит файлы в правильную структуру согласно архитектуре
"""

import os
import shutil
import glob

def reorganize_project():
    """Реорганизация структуры проекта SOLARPDF"""
    
    print("=" * 60)
    print("SOLARPDF: Реорганизация структуры проекта")
    print("=" * 60)
    print()
    
    # Получаем корневую директорию проекта
    project_root = os.path.dirname(os.path.abspath(__file__))
    print(f"📁 Корень проекта: {project_root}")
    print()
    
    # 1. Перенос файлов из корня в core/
    print("🔧 Шаг 1: Перенос файлов в core/")
    core_files = ['converter_pdf_png.py', 'logger.py']
    for filename in core_files:
        src = os.path.join(project_root, filename)
        dst = os.path.join(project_root, 'core', filename)
        if os.path.exists(src):
            shutil.move(src, dst)
            print(f"   ✓ {filename} → core/")
        else:
            print(f"   ⊘ {filename} уже в правильном месте")
    print()
    
    # 2. Перенос файлов из files2/ в core/
    print("🔧 Шаг 2: Перенос файлов из files2/ в core/")
    files2_dir = os.path.join(project_root, 'files2')
    if os.path.exists(files2_dir):
        core_files_from_files2 = [
            'converter_pdf_jpg.py',
            'converter_pdf_gif.py',
            'pdf_splitter.py',
            'utils.py'
        ]
        for filename in core_files_from_files2:
            src = os.path.join(files2_dir, filename)
            dst = os.path.join(project_root, 'core', filename)
            if os.path.exists(src):
                shutil.move(src, dst)
                print(f"   ✓ {filename} → core/")
        
        # Перенос solarpdf.py в cli/
        solarpdf_src = os.path.join(files2_dir, 'solarpdf.py')
        solarpdf_dst = os.path.join(project_root, 'cli', 'solarpdf.py')
        if os.path.exists(solarpdf_src):
            shutil.move(solarpdf_src, solarpdf_dst)
            print(f"   ✓ solarpdf.py → cli/")
        
        # Удаление files2/
        print("   🗑  Удаление files2/")
        shutil.rmtree(files2_dir)
    else:
        print("   ⊘ files2/ не найдена")
    print()
    
    # 3. Удаление .pyc файлов
    print("🔧 Шаг 3: Удаление .pyc файлов из корня")
    pyc_files = glob.glob(os.path.join(project_root, '*.pyc'))
    for pyc_file in pyc_files:
        os.remove(pyc_file)
        print(f"   ✓ Удалён: {os.path.basename(pyc_file)}")
    if not pyc_files:
        print("   ⊘ .pyc файлы не найдены")
    print()
    
    # 4. Очистка __pycache__
    print("🔧 Шаг 4: Очистка __pycache__")
    pycache_dirs = []
    for root, dirs, files in os.walk(project_root):
        if '__pycache__' in dirs:
            pycache_path = os.path.join(root, '__pycache__')
            pycache_dirs.append(pycache_path)
    
    for pycache_dir in pycache_dirs:
        shutil.rmtree(pycache_dir)
        rel_path = os.path.relpath(pycache_dir, project_root)
        print(f"   ✓ Удалён: {rel_path}")
    if not pycache_dirs:
        print("   ⊘ __pycache__ директории не найдены")
    print()
    
    # 5. Проверка финальной структуры
    print("🔧 Шаг 5: Проверка финальной структуры")
    print()
    print("📦 Структура core/:")
    core_dir = os.path.join(project_root, 'core')
    if os.path.exists(core_dir):
        for item in sorted(os.listdir(core_dir)):
            if not item.startswith('__pycache__'):
                print(f"   ✓ core/{item}")
    print()
    
    print("📦 Структура cli/:")
    cli_dir = os.path.join(project_root, 'cli')
    if os.path.exists(cli_dir):
        for item in sorted(os.listdir(cli_dir)):
            if not item.startswith('__pycache__'):
                print(f"   ✓ cli/{item}")
    print()
    
    print("=" * 60)
    print("✅ Реорганизация завершена успешно!")
    print("=" * 60)
    print()
    print("Следующие шаги:")
    print("1. Запустите: python example_usage.py")
    print("2. Проверьте, что конвертация работает")
    print()


if __name__ == '__main__':
    try:
        reorganize_project()
    except Exception as e:
        print(f"\n❌ Ошибка: {e}")
        import traceback
        traceback.print_exc()
