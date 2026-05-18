import tkinter as tk
from tkinter import messagebox

from scanner import scan_host, scan_subnet, results
from utils import save_json, save_txt


def start_scan():
    target = entry_target.get()
    start_port = int(entry_start.get())
    end_port = int(entry_end.get())

    results.clear()

    if "/" in target:
        scan_subnet(target, start_port, end_port)
    else:
        scan_host(target, start_port, end_port)

    messagebox.showinfo("Done", "Scan completed!")


def save_results():
    save_json(results)
    save_txt(results)
    messagebox.showinfo("Saved", "Results saved (JSON + TXT)")


app = tk.Tk()
app.title("CyberPort Scanner Pro")
app.geometry("420x300")


tk.Label(app, text="Target (IP or Subnet)").pack()
entry_target = tk.Entry(app, width=40)
entry_target.pack()

tk.Label(app, text="Start Port").pack()
entry_start = tk.Entry(app)
entry_start.pack()

tk.Label(app, text="End Port").pack()
entry_end = tk.Entry(app)
entry_end.pack()


tk.Button(app, text="Start Scan", command=start_scan).pack(pady=10)
tk.Button(app, text="Save Results", command=save_results).pack()

app.mainloop()