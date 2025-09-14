from customtkinter import *
from PIL import Image

window = CTk(fg_color="#99bf1b")
window.geometry("600x600")
window.title("Easy Edirotor")

image = Image.open("images.png")
image_ctk = CTkImage(light_image=image, size=(450, 450))

lbl_image = CTkLabel(window, image=image_ctk, text="",compound="top")
lbl_image.pack(padx=5, pady=5)

btn_frame = CTkFrame(window, width=500, height=200)
btn_frame.pack(padx=50, pady=10)
btn_frame.pack_propagate(False)

btn_rotate = CTkButton(btn_frame, text="Rotate", width=70)
btn_rotate.grid(column=0, row=0, padx=5, pady=5, sticky="w")

def to_rotate(img):
    pass

def to_bw():
    pass

def to_blur(img):
    global image
    image = image.filter(ImageFilter.BLUR)
    image_ctk.configure(light_image=image)
    lbl_image.configure(image=image_ctk)


btn_rotate.configure(command=to_rotate)
btn_bw.configure(command=to_bw)
btn_blur.configure(command=to_blur)












window.mainloop()