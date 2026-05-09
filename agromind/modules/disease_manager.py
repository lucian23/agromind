"""Disease detection module (rule-based, not ML)."""
from agromind.core.database import DatabaseManager

class DiseaseManager:
    def __init__(self):
        self.db = DatabaseManager()

    def search_by_symptoms(self, keywords):
        """Search diseases by symptom keywords."""
        sql = "SELECT * FROM diseases WHERE symptoms LIKE ?"
        rows = self.db.execute(sql, (f"%{keywords}%",)).fetchall()
        return [dict(r) for r in rows]

    def list_diseases(self):
        rows = self.db.execute("SELECT * FROM diseases ORDER BY name").fetchall()
        return [dict(r) for r in rows]

    def get_treatment(self, disease_name):
        row = self.db.execute(
            "SELECT treatment, affected_crops FROM diseases WHERE name=?",
            (disease_name,)
        ).fetchone()
        return dict(row) if row else None

    def match_crop_disease(self, crop_name):
        """Return diseases that affect this crop."""
        sql = "SELECT * FROM diseases WHERE affected_crops LIKE ?"
        rows = self.db.execute(sql, (f"%{crop_name}%",)).fetchall()
        return [dict(r) for r in rows]
