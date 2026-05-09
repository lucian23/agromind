
import tkinter as tk
from tkinter import ttk, messagebox
from agromind.modules.fertilizer_calculator import FertilizerCalculator

class FertilizerView(tk.Frame):
    def __init__(self, master, **kw):
        super().__init__(master, bg='#f1f5f9', **kw)
        tk.Label(self, text='Calculator Ingrasaminte', font=('Segoe UI', 22, 'bold'), bg='#f1f5f9', fg='#0f172a').pack(anchor='w', padx=32, pady=(24,16))
        self.fc = FertilizerCalculator()
        self._build_list()
        self._build_calc()

    def _build_list(self):
        cols = ('name','n','p','k','organic','dose')
        self.tree = ttk.Treeview(self, columns=cols, show='headings', height=8)
        for c in cols:
            self.tree.heading(c, text=c.capitalize())
            self.tree.column(c, width=100)
        self.tree.pack(fill='x', padx=32, pady=8)
        for row in self.fc.list_fertilizers():
            self.tree.insert('', 'end', values=(row['name'], row['n'], row['p'], row['k'], 'Da' if row['organic'] else 'Nu', row['dose_per_sqm']))

    def _build_calc(self):
        f = tk.Frame(self, bg='#f1f5f9')
        f.pack(fill='x', padx=32, pady=8)
        tk.Label(f, text='Suprafata (mp):', bg='#f1f5f9').pack(side='left')
        self.area_var = tk.StringVar(value='100')
        tk.Entry(f, textvariable=self.area_var, width=10).pack(side='left', padx=(0,16))
        tk.Label(f, text='ID ingrasamant:', bg='#f1f5f9').pack(side='left')
        self.fert_var = tk.StringVar(value='1')
        tk.Entry(f, textvariable=self.fert_var, width=5).pack(side='left', padx=(0,8))
        tk.Button(f, text='Calculeaza', command=self._calc, bg='#3b82f6', fg='white').pack(side='left')
        self.result_lbl = tk.Label(self, text='', font=('Segoe UI', 12), bg='#f1f5f9', fg='#0f172a')
        self.result_lbl.pack(anchor='w', padx=32, pady=8)

    def _calc(self):
        try:
            area = float(self.area_var.get())
            fid = int(self.fert_var.get())
            result = self.fc.calculate_dose(fid, area)
            if result:
                self.result_lbl.config(text=f"{result['name']}: {result['total_dose_kg']} kg total ({result['per_sqm_g']} g/mp)")
            else:
                messagebox.showerror('Eroare', 'Ingrasamant invalid')
        except ValueError:
            messagebox.showerror('Eroare', 'Valori numerice invalide')
