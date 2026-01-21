#!/usr/bin/env python3
"""
ICU Patient Management System
This application simulates ICU operations using SQLite, highlighting parallels between ICU experience and software engineering:
- Precise electronic documentation: Versioned database schema with audit logs.
- Agile problem-solving: Quick queries for critical conditions.
- Multidisciplinary communication: CLI interface for team interactions.
- Attention to detail: Rigorous data validation and error handling.
- Intentional transformation: From healthcare protocols to tech solutions.

Author: [Your Name]
"""

import sqlite3
import datetime
import json
import os
from typing import Optional, List, Tuple, Any
from config import config

# Database file: loaded from centralized config
DB_FILE = config.DB_FILE


def connect_db() -> sqlite3.Connection:
    """Establish connection to SQLite database with safe defaults.

    - Enforces foreign key constraints.
    - Returns a connection; callers should prefer context managers.
    """
    conn = sqlite3.connect(DB_FILE, timeout=config.DB_TIMEOUT)
    # Enforce foreign key constraints for referential integrity
    if config.DB_FOREIGN_KEYS:
        conn.execute('PRAGMA foreign_keys = ON;')
    return conn


def _read_schema() -> str:
    """Load schema SQL from file, raising a clear error if missing."""
    schema_path = 'criar-tabela.sql'
    if not os.path.exists(schema_path):
        raise FileNotFoundError(f"Schema file not found: {schema_path}")
    with open(schema_path, 'r', encoding='utf-8') as f:
        return f.read()


def create_tables() -> None:
    """Create database tables idempotently.

    Uses the schema file (with IF NOT EXISTS) and logs the action. Any error reading
    the schema or executing it will raise, so callers can handle/report appropriately.
    """
    schema = _read_schema()
    with connect_db() as conn:
        conn.executescript(schema)
    # Log after successful schema creation
    log_action('CREATE_TABLES', 'Database schema initialized')


def log_action(action: str, details: str) -> None:
    """Log actions to the logs table for audit trail.

    Logging failures should not crash the main application flow, so exceptions
    are caught and suppressed after best-effort attempt.
    """
    try:
        timestamp = datetime.datetime.now().isoformat()
        with connect_db() as conn:
            conn.execute(
                'INSERT INTO logs (action, details, timestamp) VALUES (?, ?, ?)',
                (action, details, timestamp),
            )
    except Exception:
        # Best effort logging; avoid cascading failures
        pass


def _validate_non_empty_str(value: str, field: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be a non-empty string")


def _validate_positive_int(value: Any, field: str) -> int:
    try:
        ivalue = int(value)
    except (TypeError, ValueError):
        raise ValueError(f"{field} must be an integer")
    if ivalue < 0:
        raise ValueError(f"{field} must be non-negative")
    return ivalue


def _validate_vitals(heart_rate, blood_pressure, temperature, oxygen_saturation, respiratory_rate) -> None:
    # heart_rate
    hr = _validate_positive_int(heart_rate, 'heart_rate')
    if hr == 0 or hr > 300:
        raise ValueError('heart_rate out of realistic range')

    # blood_pressure as string like '120/80'
    _validate_non_empty_str(str(blood_pressure), 'blood_pressure')

    # temperature (Celsius) reasonable human range 30-45
    try:
        temp = float(temperature)
    except (TypeError, ValueError):
        raise ValueError('temperature must be a number')
    if not (30.0 <= temp <= 45.0):
        raise ValueError('temperature out of realistic range')

    # oxygen_saturation 0-100
    o2 = _validate_positive_int(oxygen_saturation, 'oxygen_saturation')
    if o2 > 100:
        raise ValueError('oxygen_saturation out of range (0-100)')

    # respiratory_rate 0-100
    rr = _validate_positive_int(respiratory_rate, 'respiratory_rate')
    if rr == 0 or rr > 100:
        raise ValueError('respiratory_rate out of realistic range')


def add_patient(name: str, age: int, room: str) -> int:
    """Add a new patient with validation.

    Returns the new patient id.
    """
    _validate_non_empty_str(name, 'name')
    _validate_non_empty_str(room, 'room')
    age_i = _validate_positive_int(age, 'age')

    admission_date = datetime.datetime.now().isoformat()
    with connect_db() as conn:
        cur = conn.execute(
            'INSERT INTO patients (name, age, admission_date, room) VALUES (?, ?, ?, ?)',
            (name.strip(), age_i, admission_date, room.strip()),
        )
        patient_id = cur.lastrowid
    log_action('ADD_PATIENT', f'Patient {name} added with ID {patient_id}')
    return patient_id


def add_vitals(patient_id: int, heart_rate, blood_pressure, temperature, oxygen_saturation, respiratory_rate) -> None:
    """Add vitals for a patient with validation and proper timestamping."""
    pid = _validate_positive_int(patient_id, 'patient_id')
    _validate_vitals(heart_rate, blood_pressure, temperature, oxygen_saturation, respiratory_rate)

    timestamp = datetime.datetime.now().isoformat()
    with connect_db() as conn:
        conn.execute(
            (
                'INSERT INTO vitals (patient_id, timestamp, heart_rate, blood_pressure, temperature, oxygen_saturation, respiratory_rate) '
                'VALUES (?, ?, ?, ?, ?, ?, ?)'
            ),
            (pid, timestamp, int(heart_rate), str(blood_pressure), float(temperature), int(oxygen_saturation), int(respiratory_rate)),
        )
    log_action('ADD_VITALS', f'Vitals added for patient {pid}')


def add_medication(patient_id: int, medication_name: str, dosage: str, administered_by: str, notes: str = '') -> None:
    """Add medication administration record with validation."""
    pid = _validate_positive_int(patient_id, 'patient_id')
    _validate_non_empty_str(medication_name, 'medication_name')
    _validate_non_empty_str(dosage, 'dosage')
    _validate_non_empty_str(administered_by, 'administered_by')

    timestamp = datetime.datetime.now().isoformat()
    with connect_db() as conn:
        conn.execute(
            'INSERT INTO medications (patient_id, medication_name, dosage, timestamp, administered_by, notes) VALUES (?, ?, ?, ?, ?, ?)',
            (pid, medication_name.strip(), dosage.strip(), timestamp, administered_by.strip(), notes or ''),
        )
    log_action('ADD_MEDICATION', f'Medication {medication_name} administered to patient {pid}')


def get_patients() -> List[Tuple]:
    """Retrieve all patients."""
    with connect_db() as conn:
        cur = conn.execute('SELECT * FROM patients')
        return cur.fetchall()


def get_vitals(patient_id: int) -> List[Tuple]:
    """Retrieve vitals for a patient ordered by timestamp descending."""
    pid = _validate_positive_int(patient_id, 'patient_id')
    with connect_db() as conn:
        cur = conn.execute(
            'SELECT * FROM vitals WHERE patient_id = ? ORDER BY timestamp DESC',
            (pid,),
        )
        return cur.fetchall()


def critical_alerts() -> List[Tuple]:
    """Query for critical conditions: low oxygen (<90) or high heart rate (>120)."""
    with connect_db() as conn:
        cur = conn.execute(
            '''
            SELECT p.name, v.oxygen_saturation, v.heart_rate, v.timestamp
            FROM patients p
            JOIN vitals v ON p.id = v.patient_id
            WHERE v.oxygen_saturation < 90 OR v.heart_rate > 120
            ORDER BY v.timestamp DESC
            '''
        )
        return cur.fetchall()


def cli_interface() -> None:
    """Simple CLI for user interactions with robust error handling."""
    print("ICU Patient Management System")
    print("Commands: add_patient, add_vitals, add_medication, list_patients, view_vitals, alerts, quit")

    while True:
        try:
            cmd = input("Enter command: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break

        try:
            if cmd == 'quit':
                break
            elif cmd == 'add_patient':
                name = input("Name: ")
                age = input("Age: ")
                room = input("Room: ")
                patient_id = add_patient(name, age, room)
                print(f"Patient added with ID {patient_id}")
            elif cmd == 'add_vitals':
                patient_id = input("Patient ID: ")
                hr = input("Heart Rate: ")
                bp = input("Blood Pressure: ")
                temp = input("Temperature: ")
                o2 = input("Oxygen Saturation: ")
                rr = input("Respiratory Rate: ")
                add_vitals(patient_id, hr, bp, temp, o2, rr)
                print("Vitals added")
            elif cmd == 'add_medication':
                patient_id = input("Patient ID: ")
                med = input("Medication: ")
                dose = input("Dosage: ")
                admin = input("Administered by: ")
                notes = input("Notes: ")
                add_medication(patient_id, med, dose, admin, notes)
                print("Medication added")
            elif cmd == 'list_patients':
                patients = get_patients()
                for p in patients:
                    print(p)
            elif cmd == 'view_vitals':
                patient_id = input("Patient ID: ")
                vitals = get_vitals(patient_id)
                for v in vitals:
                    print(v)
            elif cmd == 'alerts':
                alerts = critical_alerts()
                if alerts:
                    print("Critical Alerts:")
                    for a in alerts:
                        print(a)
                else:
                    print("No critical alerts")
            else:
                print("Unknown command")
        except ValueError as ve:
            print(f"Input error: {ve}")
        except sqlite3.IntegrityError as ie:
            print(f"Database integrity error: {ie}")
        except FileNotFoundError as fnfe:
            print(f"Configuration error: {fnfe}")
        except Exception as ex:
            print(f"Unexpected error: {ex}")


if __name__ == '__main__':
    try:
        create_tables()
    except Exception as e:
        print(f"Failed to initialize database: {e}")
    cli_interface()
