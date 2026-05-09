
import tkinter as tk
from tkinter import ttk, messagebox
from agromind.modules.journal_manager import JournalManager
from agromind.modules.crop_manager import CropManager

class JournalView(tk.Frame):
    def __init__(self, master, **kw):
        super().__init__(master, bg='#f1f5f9', **kw)
        tk.Label(self, text='Jurnal Recolte', font=('Segoe UI', 22, 'bold'), bg='#f1f5f9', fg='#0f172a').pack(anchor='w', padx=32, pady=(24,16))
        self.jm = JournalManager()
        self.cm = CropManager()
        self._build_form()
        self._build_table()
        self._load()

    def _build_form(self):
        f = tk.Frame(self, bg='#f1f5f9')
        f.pack(fill='x', padx=32, pady=8)
        self.crop_combo = ttk.Combobox(f, values=[c['name'] for c in self.cm.list_crops()], width=20, state='readonly')
        self.crop_combo.set('Alege cultura')
        self.crop_combo.pack(side='left', padx=(0,8))
        self.action_var = tk.StringVar()
        tk.Entry(f, textvariable=self.action_var, width=20).pack(side='left', padx=(0,8))
        self.qty_var = tk.StringVar()
        tk.Entry(f, textvariable=self.qty_var, width=10).pack(side='left', padx=(0,8))
        tk.Button(f, text='Adauga', command=self._add, bg='#3b82f6', fg='white').pack(side='left')

    def _build_table(self):
        cols = ('date','crop','action','quantity','notes')
        self.tree = ttk.Treeview(self, columns=cols, show='headings', height=14)
        for c in cols:
            self.tree.heading(c, text=c.capitalize())
            self.tree.column(c, width=140)
        self.tree.pack(fill='both', expand=True, padx=32, pady=8)

    def _load(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for row in self.jm.list_entries():
            self.tree.insert('', 'end', values=(row['date'], row['crop_name'], row['action'], row['quantity'] or '-', row['notes'] or '-'))

    def _add(self):
        crop_name = self.crop_combo.get()
        action = self.action_var.get()
        qty = self.qty_var.get()
        if crop_name == 'Alege cultura' or not action:
            messagebox.showwarning('Validare', 'Completeaza cultura si actiunea')
            return
        # Find crop ID
        crop_id = None
        for c in self.cm.list_crops():
            if c['name'] == crop_name:
                crop_id = c['id']
                break
        if crop_id is None:
            messagebox.showerror('Eroare', 'Cultura nu a fost gasita')
            return
        try:
            qty_f = float(qty) if qty else None
        except ValueError:
            qty_f = None
        self.jm.add_entry(crop_id, action, qty_f)
        self._load()
        self.action_var.set('')
        self.qty_var.set('')
