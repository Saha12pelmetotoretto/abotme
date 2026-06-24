import webbrowser
from pathlib import Path
from PIL import Image, ImageTk


def open_url(url):
    """Открывает ссылку в браузере по умолчанию."""
    webbrowser.open_new(url)


def get_media_path(filename):
    """Ищет файл в папке media относительно проекта."""
    current_file = Path(__file__).resolve()
    base_dir = current_file.parent.parent.parent
    media_path = base_dir / "media" / filename

    if media_path.exists():
        return media_path

    # Fallback: поиск относительно текущей рабочей директории
    cwd = Path.cwd()
    media_path = cwd / "media" / filename
    if media_path.exists():
        return media_path

    print(f"⚠ Изображение не найдено: {filename}")
    return None


def load_image(filename, size=None):
    """Загружает изображение из папки media."""
    image_path = get_media_path(filename)
    if image_path is None or not image_path.exists():
        return None
    try:
        img = Image.open(image_path)
        if size:
            img = img.resize(size, Image.Resampling.LANCZOS)
        return ImageTk.PhotoImage(img)
    except Exception as e:
        print(f"Ошибка загрузки изображения {filename}: {e}")
        return None