import os
import sys
import win32api
import win32con
import pystray
from pystray import MenuItem as item
from PIL import Image, ImageDraw

def change_resolution(width, height):
    """Функция безопасного изменения разрешения экрана"""
    try:
        devmode = win32api.EnumDisplaySettings(None, win32con.ENUM_CURRENT_SETTINGS)
        devmode.PelsWidth = width
        devmode.PelsHeight = height

        flags = win32con.CDS_UPDATEREGISTRY | win32con.CDS_TEST
        result = win32api.ChangeDisplaySettings(devmode, flags)

        if result == win32con.DISP_CHANGE_SUCCESSFUL:
            win32api.ChangeDisplaySettings(devmode, win32con.CDS_UPDATEREGISTRY)
            print(f"Экран изменен на {width}x{height}")
        else:
            print(f"Ошибка: Разрешение {width}x{height} отклонено системой.")
    except Exception as e:
        print(f"Произошла ошибка: {e}")

def create_image():
    """Генерирует простую иконку (мониторчик) для системного трея"""
    image = Image.new('RGB', (64, 64), color=(41, 128, 185)) # Синий фон
    dc = ImageDraw.Draw(image)
    # Рисуем контур экрана
    dc.rectangle([10, 15, 54, 45], fill=(255, 255, 255), outline=(0, 0, 0))
    # Рисуем ножку монитора
    dc.rectangle([28, 45, 36, 52], fill=(255, 255, 255))
    dc.rectangle([20, 52, 44, 55], fill=(255, 255, 255))
    return image

def on_quit(icon, item):
    """Выход из приложения"""
    icon.stop()

# Создаем меню для иконки в трее
menu = pystray.Menu(
    item('Режим 21:9 (3440 x 1440)', lambda: change_resolution(3440, 1440)),
    item('Режим 16:9 (2560 x 1440)', lambda: change_resolution(2560, 1440)),
    item('Режим 16:9 (1920 x 1080)', lambda: change_resolution(1920, 1080)),
    pystray.Menu.SEPARATOR,
    item('Выход', on_quit)
)

# Запуск иконки в системном трее
icon = pystray.Icon("Экран", create_image(), "Управление экраном", menu)
icon.run()
