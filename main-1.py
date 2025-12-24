import os
import shutil
import sys

def copy_files(source_dir, dest_dir):
    if not os.path.exists(source_dir):
        print(f"Помилка: папка {source_dir} не існує")
        return
    
    try:
        items = os.listdir(source_dir)
    except Exception as e:
        print(f"Помилка читання папки {source_dir}: {e}")
        return
    
    for item in items:
        item_path = os.path.join(source_dir, item)
        
        try:
            if os.path.isdir(item_path):
                copy_files(item_path, dest_dir)
            
            elif os.path.isfile(item_path):
                file_extension = os.path.splitext(item)[1]
                
                if file_extension:
                    folder_name = file_extension[1:]
                else:
                    folder_name = "no_extension"
                
                target_folder = os.path.join(dest_dir, folder_name)
                os.makedirs(target_folder, exist_ok=True)
                
                target_path = os.path.join(target_folder, item)
                shutil.copy2(item_path, target_path)
                print(f"Скопійовано: {item_path} -> {target_path}")
                
        except Exception as e:
            print(f"Помилка обробки {item_path}: {e}")
            continue

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Використання: python main-1.py <вихідна_папка> [папка_призначення]")
        sys.exit(1)
    
    source = sys.argv[1]
    
    if len(sys.argv) >= 3:
        destination = sys.argv[2]
    else:
        destination = "dist"
    
    print(f"Копіюємо файли з {source} в {destination}")
    print("-" * 50)
    
    try:
        os.makedirs(destination, exist_ok=True)
    except Exception as e:
        print(f"Помилка створення папки {destination}: {e}")
        sys.exit(1)
    
    copy_files(source, destination)
    
    print("-" * 50)
    print("Готово!")

