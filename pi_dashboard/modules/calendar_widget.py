import tkinter as tk
from ui.styles import Styles
from modules.calendar import CalendarService
import threading
import datetime

class CalendarWidget(tk.Frame):
    def __init__(self, parent, config_manager):
        super().__init__(parent, bg=Styles.BG_PANEL)
        self.config = config_manager

        tk.Label(self, text="Upcoming Events", font=Styles.FONT_LARGE, bg=Styles.BG_PANEL, fg=Styles.FG_LIGHT).pack(pady=Styles.PADDING_MEDIUM)

        self.events_frame = tk.Frame(self, bg=Styles.BG_PANEL)
        self.events_frame.pack(fill="both", expand=True, padx=Styles.PADDING_MEDIUM)

        self.after(1000, self.update_calendar)

    def update_calendar(self):
        url = self.config.get("calendar", "ics_url")
        if not url:
            self.render_empty("No Calendar URL configured")
            return

        service = CalendarService(url)

        def fetch():
            events = service.fetch_events()
            self.after(0, lambda: self.render_events(events))

        threading.Thread(target=fetch, daemon=True).start()

        # Schedule next update in 15 mins
        self.after(15 * 60 * 1000, self.update_calendar)

    def render_empty(self, message):
        for widget in self.events_frame.winfo_children():
            widget.destroy()
        tk.Label(self.events_frame, text=message, font=Styles.FONT_SMALL, bg=Styles.BG_PANEL, fg=Styles.ACCENT_3).pack()

    def render_events(self, events):
        for widget in self.events_frame.winfo_children():
            widget.destroy()

        if not events:
            self.render_empty("No upcoming events found.")
            return

        for event in events:
            row = tk.Frame(self.events_frame, bg=Styles.BG_PANEL)
            row.pack(fill="x", pady=5)

            # Date/Time
            # Handle timezone naive/aware issues simply
            dt = event.begin
            date_str = dt.strftime("%a, %d %b")
            time_str = dt.strftime("%H:%M")

            tk.Label(row, text=f"{date_str} {time_str}", font=("Helvetica", 14, "bold"), width=15, anchor="w", bg=Styles.BG_PANEL, fg=Styles.ACCENT_1).pack(side="left")
            tk.Label(row, text=event.name, font=("Helvetica", 14), anchor="w", bg=Styles.BG_PANEL, fg=Styles.FG_LIGHT).pack(side="left", fill="x", expand=True)
