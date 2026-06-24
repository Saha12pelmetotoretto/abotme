from tkinter import ttk

COLORS = {
    'bg_main': "#1E1E1E",
    'bg_secondary': "#252526",
    'bg_card': "#2D2D30",
    'fg_main': "#D4D4D4",
    'fg_header': "#FFFFFF",
    'fg_muted': "#858585",
    'accent': "#007ACC",
    'accent_hover': "#1E90FF",
    'border': "#3E3E42",
    'success': "#4EC9B0",
}


def setup_styles(root):
    style = ttk.Style()
    style.theme_use('clam')

    root.configure(bg=COLORS['bg_main'])

    # Notebook (вкладки)
    style.configure("TNotebook",
                    background=COLORS['bg_main'],
                    borderwidth=0)
    style.configure("TNotebook.Tab",
                    background=COLORS['bg_secondary'],
                    foreground=COLORS['fg_main'],
                    padding=[22, 10],
                    font=('Segoe UI', 11, 'bold'))
    style.map("TNotebook.Tab",
              background=[("selected", COLORS['bg_card'])],
              foreground=[("selected", COLORS['accent'])])

    # Frames
    style.configure("TFrame", background=COLORS['bg_main'])

    # Labels
    style.configure("TLabel",
                    background=COLORS['bg_main'],
                    foreground=COLORS['fg_main'],
                    font=('Segoe UI', 11))
    style.configure("Header.TLabel",
                    font=('Segoe UI', 22, 'bold'),
                    foreground=COLORS['fg_header'],
                    background=COLORS['bg_main'])
    style.configure("SubHeader.TLabel",
                    font=('Segoe UI', 12),
                    foreground=COLORS['fg_muted'],
                    background=COLORS['bg_main'])
    style.configure("Card.TLabel",
                    background=COLORS['bg_card'],
                    foreground=COLORS['fg_main'],
                    font=('Segoe UI', 11))
    style.configure("CardTitle.TLabel",
                    background=COLORS['bg_card'],
                    foreground=COLORS['accent'],
                    font=('Segoe UI', 13, 'bold'))

    # Scrollbar
    style.configure("Vertical.TScrollbar",
                    background=COLORS['bg_secondary'],
                    bordercolor=COLORS['bg_main'],
                    arrowcolor=COLORS['fg_main'])