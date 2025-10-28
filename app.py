# app.py
import tkinter as tk
import customtkinter as ctk
from tkinter import filedialog
import os
import time
import threading
import back_engine

# 🌿 UI Setup
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("green")

class AntivirusApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("🛡️ Smart Antivirus Scanner")
        self.geometry("820x580")
        self.resizable(False, False)
        self.configure(bg="#F2EFEA")  # Warm cream background

        # Title
        title = ctk.CTkLabel(self, text="Smart Antivirus",
                             font=("Segoe UI Semibold", 32),
                             text_color="#2C2A28")
        title.pack(pady=(25, 5))

        subtitle = ctk.CTkLabel(self, text="Lightweight Threat Detection System",
                                font=("Segoe UI", 14, "italic"),
                                text_color="#5C5C5C")
        subtitle.pack(pady=(0, 15))

        # Buttons frame
        button_frame = ctk.CTkFrame(self, fg_color="#DDE5B6", corner_radius=20)
        button_frame.pack(pady=15, padx=25, fill="x")

        file_btn = ctk.CTkButton(button_frame, text="Scan File",
                                 fg_color="#52796F", hover_color="#354F52",
                                 font=("Segoe UI", 14),
                                 command=self.scan_file)
        file_btn.pack(pady=10, padx=20, fill="x")

        folder_btn = ctk.CTkButton(button_frame, text="Scan Folder",
                                   fg_color="#84A98C", hover_color="#52796F",
                                   font=("Segoe UI", 14),
                                   command=self.scan_folder)
        folder_btn.pack(pady=10, padx=20, fill="x")

        # Progress Bar
        self.progress_label = ctk.CTkLabel(self, text="", font=("Segoe UI", 13))
        self.progress_label.pack(pady=(10, 0))

        self.progressbar = ctk.CTkProgressBar(self, width=500, height=20, corner_radius=10)
        self.progressbar.set(0)
        self.progressbar.pack(pady=10)

        # Result area (scrollable frame)
        self.result_frame = ctk.CTkScrollableFrame(self, width=720, height=250, fg_color="#F0F0F0")
        self.result_frame.pack(pady=20)

        # Footer
        footer = ctk.CTkLabel(self, text="Developed for Advanced Operating System Project | © 2025",
                              font=("Segoe UI", 11),
                              text_color="#6B705C")
        footer.pack(pady=(5, 10))

    # --- SCAN LOGIC ---

    def scan_file(self):
        file_path = filedialog.askopenfilename()
        if not file_path:
            return
        threading.Thread(target=self.start_scan, args=([file_path],)).start()

    def scan_folder(self):
        folder_path = filedialog.askdirectory()
        if not folder_path:
            return
        file_list = []
        for root, _, files in os.walk(folder_path):
            for file in files:
                file_list.append(os.path.join(root, file))
        threading.Thread(target=self.start_scan, args=(file_list,)).start()

    def start_scan(self, files):
        self.clear_results()
        total = len(files)
        if total == 0:
            return

        self.progressbar.set(0)
        self.progress_label.configure(text="Scanning files... Please wait ⏳")

        for i, file in enumerate(files):
            time.sleep(0.4)  # simulate scanning time for animation
            result = back_engine.scan_file(file)
            self.display_result(result)
            progress = (i + 1) / total
            self.progressbar.set(progress)
            self.update_idletasks()

        self.progress_label.configure(text="✅ Scan Completed")

    # --- DISPLAY LOGIC ---

    def display_result(self, result):
        # Create container box
        box_color = "#C7F9CC" if result["status"] == "clean" else "#FFB3B3"
        text_color = "#1B4332" if result["status"] == "clean" else "#7B0202"
        symbol = "✅" if result["status"] == "clean" else "❌"

        frame = ctk.CTkFrame(self.result_frame, fg_color=box_color, corner_radius=10)
        frame.pack(fill="x", pady=6, padx=10)

        file_label = ctk.CTkLabel(frame, text=f"{symbol} {result['file']}",
                                  font=("Segoe UI Semibold", 14),
                                  text_color=text_color)
        file_label.pack(anchor="w", padx=10, pady=4)

        detail_label = ctk.CTkLabel(frame, text=result["detail"],
                                    font=("Segoe UI", 12),
                                    text_color=text_color)
        detail_label.pack(anchor="w", padx=30, pady=(0, 8))

    def clear_results(self):
        for widget in self.result_frame.winfo_children():
            widget.destroy()
        self.progressbar.set(0)
        self.progress_label.configure(text="")

if __name__ == "__main__":
    app = AntivirusApp()
    app.mainloop()
