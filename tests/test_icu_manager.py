import os
import sqlite3
import tempfile
import shutil
import datetime
import unittest
from unittest import mock

import icu_manager


class ICUTestCase(unittest.TestCase):
    def setUp(self):
        # Create isolated temp directory and database path per test
        self.tmpdir = tempfile.mkdtemp(prefix="icu_test_")
        self.db_path = os.path.join(self.tmpdir, "icu_test.db")

        # Redirect the application DB_FILE to the temp DB
        self._orig_db_file = icu_manager.DB_FILE
        icu_manager.DB_FILE = self.db_path

        # Initialize schema
        icu_manager.create_tables()

    def tearDown(self):
        # Restore original DB_FILE and cleanup temp dir
        icu_manager.DB_FILE = self._orig_db_file
        shutil.rmtree(self.tmpdir, ignore_errors=True)

    def _fetchall(self, query, params=None):
        conn = sqlite3.connect(self.db_path)
        try:
            cur = conn.cursor()
            cur.execute(query, params or [])
            return cur.fetchall()
        finally:
            conn.close()

    # 1. Should create schema and log initialization
    def test_create_tables_creates_schema_and_logs(self):
        tables = {name for (name,) in self._fetchall('SELECT name FROM sqlite_master WHERE type="table"')}
        self.assertTrue({'patients', 'vitals', 'medications', 'logs'}.issubset(tables))

        logs = self._fetchall('SELECT action, details FROM logs ORDER BY id')
        self.assertTrue(any(action == 'CREATE_TABLES' for action, _ in logs))

    # 2. Should add a patient and return id; defaults and log recorded
    def test_add_patient_persists_and_logs(self):
        pid = icu_manager.add_patient('Alice', 30, 'A1')
        self.assertIsInstance(pid, int)

        rows = self._fetchall('SELECT id, name, age, room, status FROM patients WHERE id = ?', (pid,))
        self.assertEqual(len(rows), 1)
        _id, name, age, room, status = rows[0]
        self.assertEqual(_id, pid)
        self.assertEqual(name, 'Alice')
        self.assertEqual(age, 30)
        self.assertEqual(room, 'A1')
        self.assertEqual(status, 'active')

        # Log entry exists
        logs = self._fetchall('SELECT action, details FROM logs WHERE action = "ADD_PATIENT"')
        self.assertEqual(len(logs), 1)
        self.assertIn('Alice', logs[0][1])

    # 3. Should get all patients
    def test_get_patients_returns_all(self):
        icu_manager.add_patient('Alice', 30, 'A1')
        icu_manager.add_patient('Bob', 55, 'B2')
        patients = icu_manager.get_patients()
        names = {row[1] for row in patients}  # name is column 1
        self.assertTrue({'Alice', 'Bob'}.issubset(names))

    # 4. Should add vitals and retrieve in reverse chronological order; log recorded
    def test_add_and_get_vitals_order_and_logging(self):
        pid = icu_manager.add_patient('Charlie', 40, 'C3')
        dt1 = datetime.datetime(2023, 1, 1, 10, 0, 0)
        dt2 = datetime.datetime(2023, 1, 1, 12, 0, 0)
        with mock.patch('icu_manager.datetime.datetime') as mock_dt:
            mock_dt.now.side_effect = [dt1, dt2]
            mock_dt.isoformat = datetime.datetime.isoformat
            # First vitals
            icu_manager.add_vitals(pid, 80, '120/80', 36.6, 98, 16)
            # Second vitals later
            icu_manager.add_vitals(pid, 85, '118/79', 36.7, 99, 17)

        vitals = icu_manager.get_vitals(pid)
        self.assertGreaterEqual(len(vitals), 2)
        timestamps = [row[2] for row in vitals]  # timestamp col index 2
        self.assertEqual(timestamps[0], dt2.isoformat())
        self.assertEqual(timestamps[1], dt1.isoformat())

        # Log entries for vitals additions exist
        logs = self._fetchall('SELECT action FROM logs WHERE action = "ADD_VITALS"')
        self.assertEqual(len(logs), 2)

    # 5. Should record medication and create log
    def test_add_medication_persists_and_logs(self):
        pid = icu_manager.add_patient('Dana', 28, 'D4')
        icu_manager.add_medication(pid, 'Morphine', '5mg', 'Nurse Joy', 'Pain management')
        meds = self._fetchall('SELECT patient_id, medication_name, dosage, administered_by, notes FROM medications')
        self.assertEqual(len(meds), 1)
        self.assertEqual(meds[0][0], pid)
        self.assertEqual(meds[0][1], 'Morphine')
        self.assertEqual(meds[0][2], '5mg')
        self.assertEqual(meds[0][3], 'Nurse Joy')
        self.assertEqual(meds[0][4], 'Pain management')

        logs = self._fetchall('SELECT action FROM logs WHERE action = "ADD_MEDICATION"')
        self.assertEqual(len(logs), 1)

    # 6. Should return critical alerts for low O2 or high HR and exclude normal
    def test_critical_alerts_filters_conditions(self):
        p_normal = icu_manager.add_patient('Eve', 60, 'E5')
        p_critical = icu_manager.add_patient('Frank', 65, 'F6')

        # Normal vitals
        icu_manager.add_vitals(p_normal, heart_rate=75, blood_pressure='120/80', temperature=36.6, oxygen_saturation=96, respiratory_rate=16)
        # Critical vitals (low O2)
        icu_manager.add_vitals(p_critical, heart_rate=85, blood_pressure='118/79', temperature=37.0, oxygen_saturation=88, respiratory_rate=18)
        # Critical vitals (high HR)
        icu_manager.add_vitals(p_critical, heart_rate=130, blood_pressure='130/85', temperature=37.2, oxygen_saturation=95, respiratory_rate=20)

        alerts = icu_manager.critical_alerts()
        self.assertTrue(len(alerts) >= 2)
        alert_names = {row[0] for row in alerts}  # name column from join select
        self.assertIn('Frank', alert_names)
        self.assertNotIn('Eve', alert_names)

        # All returned alerts must satisfy condition
        for _, o2, hr, _ in alerts:
            self.assertTrue(o2 < 90 or hr > 120)

    # 7. Should filter vitals by patient in get_vitals
    def test_get_vitals_filters_by_patient(self):
        p1 = icu_manager.add_patient('Gina', 45, 'G7')
        p2 = icu_manager.add_patient('Hank', 52, 'H8')
        icu_manager.add_vitals(p1, 70, '115/75', 36.5, 97, 15)
        icu_manager.add_vitals(p2, 72, '117/76', 36.7, 98, 16)

        vitals_p1 = icu_manager.get_vitals(p1)
        self.assertTrue(all(row[1] == p1 for row in vitals_p1))

    # 8. Should have get_patients reflect newly added patients count
    def test_get_patients_count_matches_insertions(self):
        before = len(icu_manager.get_patients())
        icu_manager.add_patient('Ivy', 33, 'I9')
        icu_manager.add_patient('Jack', 29, 'J10')
        after = len(icu_manager.get_patients())
        self.assertEqual(after, before + 2)


if __name__ == '__main__':
    unittest.main(verbosity=2)
