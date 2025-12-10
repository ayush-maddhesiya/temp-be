import os
from typing import List
from app.models.schemas import FileItem

def write_files_recursive(file_items: List[FileItem], base_path: str):
    for item in file_items:
        item_path = os.path.join(base_path, item.name)

        if item.type == "folder":
            os.makedirs(item_path, exist_ok=True)
            if item.children:
                write_files_recursive(item.children, item_path)
        elif item.type == "file":
            os.makedirs(os.path.dirname(item_path), exist_ok=True)
            with open(item_path, "w", encoding="utf-8") as f:
                f.write(item.content or "")