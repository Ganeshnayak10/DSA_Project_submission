import unittest
import tempfile
from pathlib import Path
import database
from app import app

class TestCampusFindWeb(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        database.DB_PATH=Path(self.tmp.name)/"test.db"
        database.init_db()
        app.config["TESTING"]=True
        self.client=app.test_client()

    def tearDown(self):
        self.tmp.cleanup()

    def test_report_and_edit_pages(self):
        response=self.client.post("/report",data={
            "name":"Test ID Card","category":"ID Card","description":"Blue card",
            "location":"Library","date":"2026-12-27","report_type":"lost"
        },follow_redirects=True)
        self.assertEqual(response.status_code,200)
        self.assertIn(b"Test ID Card",response.data)
        item=database.get_items()[0]
        response=self.client.post(f"/edit/{item['id']}",data={
            "name":"Updated ID Card","category":"ID Card","description":"Blue card",
            "location":"Library","date":"2026-12-27","report_type":"lost"
        },follow_redirects=True)
        self.assertIn(b"Updated ID Card",response.data)

if __name__ == "__main__":
    unittest.main()
