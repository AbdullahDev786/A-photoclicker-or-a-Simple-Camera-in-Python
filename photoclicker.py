import cv2
import os
from datetime import datetime
from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

# ---------- Create Save Folder ----------
save_dir = "Captured_Images"
if not os.path.exists(save_dir):
    os.makedirs(save_dir)

# ---------- Initialize Camera ----------
camera = cv2.VideoCapture(0)

# ---------- Create Main Window ----------
root = Tk()
root.title("📸 Camera App by Abdullah")
root.geometry("800x600")
root.configure(bg="#111")

# ---------- Live Feed Label ----------
lmain = Label(root, bg="#111")
lmain.pack(pady=20)

# ---------- Function to Show Camera Feed ----------
def show_frame():
    ret, frame = camera.read()
    if ret:
        # Convert the image to RGB for Tkinter
        cv2image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(cv2image)
        imgtk = ImageTk.PhotoImage(image=img)
        lmain.imgtk = imgtk
        lmain.configure(image=imgtk)
    lmain.after(10, show_frame)

# ---------- Capture Photo Function ----------
def capture_photo():
    ret, frame = camera.read()
    if ret:
        filename = datetime.now().strftime("%Y-%m-%d_%H-%M-%S") + ".jpg"
        filepath = os.path.join(save_dir, filename)
        cv2.imwrite(filepath, frame)
        messagebox.showinfo("Photo Captured ✅", f"Saved: {filepath}")
    else:
        messagebox.showerror("Error ❌", "Failed to capture photo!")

# ---------- Exit Function ----------
def exit_app():
    camera.release()
    root.destroy()

# ---------- Buttons ----------
btn_frame = Frame(root, bg="#111")
btn_frame.pack(pady=10)

capture_btn = Button(btn_frame, text="📸 Capture Photo", command=capture_photo,
                     font=("Poppins", 14), bg="#00b894", fg="white",
                     relief="flat", padx=20, pady=10)
capture_btn.grid(row=0, column=0, padx=20)

exit_btn = Button(btn_frame, text="❌ Exit", command=exit_app,
                  font=("Poppins", 14), bg="#d63031", fg="white",
                  relief="flat", padx=20, pady=10)
exit_btn.grid(row=0, column=1, padx=20)

# ---------- Start the Live Feed ----------
show_frame()

# ---------- Run the App ----------
root.mainloop()
