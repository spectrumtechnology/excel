import os
import shutil
import time
import tkinter as tk
from tkinter import ttk
import threading

DESKTOP_PATH = os.path.join(os.path.expanduser("~"), "Desktop")
VAULT_PATH = os.path.join(os.path.expanduser("~"), "Documents", "Excel_Vault_Storage")

if not os.path.exists(VAULT_PATH):
    os.makedirs(VAULT_PATH)

class ExcelVaultApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Excel Vault - Auto Backup Software")
        self.root.geometry("550x400")
        self.root.resizable(False, False)
        self.is_monitoring = True

        title_label = tk.Label(root, text="Excel Vault (Desktop Auto-Saver)", font=("Arial", 14, "bold"), fg="#1a73e8")
        title_label.pack(pady=10)

        self.status_label = tk.Label(root, text="স্ট্যাটাস: ডেস্কটপ মনিটরিং চালু আছে...", font=("Arial", 10), fg="green")
        self.status_label.pack(pady=5)

        self.tree = ttk.Treeview(root, columns=("File Name", "Saved Time"), show="headings", height=10)
        self.tree.heading("File Name", text="সেভ হওয়া এক্সেল ফাইল")
        self.tree.heading("Saved Time", text="সময় ও তারিখ")
        self.tree.column("File Name", width=330)
        self.tree.column("Saved Time", width=180)
        self.tree.pack(pady=10, padx=20)

        open_btn = tk.Button(root, text="ভল্ট ফোল্ডার ওপেন করুন", command=self.open_vault_folder, bg="#28a745", fg="white", font=("Arial", 10, "bold"))
        open_btn.pack(pady=5)

        self.monitor_thread = threading.Thread(target=self.monitor_desktop, daemon=True)
        self.monitor_thread.start()
        self.load_existing_files()

    def load_existing_files(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for file in os.listdir(VAULT_PATH):
            if file.endswith((".xlsx", ".xls")):
                file_path = os.path.join(VAULT_PATH, file)
                mod_time = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(os.path.getmtime(file_path)))
                self.tree.insert("", "end", values=(file, mod_time))

    def monitor_desktop(self):
        while self.is_monitoring:
            try:
                for file in os.listdir(DESKTOP_PATH):
                    if file.endswith((".xlsx", ".xls")) and not file.startswith("~$"):
                        src = os.path.join(DESKTOP_PATH, file)
                        dst = os.path.join(VAULT_PATH, file)
                        if not os.path.exists(dst) or os.path.getmtime(src) > os.path.getmtime(dst):
                            shutil.copy2(src, dst)
                            self.root.after(0, self.load_existing_files)
            except Exception:
                pass
            time.sleep(3)

    def open_vault_folder(self):
        os.startfile(VAULT_PATH)

if __name__ == "__main__":
    root = tk.Tk()
    app = ExcelVaultApp(root)
    root.mainloop()
