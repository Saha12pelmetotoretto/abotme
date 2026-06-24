import tkinter as tk
from tkinter import ttk
from ..styles import COLORS
from ..utils.helpers import open_url


class ContactsTab:
    def __init__(self, parent):
        self.frame = ttk.Frame(parent)
        self._setup_ui()

    def _setup_ui(self):
        self.frame.columnconfigure(0, weight=1)
        self.frame.rowconfigure(1, weight=1)

        ttk.Label(self.frame,
                  text="Контактная информация",
                  style="Header.TLabel").grid(
            row=0, column=0, pady=(20, 20), sticky='w', padx=30)

        # Карточка с данными
        data_frame = tk.Frame(self.frame,
                              bg=COLORS['bg_card'],
                              highlightbackground=COLORS['border'],
                              highlightthickness=1)
        data_frame.grid(row=1, column=0, sticky='new',
                        padx=30, pady=(0, 30), ipady=20)
        data_frame.columnconfigure(1, weight=1)

        # Заполни своими данными
        fields = [
            ("ФИО:", "Косицын Александр Сергеевич"),
            ("Возраст:", "17 лет"),
            ("Город:", "Новокуйбышевск"),
            ("Образование:", "СГК"),
            ("Статус:", "Открыт к предложениям и новым проектам"),
            ("Email:", "kositsyn0808@mail.ru"),
            ("Telegram:", "@Saha12pelmen"),
            ("GitHub:", "https://github.com/Saha12pelmetotoretto"),
        ]

        for i, (label, value) in enumerate(fields):
            tk.Label(data_frame,
                     text=label,
                     bg=COLORS['bg_card'],
                     fg=COLORS['fg_muted'],
                     font=('Segoe UI', 12, 'bold'),
                     anchor='e').grid(row=i, column=0, sticky='e',
                                      padx=(20, 15), pady=12)

            val_lbl = tk.Label(data_frame,
                               text=value,
                               bg=COLORS['bg_card'],
                               fg=COLORS['fg_main'],
                               font=('Segoe UI', 12),
                               anchor='w')
            val_lbl.grid(row=i, column=1, sticky='w',
                         padx=(0, 20), pady=12)

            # Кликабельные ссылки
            if "github.com" in value:
                val_lbl.configure(fg=COLORS['accent'], cursor="hand2")
                val_lbl.bind("<Button-1>",
                             lambda e: open_url(f"https://{value}"))
            elif value.startswith("@"):
                val_lbl.configure(fg=COLORS['accent'], cursor="hand2")
                val_lbl.bind("<Button-1>",
                             lambda e: open_url(
                                 f"https://t.me/{value[1:]}"))
            elif "@" in value and "." in value:
                val_lbl.configure(fg=COLORS['accent'], cursor="hand2")
                val_lbl.bind("<Button-1>",
                             lambda e: open_url(f"mailto:{value}"))