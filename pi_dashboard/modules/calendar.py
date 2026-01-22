from ics import Calendar
import requests
import datetime

class CalendarService:
    def __init__(self, ics_url):
        self.ics_url = ics_url

    def fetch_events(self):
        if not self.ics_url:
            return []

        try:
            response = requests.get(self.ics_url, timeout=15)
            response.raise_for_status()
            c = Calendar(response.text)

            events = list(c.events)
            # Filter for future events only
            now = datetime.datetime.now(datetime.timezone.utc)
            upcoming = [e for e in events if e.begin > now]

            # Sort by date
            upcoming.sort(key=lambda x: x.begin)

            return upcoming[:10] # Return top 10
        except Exception as e:
            print(f"Calendar Error: {e}")
            return []
