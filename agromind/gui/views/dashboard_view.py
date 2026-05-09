
import tkinter as tk
from agromind.gui.widgets.custom_ui import GlassCard
from agromind.modules.crop_manager import CropManager
from agromind.modules.journal_manager import JournalManager

class DashboardView(tk.Frame):
    def __init__(self, master, **kw):
        super().__init__(master, bg='#f1f5f9', **kw)
        tk.Label(self, text='Panou Principal', font=('Segoe UI', 22, 'bold'), bg='#f1f5f9', fg='#0f172a').pack(anchor='w', padx=32, pady=(24,16))
        cards_frame = tk.Frame(self, bg='#f1f5f9')
        cards_frame.pack(fill='x', padx=32, pady=8)
        cm = CropManager()
        jm = JournalManager()
        total_crops = len(cm.list_crops())
        total_entries = len(jm.list_entries())
        summary = jm.summary_by_crop()
        active_crop = summary[0]['name'] if summary else '-'
        cards = [
            (f'{total_crops}', 'Culturi inregistrate', '#10b981'),
            (f'{total_entries}', 'Intrari jurnal', '#3b82f6'),
            (active_crop, 'Cea mai activa cultura', '#f59e0b'),
        ]
        for val, lbl, color in cards:
            c = GlassCard(cards_frame, width=260, height=120, bgcol='#ffffff')
            c.create_text(130, 40, text=val, font=('Segoe UI', 28, 'bold'), fill=color, anchor='center')
            c.create_text(130, 85, text=lbl, font=('Segoe UI', 11), fill='#64748b', anchor='center')
            c.pack(side='left', padx=(0,16))
