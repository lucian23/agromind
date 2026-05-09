"""Fertilizer calculator."""
from agromind.core.database import DatabaseManager

class FertilizerCalculator:
    def __init__(self):
        self.db = DatabaseManager()

    def list_fertilizers(self):
        rows = self.db.execute("SELECT * FROM fertilizers ORDER BY name").fetchall()
        return [dict(r) for r in rows]

    def calculate_dose(self, fertilizer_id, area_sqm):
        """Calculate total fertilizer needed for an area."""
        row = self.db.execute(
            "SELECT name, dose_per_sqm, organic FROM fertilizers WHERE id=?",
            (fertilizer_id,)
        ).fetchone()
        if not row:
            return None
        return {
            "name": row["name"],
            "total_dose_kg": round(row["dose_per_sqm"] * area_sqm / 1000, 2),
            "organic": bool(row["organic"]),
            "per_sqm_g": row["dose_per_sqm"]
        }

    def npk_balance(self, fertilizer_ids):
        """Calculate combined NPK from multiple fertilizers."""
        total_n, total_p, total_k = 0.0, 0.0, 0.0
        for fid in fertilizer_ids:
            row = self.db.execute(
                "SELECT n, p, k FROM fertilizers WHERE id=?", (fid,)
            ).fetchone()
            if row:
                total_n += row["n"]
                total_p += row["p"]
                total_k += row["k"]
        return {"N": total_n, "P": total_p, "K": total_k}
