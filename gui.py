import sys
import threading
import tkinter as tk
from tkinter import messagebox
from pathlib import Path
from downloader import download

root = tk.Tk()
root.title("Downloader Test")
root.geometry("520x120")
root.resizable(False, False)
entry = tk.Entry(root, width=66)
entry.pack(padx=12, pady=(18, 10), fill="x")
entry.focus_set()
folder = (Path(sys.executable).parent if getattr(sys, "frozen", False) else Path(__file__).resolve().parent) / "downloads"

def finished(ok, message):
    button.config(state="normal", text="확인")
    entry.config(state="normal")
    if ok:
        messagebox.showinfo("완료", message)
    else:
        messagebox.showerror("실패", message)

def run(url):
    try:
        folder.mkdir(parents=True, exist_ok=True)
        index = 1
        while any(folder.glob(f"{index:04d}.*")):
            index += 1
        path = download(url, folder, index)
        root.after(0, finished, True, f"다운로드 완료\n{path}")
    except Exception as exc:
        root.after(0, finished, False, str(exc))

def submit(event=None):
    if str(button["state"]) == "disabled":
        return
    url = entry.get().strip()
    if not url:
        messagebox.showwarning("입력 확인", "이미지 URL을 입력하세요.")
        return
    button.config(state="disabled", text="다운로드 중")
    entry.config(state="disabled")
    threading.Thread(target=run, args=(url,), daemon=True).start()

button = tk.Button(root, text="확인", command=submit, width=15)
button.pack(pady=4)
root.bind("<Return>", submit)
root.mainloop()
