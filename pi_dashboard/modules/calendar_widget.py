import tkinter as tk
from ui.styles import Styles
from modules.calendar import CalendarService
import threading
import datetime
import arrow

class CalendarWidget(tk.Frame):
    def __init__(self, parent, config_manager):
        super().__init__(parent, bg=Styles.BG_PANEL)
        self.config = config_manager

        # Header
        header = tk.Frame(self, bg=Styles.BG_PANEL)
        header.pack(fill="x", pady=20, padx=20)
        tk.Label(header, text="📅 Calendar", font=("Helvetica", 24, "bold"), bg=Styles.BG_PANEL, fg=Styles.FG_LIGHT).pack(side="left")

        # Event List Container (Scrollable could be good, but stick to list for now)
        self.events_frame = tk.Frame(self, bg=Styles.BG_PANEL)
        self.events_frame.pack(fill="both", expand=True, padx=20)

        self.after(1000, self.update_calendar)

    def update_calendar(self):
        url = self.config.get("calendar", "ics_url")
        if not url:
            self.render_empty("No Calendar URL set in Settings")
            return

        service = CalendarService(url)

        def fetch():
            try:
                events = service.fetch_events()
                # Filter past events and sort
                now = arrow.now()
                upcoming = [e for e in events if e.begin > now.shift(hours=-24)] # Show today's past events too
                upcoming.sort(key=lambda x: x.begin)
                self.after(0, lambda: self.render_events(upcoming[:8])) # Show top 8
            except Exception as e:
                self.after(0, lambda: self.render_empty(f"Error: {str(e)}"))

        threading.Thread(target=fetch, daemon=True).start()

        # Schedule next update in 15 mins
        self.after(15 * 60 * 1000, self.update_calendar)

    def render_empty(self, message):
        for widget in self.events_frame.winfo_children():
            widget.destroy()
        tk.Label(self.events_frame, text=message, font=Styles.FONT_MEDIUM, bg=Styles.BG_PANEL, fg=Styles.ACCENT_3, wraplength=400).pack(pady=20)

    def render_events(self, events):
        for widget in self.events_frame.winfo_children():
            widget.destroy()

        if not events:
            self.render_empty("No upcoming events.")
            return

        for event in events:
            row = tk.Frame(self.events_frame, bg="#2a2a2a", padx=10, pady=10) # Card style
            row.pack(fill="x", pady=5)

            # Date/Time Logic
            dt = arrow.get(event.begin) # Ensure it's an Arrow object
            now = arrow.now()

            if dt.date() == now.date():
                day_str = "TODAY"
                color = Styles.ACCENT_1
            elif dt.date() == now.shift(days=1).date():
                day_str = "TOMORROW"
                color = Styles.ACCENT_2
            else:
                day_str = dt.format("ddd D MMM").upper()
                color = Styles.FG_LIGHT

            time_str = dt.format("H:mm")

            # Left: Date/Time
            left_col = tk.Frame(row, bg="#2a2a2a", width=120)
            left_col.pack(side="left", fill="y")
            left_col.pack_propagate(False)

            tk.Label(left_col, text=day_str, font=("Helvetica", 10, "bold"), bg="#2a2a2a", fg=color, anchor="w").pack(fill="x")
            tk.Label(left_col, text=time_str, font=("Helvetica", 16), bg="#2a2a2a", fg=Styles.FG_LIGHT, anchor="w").pack(fill="x")

            # Right: Summary
            tk.Label(row, text=event.name, font=("Helvetica", 16), anchor="w", bg="#2a2a2a", fg=Styles.FG_LIGHT).pack(side="left", fill="x", expand=True, padx=10)
