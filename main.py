
import os
import tkinter as tk
from tkinter import messagebox
import webbrowser
from urllib.parse import quote_plus

from dotenv import load_dotenv
from groq import Groq



load_dotenv()

API_KEY = os.getenv("API_KEY")
client = Groq(api_key=API_KEY) if API_KEY else None



BG = "#cb3b09"
FG = "#eceada"
ACCENT = "#6e0f2d"
FONT = "TT Fors Bold"


def get_demo_recommendations(topic):

    recommendations = {
        "python": """
🐍 PYTHON CHANNELS

1. Corey Schafer
   Detailed Python tutorials.

2. Tech With Tim
   Python projects and coding.

3. Programming with Mosh
   Beginner-friendly programming lessons.
""",

        "technology": """
💻 TECHNOLOGY CHANNELS

1. Marques Brownlee
   Technology reviews.

2. Linus Tech Tips
   Computers and hardware.

3. Mrwhosetheboss
   Smartphone reviews.
""",

        "gaming": """
🎮 GAMING CHANNELS

1. Markiplier
   Gaming and entertainment.

2. jacksepticeye
   Gaming videos and commentary.

3. IGN
   Gaming news and reviews.
""",

        "science": """
🔬 SCIENCE CHANNELS

1. Veritasium
   Fascinating scientific explanations.

2. Vsauce
   Science and curiosity.

3. Kurzgesagt
   Animated educational videos.
"""
    }

    return recommendations.get(
        topic.lower(),
        f"""
🔍 CHANNEL SUGGESTIONS FOR {topic.upper()}

1. Search for {topic} tutorials.
   Learn new concepts.

2. Explore {topic} educational channels.
   Discover useful content.

3. Discover popular {topic} creators.
   Find interesting videos.

Use the YouTube search button below
to explore more channels!
"""
    )



def get_text():

    topic = entry_1.get().strip()

    if not topic:
        messagebox.showwarning(
            "TubeRadar",
            "Please enter a topic first."
        )
        return

    
    if not client:
        answer_label.config(
            text="🔍 DEMO MODE\n\n" +
            get_demo_recommendations(topic)
        )
        return

    button_1.config(
        state="disabled",
        text="Searching..."
    )

    window.update_idletasks()

    try:

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",

            messages=[{
                "role": "user",
                "content": (
                    f"Recommend what channels to watch if I like {topic}. "
                    "Give a short point-to-point answer in a way matching "
                    "the given topic and use emojis matching the topic. "
                    "Remove the * symbols and use sufficient spacing "
                    "to make the answer look elegant and less congested."
                ),
            }],
        )

        answer_label.config(
            text=response.choices[0].message.content
        )

    except Exception as e:

        messagebox.showerror(
            "TubeRadar",
            f"Something went wrong:\n{e}"
        )

    finally:

        button_1.config(
            state="normal",
            text="best channels to watch"
        )



def search_youtube():

    topic = entry_1.get().strip()

    if not topic:
        messagebox.showwarning(
            "TubeRadar",
            "Please enter a topic first."
        )
        return

    url = (
        "https://www.youtube.com/results?search_query="
        + quote_plus(topic + " best channels")
    )

    webbrowser.open(url)



window = tk.Tk()

window.title("TubeRadar")
window.geometry("800x800")
window.configure(bg=BG)



header = tk.Label(
    window,
    text="TubeRadar",
    font=(FONT, 30, "bold", "underline"),
    fg=FG,
    bg=BG
)
header.pack(pady=10)



label_1 = tk.Label(
    window,
    text="Topics & themes —",
    font=(FONT, 16, "bold", "underline"),
    fg=FG,
    bg=BG
)
label_1.pack(pady=20, padx=20, anchor="w")



entry_1 = tk.Entry(
    window,
    bg=FG,
    fg=ACCENT,
    font=(FONT, 16),
    borderwidth=0,
    relief="flat"
)
entry_1.pack()


button_1 = tk.Button(
    window,
    bg=FG,
    fg=ACCENT,
    font=(FONT, 16),
    text="best channels to watch",
    command=get_text
)
button_1.pack(pady=10)



answer_label = tk.Label(
    window,
    text="",
    font=(FONT, 12),
    fg=FG,
    bg=BG,
    justify="left",
    wraplength=740
)
answer_label.pack(pady=10)



search_button = tk.Button(
    window,
    bg=FG,
    fg=ACCENT,
    font=(FONT, 14),
    text="Explore on YouTube",
    command=search_youtube
)
search_button.pack(pady=5)



window.mainloop()


