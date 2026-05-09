import tkinter as tk
from agromind.modules.disease_manager import DiseaseManager

class DiseasesView(tk.Frame):
    def __init__(self, master, **kw):
        super().__init__(master, bg='#f1f5f9', **kw)
        tk.Label(self, text='Boli si Tratamente', font=('Segoe UI', 22, 'bold'), bg='#f1f5f9', fg='#0f172a').pack(anchor='w', padx=32, pady=(24,16))
        self.dm = DiseaseManager()
        search_frame = tk.Frame(self, bg='#f1f5f9')
        search_frame.pack(fill='x', padx=32, pady=8)
        tk.Label(search_frame, text='Cauta simptome:', bg='#f1f5f9').pack(side='left')
        self.search_var = tk.StringVar()
        tk.Entry(search_frame, textvariable=self.search_var, width=40).pack(side='left', padx=8)
        tk.Button(search_frame, text='Cauta', command=self._search, bg='#3b82f6', fg='white').pack(side='left')
        self.results = tk.Text(self, wrap='word', height=20, font=('Segoe UI', 11))
        self.results.pack(fill='both', expand=True, padx=32, pady=8)
        self._load_all()

    def _load_all(self):
        self.results.delete('1.0', 'end')
        for d in self.dm.list_diseases():
            self.results.insert('end', 'Nume: ' + str(d['name']) + '\n')
            self.results.insert('end', 'Simptome: ' + str(d['symptoms']) + '\n')
            self.results.insert('end', 'Tratament: ' + str(d['treatment']) + '\n')
            self.results.insert('end', 'Afecteaza: ' + str(d['affected_crops']) + '\n')
            self.results.insert('end', '-'*40 + '\n')

    def _search(self):
        kw = self.search_var.get()
        self.results.delete('1.0', 'end')
        for d in self.dm.search_by_symptoms(kw):
            self.results.insert('end', 'Nume: ' + str(d['name']) + '\n')
            self.results.insert('end', 'Simptome: ' + str(d['symptoms']) + '\n')
            self.results.insert('end', 'Tratament: ' + str(d['treatment']) + '\n')
            self.results.insert('end', 'Afecteaza: ' + str(d['affected_crops']) + '\n')
            self.results.insert('end', '-'*40 + '\n')
