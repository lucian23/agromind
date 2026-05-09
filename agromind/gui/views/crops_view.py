
import tkinter as tk
from tkinter import ttk, messagebox
from agromind.modules.crop_manager import CropManager

class CropsView(tk.Frame):
    def __init__(self, master, **kw):
        super().__init__(master, bg='#f1f5f9', **kw)
        tk.Label(self, text='Gestionare Culturi', font=('Segoe UI', 22, 'bold'), bg='#f1f5f9', fg='#0f172a').pack(anchor='w', padx=32, pady=(24,16))
        self.cm = CropManager()
        self._build_toolbar()
        self._build_table()
        self._load()

    def _build_toolbar(self):
        tb = tk.Frame(self, bg='#f1f5f9')
        tb.pack(fill='x', padx=32, pady=8)
        tk.Button(tb, text='Adauga', command=self._add, bg='#3b82f6', fg='white', font=('Segoe UI',10,'bold'), relief='flat').pack(side='left', padx=(0,8))
        tk.Button(tb, text='Sterge', command=self._delete, bg='#ef4444', fg='white', font=('Segoe UI',10,'bold'), relief='flat').pack(side='left', padx=(0,8))
        tk.Button(tb, text='Refresh', command=self._load, bg='#64748b', fg='white', font=('Segoe UI',10,'bold'), relief='flat').pack(side='left')

    def _build_table(self):
        cols = ('name','category','sowing','harvest','county','notes')
        self.tree = ttk.Treeview(self, columns=cols, show='headings', height=14)
        for c in cols:
            self.tree.heading(c, text=c.capitalize())
            self.tree.column(c, width=140)
        self.tree.pack(fill='both', expand=True, padx=32, pady=8)

    def _load(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for row in self.cm.list_crops():
            self.tree.insert('', 'end', values=(row['name'], row['category'], row['sowing'], row['harvest'], row['county'], row['notes']))

    def _add(self):
        # Simple dialog
        dlg = tk.Toplevel(self)
        dlg.title('Adauga cultura')
        dlg.geometry('400x350')
        fields = {}
        for i, (label, key) in enumerate([('Nume','name'),('Categorie','category'),('Semanat','sowing'),('Recoltat','harvest'),('Judet','county'),('Note','notes')]):
            tk.Label(dlg, text=label).pack(pady=(8,0))
            e = tk.Entry(dlg, width=40)
            e.pack()
            fields[key] = e
        def save():
            try:
                self.cm.add_crop(fields['name'].get(), fields['category'].get(), fields['sowing'].get(), fields['harvest'].get(), fields['county'].get(), fields['notes'].get())
                self._load()
                dlg.destroy()
            except Exception as e:
                messagebox.showerror('Eroare', str(e))
        tk.Button(dlg, text='Salveaza', command=save, bg='#3b82f6', fg='white').pack(pady=16)

    def _delete(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning('Selectie', 'Selecteaza o cultura')
            return
        item = self.tree.item(sel[0])['values']
        if messagebox.askyesno('Confirmare', f'Stergi {item[0]}?'):
            # Find ID and delete (simplified: get all and match name)
            for row in self.cm.list_crops():
                if row['name'] == item[0]:
                    self.cm.delete_crop(row['id'])
                    break
            self._load()
