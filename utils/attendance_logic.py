from datetime import datetime
from database.db import get_connection

# 🔥 NEW IMPORT (for popup)
import tkinter as tk
from tkinter import messagebox


def mark_attendance(name):
    conn = get_connection()
    cursor = conn.cursor()

    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    # check duplicate
    cursor.execute(
        "SELECT * FROM attendance WHERE name=? AND date=?",
        (name, date)
    )

    if cursor.fetchone():
        conn.close()
        return

    cursor.execute(
        "INSERT INTO attendance (name, date, time) VALUES (?, ?, ?)",
        (name, date, time)
    )

    conn.commit()
    conn.close()

    # ✅ TERMINAL ALERT
    print(f"✅ Attendance saved in DB for {name}")

    # 🔥 POPUP ALERT
    root = tk.Tk()
    root.withdraw()
    messagebox.showinfo("Attendance", f"{name} marked present!")