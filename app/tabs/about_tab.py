import tkinter as tk
from tkinter import ttk
from ..styles import COLORS
from ..utils.helpers import load_image


class AboutTab:
    def __init__(self, parent):
        self.frame = ttk.Frame(parent)
        self.profile_image = None
        self._setup_ui()

    def _setup_ui(self):
        # Адаптивные колонки: обе растягиваются
        self.frame.columnconfigure(0, weight=1)
        self.frame.columnconfigure(1, weight=1)
        self.frame.rowconfigure(2, weight=1)

        # Заголовок
        ttk.Label(self.frame,
                  text="Александр",
                  style="Header.TLabel").grid(
            row=0, column=0, columnspan=2,
            pady=(20, 5), sticky='w', padx=30)

        ttk.Label(self.frame,
                  text="17 • Новокуйбышевск • Гражданский",
                  style="SubHeader.TLabel").grid(
            row=1, column=0, columnspan=2,
            pady=(0, 20), sticky='w', padx=30)

        # Левая часть — фото
        image_frame = tk.Frame(self.frame, bg=COLORS['bg_main'])
        image_frame.grid(row=2, column=0, sticky='nsew',
                         padx=(30, 15), pady=(0, 30))
        image_frame.columnconfigure(0, weight=1)
        image_frame.rowconfigure(0, weight=1)

        self.profile_image = load_image("profile.png", size=(300, 400))
        if self.profile_image:
            profile_label = tk.Label(image_frame,
                                     image=self.profile_image,
                                     bg=COLORS['bg_main'])
            profile_label.grid(row=0, column=0, sticky='n')
            profile_label.image = self.profile_image
        else:
            placeholder = tk.Label(image_frame,
                                   text="[ Твоё фото ]",
                                   bg=COLORS['bg_card'],
                                   fg=COLORS['fg_muted'],
                                   font=('Segoe UI', 14),
                                   width=22, height=15)
            placeholder.grid(row=0, column=0, sticky='n')

        # Правая часть — биография
        text_frame = tk.Frame(self.frame,
                              bg=COLORS['bg_card'],
                              highlightbackground=COLORS['border'],
                              highlightthickness=1)
        text_frame.grid(row=2, column=1, sticky='nsew',
                        padx=(15, 30), pady=(0, 30))
        text_frame.columnconfigure(0, weight=1)
        text_frame.rowconfigure(0, weight=1)

        bio_text = tk.Text(text_frame,
                           wrap='word',
                           bg=COLORS['bg_card'],
                           fg=COLORS['fg_main'],
                           font=('Segoe UI', 12),
                           bd=0,
                           highlightthickness=0,
                           padx=20, pady=20,
                           spacing2=4)
        bio_text.grid(row=0, column=0, sticky='nsew')

        content = """Привет! Меня зовут и не зовут! Я стремлюсь к полному ничего не деланию и быт миллионером в 21 год! Увлекаюсь играми, сидением на одном месте часов 8 и сном часов 12. Изучаю как эффективнее сливать свое время в помойку, а не на нужное дело."""

        bio_text.insert('1.0', content)
        bio_text.configure(state='disabled')