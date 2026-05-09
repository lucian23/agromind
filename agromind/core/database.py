"""SQLite DAO for crops, diseases, journal."""
import sqlite3, os

class DatabaseManager:
    _instance = None
    DB_PATH = os.path.expanduser('~/.agromind/agromind.db')

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._init_db()
        return cls._instance

    def _init_db(self):
        os.makedirs(os.path.dirname(self.DB_PATH), exist_ok=True)
        self.conn = sqlite3.connect(self.DB_PATH, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self._create_tables()

    def _create_tables(self):
        schema = """
            CREATE TABLE IF NOT EXISTS crops (
                id INTEGER PRIMARY KEY, name TEXT, category TEXT,
                sowing TEXT, harvest TEXT, county TEXT, notes TEXT
            );
            CREATE TABLE IF NOT EXISTS journal (
                id INTEGER PRIMARY KEY, crop_id INTEGER, date TEXT,
                action TEXT, quantity REAL, notes TEXT
            );
            CREATE TABLE IF NOT EXISTS diseases (
                id INTEGER PRIMARY KEY, name TEXT, symptoms TEXT,
                treatment TEXT, affected_crops TEXT
            );
            CREATE TABLE IF NOT EXISTS fertilizers (
                id INTEGER PRIMARY KEY, name TEXT, n REAL, p REAL, k REAL,
                organic INTEGER, dose_per_sqm REAL
            );
        """
        self.conn.executescript(schema)
        self.conn.commit()
        self._seed()

    def _seed(self):
        c = self.conn.execute("SELECT COUNT(*) FROM crops").fetchone()[0]
        if c == 0:
            crops = [
                ("Rosii", "Legume", "Martie-Aprilie", "Iulie-Septembrie", "Bucuresti", "Sol bine drenat"),
                ("Cartofi", "Legume", "Martie", "Iunie-August", "Bucuresti", "Adancime 15cm"),
                ("Porumb", "Cereale", "Aprilie", "Septembrie", "Bucuresti", "Distanta 25cm"),
                ("Graul", "Cereale", "Octombrie", "Iulie", "Bucuresti", "Iarna rezistent"),
                ("Mere", "Pomi", "Martie", "Septembrie-Octombrie", "Bucuresti", "Taiere anuala"),
                ("Struguri", "Vita", "Aprilie", "Septembrie", "Bucuresti", "Conducere pe spalier"),
            ]
            self.conn.executemany(
                "INSERT INTO crops (name,category,sowing,harvest,county,notes) VALUES (?,?,?,?,?,?)",
                crops
            )
            diseases = [
                ("Mana", "Petei brune pe frunze, mucegai", "Fungicid cupru, aerisire", "Rosii, Cartofi"),
                ("Rugina", "Pustule portocalii", "Fungicid, eliminare frunze bolnave", "Graul, Mere"),
                ("Putregai cenusiu", "Mucegai cenusiu pe fructe", "Ventilare, evitare umezeala", "Struguri, Mere"),
            ]
            self.conn.executemany(
                "INSERT INTO diseases (name,symptoms,treatment,affected_crops) VALUES (?,?,?,?)",
                diseases
            )
            fertilizers = [
                ("Gunoi de grajd", 0.5, 0.3, 0.4, 1, 3.0),
                ("NPK 20-20-20", 20.0, 20.0, 20.0, 0, 0.05),
                ("Superfosfat", 0.0, 20.0, 0.0, 0, 0.03),
            ]
            self.conn.executemany(
                "INSERT INTO fertilizers (name,n,p,k,organic,dose_per_sqm) VALUES (?,?,?,?,?,?)",
                fertilizers
            )
            self.conn.commit()

    def execute(self, sql, params=()):
        return self.conn.execute(sql, params)

    def commit(self):
        self.conn.commit()

DatabaseManager._instance = None
