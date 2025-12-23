import tkinter as tk
from instagram_api import get_insights
from analyzer import analyze
from telegram_alert import send_alert

def start_app():
    root = tk.Tk()
    root.title("Instagram Growth Full")

    def run():
        data = get_insights()
        hot = analyze(data.get("data",[]))
        for p in hot:
            send_alert("🔥 Growth opportunity detected")

    tk.Button(root,text="Run Analysis",command=run).pack(pady=20)
    root.mainloop()
