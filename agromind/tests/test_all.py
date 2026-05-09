
import pytest, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agromind.core.config import ConfigManager
from agromind.core.database import DatabaseManager
from agromind.modules.crop_manager import CropManager
from agromind.modules.disease_manager import DiseaseManager
from agromind.modules.fertilizer_calculator import FertilizerCalculator
from agromind.modules.journal_manager import JournalManager

@pytest.fixture(autouse=True)
def reset_singletons():
    ConfigManager._instance = None
    DatabaseManager._instance = None
    yield
    ConfigManager._instance = None
    DatabaseManager._instance = None

class TestConfig:
    def test_singleton(self):
        c1 = ConfigManager()
        c2 = ConfigManager()
        assert c1 is c2

    def test_defaults(self):
        c = ConfigManager()
        assert c.get('county') == 'Bucuresti'
        assert c.get('theme') == 'flatly'

    def test_set_get(self):
        c = ConfigManager()
        c.set('county', 'Cluj')
        assert c.get('county') == 'Cluj'

class TestDatabase:
    def test_seed(self):
        db = DatabaseManager()
        crops = db.execute('SELECT COUNT(*) FROM crops').fetchone()[0]
        assert crops >= 6

    def test_diseases(self):
        db = DatabaseManager()
        d = db.execute('SELECT COUNT(*) FROM diseases').fetchone()[0]
        assert d >= 3

    def test_fertilizers(self):
        db = DatabaseManager()
        f = db.execute('SELECT COUNT(*) FROM fertilizers').fetchone()[0]
        assert f >= 3

class TestCropManager:
    def test_list_crops(self):
        cm = CropManager()
        crops = cm.list_crops()
        assert len(crops) >= 6
        assert any(c['name'] == 'Rosii' for c in crops)

    def test_add_delete(self):
        cm = CropManager()
        cm.add_crop('TestCultura', 'TestCat', 'Ian', 'Dec', 'TestJud', 'test')
        crops = cm.list_crops()
        found = [c for c in crops if c['name'] == 'TestCultura']
        assert len(found) == 1
        cm.delete_crop(found[0]['id'])
        assert not any(c['name'] == 'TestCultura' for c in cm.list_crops())

class TestDiseaseManager:
    def test_search(self):
        dm = DiseaseManager()
        results = dm.search_by_symptoms('mucegai')
        assert len(results) > 0

    def test_match_crop(self):
        dm = DiseaseManager()
        results = dm.match_crop_disease('Rosii')
        assert len(results) >= 1

class TestFertilizer:
    def test_list(self):
        fc = FertilizerCalculator()
        f = fc.list_fertilizers()
        assert len(f) >= 3

    def test_calculate(self):
        fc = FertilizerCalculator()
        r = fc.calculate_dose(1, 100)
        assert r is not None
        assert r['total_dose_kg'] > 0

    def test_npk(self):
        fc = FertilizerCalculator()
        bal = fc.npk_balance([1, 2])
        assert bal['N'] > 0

class TestJournal:
    def test_add_list(self):
        jm = JournalManager()
        cm = CropManager()
        crops = cm.list_crops()
        if crops:
            jm.add_entry(crops[0]['id'], 'Irigare', 50.0, 'Test')
            entries = jm.list_entries()
            assert any('Irigare' in str(e['action']) for e in entries)
