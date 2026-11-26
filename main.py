import sys 
import os
import numpy as np
import cv2 
from colorama import init  
from tkinter import Tk, filedialog

from matplotlib.pyplot import gray 

init()

Tk().withdraw()  # Скрыть главное окно Tkinter

if sys.platform == "win32":
    os.system("chcp 65001 > nul")
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')

print("Выберите изображение для обработки...")
file_path = filedialog.askopenfilename(filetype = [("Image files", "*.jpg;*.jpeg;*.png;*.bmp")])

if not file_path:
    print("Файл не выбран. Завершение программы.")
    sys.exit()

img = cv2.imread(file_path)

if img is None:
    print("Не удалось загрузить изображение. Проверьте путь к файлу.")
    sys.exit()

print(f'Картинка загружена ', file_path)
print(f'Размер картинки: ', img.shape)


# def get_terminal_size():
#     try:
#         return os.get_terminal_size()
#     except OSError:
#         return 240, 72

# width, height = get_terminal_size()
width, height = 360, 360    

resized_img = cv2.resize(img, (width, int(height*0.5)))
gray = cv2.cvtColor(resized_img, cv2.COLOR_BGR2GRAY)
chars = ".:-=+*#%@"
indisize = ((gray/255) * (len(chars) - 1)).astype(np.uint8)

def frame_to_ascii(frame):
    lines = []
    for y in range(frame.shape[0]):
        line = []
        for x in range(frame.shape[1]):
            b, g, r = frame[y, x]
            char = chars[indisize[y, x]]
            line.append(f"\033[38;2;{r};{g};{b}m{char}")
        lines.append("".join(line))
    return "\n".join(lines) + "\033[0m"


ascii_img = frame_to_ascii(resized_img)

sys.stdout.write("\033[H\033[J")
sys.stdout.write(ascii_img)
    