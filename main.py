import json
import ssl
import tkinter as tk
from tkinter import messagebox
import urllib.error
import urllib.request

BACKEND_URL = "https://tube-radar.onrender.com/recommend"

BG = "#cb3b09"
FG = "#eceada"
ACCENT = "#6e0f2d"
FONT = "TT Fors Bold"


def get_text():
    topic = entry_1.get().strip()
    if not topic:
        messagebox.showwarning("TubeRadar", "Please enter a topic first.")
        return

    button_1.config(state="disabled", text="Searching...")
    window.update()

    try:
        payload = json.dumps({"topic": topic}).encode("utf-8")
        req = urllib.request.Request(
            BACKEND_URL,
            data=payload,
            headers={
                "Content-Type": "application/json",
                "User-Agent": "TubeRadar/1.0",
            },
            method="POST",
        )
        with urllib.request.urlopen(
            req, timeout=60, context=ssl.create_default_context()
        ) as response:
            raw_body = response.read().decode("utf-8")
            data = json.loads(raw_body)
            answer_label.config(text=data.get("result", "No recommendations returned."))

    except urllib.error.HTTPError as e:
        error_details = e.read().decode("utf-8", errors="ignore")
        messagebox.showerror("TubeRadar", f"Server Error ({e.code}):\n{error_details or e.reason}")
    except urllib.error.URLError as e:
        messagebox.showerror(
            "TubeRadar",
            f"Connection Failed:\n{e.reason}\n\nCheck your BACKEND_URL and internet connection.",
        )
    except TimeoutError:
        messagebox.showerror(
            "TubeRadar",
            "The server took too long to wake up. Please click again in a few seconds.",
        )
    except Exception as e:
        messagebox.showerror("TubeRadar", f"Something went wrong:\n{e}")
    finally:
        button_1.config(state="normal", text="best channels to watch")


window = tk.Tk()
window.title("TubeRadar")
window.geometry("800x800+100+100")
window.configure(bg=BG)

header = tk.Label(window, text="TubeRadar", font=(FONT, 30, "bold", "underline"), fg=FG, bg=BG)
header.pack(pady=10)

label_1 = tk.Label(window, text="Topics & themes —", font=(FONT, 16, "bold", "underline"), fg=FG, bg=BG)
label_1.pack(pady=20, padx=20, anchor="w")

entry_1 = tk.Entry(window, bg=FG, fg=ACCENT, font=(FONT, 16), borderwidth=0, relief="flat")
entry_1.pack()

button_1 = tk.Button(
    window,
    bg=FG,
    fg=ACCENT,
    font=(FONT, 16),
    text="best channels to watch",
    command=get_text,
)
button_1.pack(pady=10)

answer_label = tk.Label(
    window,
    text="",
    font=(FONT, 12),
    fg=FG,
    bg=BG,
    justify="left",
    wraplength=740,
)
answer_label.pack(pady=10)
window.update_idletasks()
window.deiconify()
window.lift()
window.attributes("-topmost", True)
window.after_idle(window.attributes, "-topmost", False)
window.focus_force()
entry_1.focus_set()

window.mainloop()



