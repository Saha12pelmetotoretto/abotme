import tkinter as tk
from tkinter import ttk
from .styles import setup_styles
from .tabs.about_tab import AboutTab
from .tabs.projects_tab import ProjectsTab
from .tabs.contacts_tab import ContactsTab


class PortfolioApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Личное портфолио")
        self.root.minsize(750, 550)

        setup_styles(root)

        # Контейнер для вкладок
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True, padx=15, pady=15)

        self.create_tabs()

        # Адаптивность: перерисовка при изменении размера окна
        self.root.bind('<Configure>', self._on_resize, add='+')

    def create_tabs(self):
        about_tab = AboutTab(self.notebook)
        self.notebook.add(about_tab.frame, text="  О себе  ")

        projects_tab = ProjectsTab(self.notebook)
        self.notebook.add(projects_tab.frame, text="  Проекты  ")

        contacts_tab = ContactsTab(self.notebook)
        self.notebook.add(contacts_tab.frame, text="  Ваши данные  ")

    def _on_resize(self, event):
        """Перестраивает интерфейс при изменении размера окна."""
        if event.widget is self.root:
            self.root.update_idletasks()