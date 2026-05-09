"""Crop management module."""
from agromind.core.database import DatabaseManager

class CropManager:
    def __init__(self):
        self.db = DatabaseManager()

    def list_crops(self, category=None, county=None):
        sql = "SELECT * FROM crops WHERE 1=1"
        params = []
        if category:
            sql += " AND category=?"
            params.append(category)
        if county:
            sql += " AND county=?"
            params.append(county)
        sql += " ORDER BY name"
        rows = self.db.execute(sql, params).fetchall()
        return [dict(r) for r in rows]

    def get_crop(self, crop_id):
        row = self.db.execute("SELECT * FROM crops WHERE id=?", (crop_id,)).fetchone()
        return dict(row) if row else None

    def add_crop(self, name, category, sowing, harvest, county, notes=""):
        self.db.execute(
            "INSERT INTO crops (name,category,sowing,harvest,county,notes) VALUES (?,?,?,?,?,?)",
            (name, category, sowing, harvest, county, notes)
        )
        self.db.commit()

    def delete_crop(self, crop_id):
        self.db.execute("DELETE FROM crops WHERE id=?", (crop_id,))
        self.db.commit()
