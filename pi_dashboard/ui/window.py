import tkinter as tk
from ui.styles import Styles
from ui.menu_overlay import MenuOverlay

class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Pi Dashboard")
        self.geometry("1920x1080") # 1080p target
        self.configure(bg=Styles.BG_DARK)

        # Fullscreen for Pi
        self.attributes('-fullscreen', True)
        # Bind Escape to exit fullscreen/close for debug
        self.bind("<Escape>", lambda e: self.destroy())

        # Main container
        self.container = tk.Frame(self, bg=Styles.BG_DARK)
        self.container.pack(fill="both", expand=True)

        # Store Frames
        self.frames = {}
        self.current_frame = None

        # Floating Menu Overlay
        self.menu_overlay = None

        # Menu Button (Hamburger) - Floating on top
        self.menu_btn = tk.Button(
            self,
            text="☰",
            font=("Helvetica", 24, "bold"), # Large icon
            bg=Styles.BG_PANEL,
            fg=Styles.FG_LIGHT,
            activebackground=Styles.ACCENT_1,
            relief="flat",
            command=self.show_menu
        )
        self.menu_btn.place(x=20, y=20, width=60, height=60) # Top-left corner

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

            # Optional: Call on_show if frame has it
            if hasattr(frame, 'on_show'):
                frame.on_show()

    def show_menu(self):
        if not self.menu_overlay:
            self.menu_overlay = MenuOverlay(self, self.navigate, self.hide_menu)

        # Raise to top and place
        self.menu_overlay.place(x=0, y=0, relheight=1.0, width=300)
        self.menu_overlay.lift()

    def hide_menu(self):
        if self.menu_overlay:
            self.menu_overlay.place_forget()

    def start(self):
        self.navigate("home")
        self.mainloop()
