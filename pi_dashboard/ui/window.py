import tkinter as tk
from ui.styles import Styles
from ui.navbar import Navbar

class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Pi Dashboard")
        self.geometry("1024x600") # Default for testing, will go fullscreen
        self.configure(bg=Styles.BG_DARK)

        # Fullscreen for Pi
        self.attributes('-fullscreen', True)
        # Bind Escape to exit fullscreen/close for debug
        self.bind("<Escape>", lambda e: self.destroy())

        # Main container
        self.container = tk.Frame(self, bg=Styles.BG_DARK)
        self.container.pack(side="top", fill="both", expand=True)

        # Navbar
        self.navbar = Navbar(self, self.navigate)
        self.navbar.pack(side="bottom", fill="x")

        self.frames = {}
        self.current_frame = None

    def add_frame(self, name, frame_class, **kwargs):
        frame = frame_class(self.container, **kwargs)
        self.frames[name] = frame
        frame.grid(row=0, column=0, sticky="nsew")

        # Configure grid weight for container so frames fill it
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        # Hide initially
        frame.grid_remove()

    def navigate(self, scene_name):
        if scene_name in self.frames:
            if self.current_frame:
                self.current_frame.grid_remove()

            frame = self.frames[scene_name]
            frame.grid()
            self.current_frame = frame

            # Update navbar state
            self.navbar.set_active(scene_name)

            # Optional: Call on_show if frame has it
            if hasattr(frame, 'on_show'):
                frame.on_show()

    def start(self):
        self.navigate("home")
        self.mainloop()
