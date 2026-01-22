import tkinter as tk
from tkinter import ttk
from ui.styles import Styles
from modules.recipe_parser import RecipeParser
from ui.keyboard import OnScreenKeyboard
from PIL import Image, ImageTk
import io
import threading

class RecipeFrame(tk.Frame):
    def __init__(self, parent, config_manager):
        super().__init__(parent, bg=Styles.BG_DARK)
        self.config = config_manager

        # --- Top Bar: URL Input ---
        top_bar = tk.Frame(self, bg=Styles.BG_PANEL)
        top_bar.pack(side="top", fill="x", pady=0)

        tk.Label(top_bar, text="URL:", font=Styles.FONT_MEDIUM, bg=Styles.BG_PANEL, fg=Styles.FG_LIGHT).pack(side="left", padx=10)

        self.url_entry = tk.Entry(top_bar, font=Styles.FONT_MEDIUM, bg="#333", fg="white", insertbackground="white")
        self.url_entry.pack(side="left", fill="x", expand=True, padx=10, pady=10)

        # Bind click to show keyboard
        self.url_entry.bind("<Button-1>", self.show_keyboard)

        # Pre-fill default
        default_url = self.config.get("recipes", "default_url") or ""
        self.url_entry.insert(0, default_url)

        btn_go = tk.Button(top_bar, text="GO", command=self.load_recipe, bg=Styles.ACCENT_1, fg=Styles.BG_DARK, font=("Helvetica", 14, "bold"))
        btn_go.pack(side="right", padx=10)

        # --- Keyboard Container (Initially Hidden) ---
        self.keyboard_container = tk.Frame(self, bg=Styles.BG_PANEL, height=0)
        self.keyboard_container.pack(side="bottom", fill="x")
        self.keyboard = OnScreenKeyboard(self.keyboard_container, target_entry=self.url_entry, on_close=self.hide_keyboard)
        self.keyboard.pack(fill="both", expand=True)
        self.keyboard_visible = False
        self.keyboard_container.pack_forget() # Hide it

        # --- Content Area (Scrollable) ---
        # Using Canvas + Scrollbar for full control
        self.canvas = tk.Canvas(self, bg=Styles.BG_DARK, highlightthickness=0)
        self.scrollbar = tk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg=Styles.BG_DARK)

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        # Touch scrolling binding
        self.canvas.bind_all("<Button-4>", lambda e: self.canvas.yview_scroll(-1, "units"))
        self.canvas.bind_all("<Button-5>", lambda e: self.canvas.yview_scroll(1, "units"))

        # --- Content Placeholders ---
        self.title_label = tk.Label(self.scrollable_frame, text="Enter a URL to load recipe", font=("Helvetica", 32, "bold"), bg=Styles.BG_DARK, fg=Styles.FG_LIGHT, wraplength=1000)
        self.title_label.pack(pady=20, padx=20)

        self.image_label = tk.Label(self.scrollable_frame, bg=Styles.BG_DARK)
        self.image_label.pack(pady=10)

        self.ingredients_frame = tk.Frame(self.scrollable_frame, bg=Styles.BG_DARK)
        self.ingredients_frame.pack(fill="x", padx=40, pady=20)

        self.steps_frame = tk.Frame(self.scrollable_frame, bg=Styles.BG_DARK)
        self.steps_frame.pack(fill="x", padx=40, pady=20)

    def show_keyboard(self, event=None):
        if not self.keyboard_visible:
            self.keyboard_container.pack(side="bottom", fill="x")
            self.keyboard_visible = True

    def hide_keyboard(self):
        if self.keyboard_visible:
            self.keyboard_container.pack_forget()
            self.keyboard_visible = False

    def load_recipe(self):
        self.hide_keyboard()
        url = self.url_entry.get()
        if not url: return

        self.title_label.config(text="Loading...")

        # Run in thread
        threading.Thread(target=self._fetch, args=(url,), daemon=True).start()

    def _fetch(self, url):
        data = RecipeParser.parse_url(url)
        self.after(0, lambda: self.render_recipe(data))

    def render_recipe(self, data):
        self.title_label.config(text=data.title)

        # Image
        if data.image_data:
            try:
                pil_image = Image.open(io.BytesIO(data.image_data))
                # Resize to fit width nicely (e.g., 600px wide max)
                base_width = 600
                w_percent = (base_width / float(pil_image.size[0]))
                h_size = int((float(pil_image.size[1]) * float(w_percent)))
                pil_image = pil_image.resize((base_width, h_size), Image.Resampling.LANCZOS)

                photo = ImageTk.PhotoImage(pil_image)
                self.image_label.config(image=photo)
                self.image_label.image = photo # Keep reference
            except Exception as e:
                print(f"Image error: {e}")
                self.image_label.config(image="", text="(Image failed)")
        else:
             self.image_label.config(image="", text="")

        # Ingredients
        for widget in self.ingredients_frame.winfo_children(): widget.destroy()

        if data.ingredients:
            tk.Label(self.ingredients_frame, text="Ingredients", font=("Helvetica", 24, "bold", "underline"), bg=Styles.BG_DARK, fg=Styles.ACCENT_2).pack(anchor="w", pady=10)
            for ing in data.ingredients:
                tk.Label(self.ingredients_frame, text=f"• {ing}", font=("Helvetica", 18), bg=Styles.BG_DARK, fg=Styles.FG_LIGHT, wraplength=900, justify="left").pack(anchor="w", pady=2)

        # Steps
        for widget in self.steps_frame.winfo_children(): widget.destroy()

        if data.steps:
            tk.Label(self.steps_frame, text="Instructions", font=("Helvetica", 24, "bold", "underline"), bg=Styles.BG_DARK, fg=Styles.ACCENT_2).pack(anchor="w", pady=10)
            for i, step in enumerate(data.steps):
                step_container = tk.Frame(self.steps_frame, bg=Styles.BG_DARK)
                step_container.pack(fill="x", pady=10)

                tk.Label(step_container, text=str(i+1), font=("Helvetica", 24, "bold"), bg=Styles.ACCENT_1, fg=Styles.BG_DARK, width=2).pack(side="left", anchor="n")
                tk.Label(step_container, text=step, font=("Helvetica", 18), bg=Styles.BG_DARK, fg=Styles.FG_LIGHT, wraplength=850, justify="left").pack(side="left", padx=15)
