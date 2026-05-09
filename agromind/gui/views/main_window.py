
import tkinter as tk
from tkinter import ttk
import ttkbootstrap as ttkb
from ttkbootstrap.constants import *
from agromind.gui.widgets.custom_ui import NavButton
from agromind.gui.views.dashboard_view import DashboardView
from agromind.gui.views.crops_view import CropsView
from agromind.gui.views.diseases_view import DiseasesView
from agromind.gui.views.journal_view import JournalView
from agromind.gui.views.fertilizer_view import FertilizerView

class MainApp:
    def __init__(self, root):
        self.root = root
        self.root.title('AgroMind — Asistent digital pentru agricultura mica')
        self.root.geometry('1300x800')
        self.root.minsize(1100, 700)
        self.style = ttkb.Style('flatly')
        self._build_ui()

    def _build_ui(self):
        # Sidebar
        self.sidebar = tk.Frame(self.root, width=220, bg='#0f172a')
        self.sidebar.pack(side='left', fill='y')
        self.sidebar.pack_propagate(False)
        tk.Label(self.sidebar, text='AgroMind', font=('Segoe UI', 18, 'bold'), bg='#0f172a', fg='#f8fafc').pack(pady=(24,8), padx=20, anchor='w')
        tk.Label(self.sidebar, text='v1.0.0', font=('Segoe UI', 9), bg='#0f172a', fg='#64748b').pack(padx=20, anchor='w')
        tk.Frame(self.sidebar, height=2, bg='#1e293b').pack(fill='x', padx=16, pady=12)

        self.nav_buttons = []
        pages = [
            ('Panou Principal', '◈', self._show_dashboard),
            ('Culturi', '☘', self._show_crops),
            ('Boli', '⚕', self._show_diseases),
            ('Jurnal', '✎', self._show_journal),
            ('Ingrasaminte', '⚗', self._show_fertilizer),
        ]
        for text, icon, cmd in pages:
            btn = NavButton(self.sidebar, text=text, icon=icon, command=cmd)
            btn.pack(fill='x', pady=2, padx=8)
            self.nav_buttons.append(btn)

        # Content
        self.content = tk.Frame(self.root, bg='#f1f5f9')
        self.content.pack(side='right', fill='both', expand=True)
        self.views = {}
        self._show_dashboard()

    def _show_dashboard(self):
        self._activate_nav(0)
        self._clear_content()
        self.views['dashboard'] = DashboardView(self.content)
        self.views['dashboard'].pack(fill='both', expand=True)

    def _show_crops(self):
        self._activate_nav(1)
        self._clear_content()
        self.views['crops'] = CropsView(self.content)
        self.views['crops'].pack(fill='both', expand=True)

    def _show_diseases(self):
        self._activate_nav(2)
        self._clear_content()
        self.views['diseases'] = DiseasesView(self.content)
        self.views['diseases'].pack(fill='both', expand=True)

    def _show_journal(self):
        self._activate_nav(3)
        self._clear_content()
        self.views['journal'] = JournalView(self.content)
        self.views['journal'].pack(fill='both', expand=True)

    def _show_fertilizer(self):
        self._activate_nav(4)
        self._clear_content()
        self.views['fertilizer'] = FertilizerView(self.content)
        self.views['fertilizer'].pack(fill='both', expand=True)

    def _activate_nav(self, idx):
        for i, btn in enumerate(self.nav_buttons):
            btn.set_active(i == idx)

    def _clear_content(self):
        for w in list(self.content.winfo_children()):
            w.destroy()
