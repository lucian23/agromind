"""Harvest journal manager."""
from agromind.core.database import DatabaseManager
import datetime

class JournalManager:
    def __init__(self):
        self.db = DatabaseManager()

    def add_entry(self, crop_id, action, quantity=None, notes=""):
        date = datetime.datetime.now().strftime("%Y-%m-%d")
        self.db.execute(
            "INSERT INTO journal (crop_id, date, action, quantity, notes) VALUES (?,?,?,?,?)",
            (crop_id, date, action, quantity, notes)
        )
        self.db.commit()

    def list_entries(self, crop_id=None):
        sql = "SELECT j.*, c.name as crop_name FROM journal j JOIN crops c ON j.crop_id=c.id"
        params = []
        if crop_id:
            sql += " WHERE j.crop_id=?"
            params.append(crop_id)
        sql += " ORDER BY j.date DESC"
        rows = self.db.execute(sql, params).fetchall()
        return [dict(r) for r in rows]

    def summary_by_crop(self):
        rows = self.db.execute("""
            SELECT c.name, COUNT(j.id) as entries, SUM(j.quantity) as total_qty
            FROM crops c LEFT JOIN journal j ON c.id=j.crop_id
            GROUP BY c.id ORDER BY entries DESC
        """).fetchall()
        return [dict(r) for r in rows]
