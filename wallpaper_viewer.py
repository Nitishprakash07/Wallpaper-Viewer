from tkinter import *
from PIL import ImageTk, Image
import os


def rotate_image():
        global counter
        img_label.config(image=img_array[counter%len(img_array)])
        counter = counter + 1


counter = 1
root = Tk()
root.title('Wallpaper Viewer')
# root.geometry('400x500')
root.configure(background='black')

files = os.listdir(r'D:\Coding\Tkinter\Wallpaper Viewer\Omen wallpapers')

img_array = []
for file in files:
        img = Image.open(os.path.join(r'D:\Coding\Tkinter\Wallpaper Viewer\Omen wallpapers',file))
        resized_img = img.resize((1600,900))
        img_array.append(ImageTk.PhotoImage(resized_img))

img_label = Label(root, image=img_array[0])
img_label.pack(pady=(20,5))


next_btn = Button(root, text='Next', bg='green', fg='white', width=15, height=2, command=rotate_image)
next_btn.pack(pady=(10,5))

root.mainloop()