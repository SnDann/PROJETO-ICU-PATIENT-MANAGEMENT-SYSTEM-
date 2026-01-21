-- ICU Patient Management Database Schema
-- This schema simulates electronic documentation in ICU, with precise data types and relationships
-- Paralleling software engineering: versioned schema, clear naming, constraints for data integrity

-- Patients table: Core patient information, akin to patient records in ICU
CREATE TABLE IF NOT EXISTS patients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    admission_date TEXT NOT NULL,  -- ISO format: YYYY-MM-DD HH:MM:SS
    room TEXT NOT NULL,
    status TEXT DEFAULT 'active'  -- active, discharged, critical
);

-- Vitals table: Real-time monitoring data, critical for ICU decision-making
CREATE TABLE IF NOT EXISTS vitals (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER NOT NULL,
    timestamp TEXT NOT NULL,  -- ISO format
    heart_rate INTEGER,  -- bpm
    blood_pressure TEXT,  -- e.g., '120/80'
    temperature REAL,  -- Celsius
    oxygen_saturation INTEGER,  -- %
    respiratory_rate INTEGER,  -- breaths per minute
    FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE CASCADE
);

-- Medications table: Medication administration logs, ensuring traceability
CREATE TABLE IF NOT EXISTS medications (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER NOT NULL,
    medication_name TEXT NOT NULL,
    dosage TEXT NOT NULL,  -- e.g., '10mg'
    timestamp TEXT NOT NULL,
    administered_by TEXT NOT NULL,  -- Nurse/Doctor name
    notes TEXT,  -- Additional details
    FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE CASCADE
);

-- Logs table: Audit trail for all actions, simulating ICU documentation protocols
CREATE TABLE IF NOT EXISTS logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    action TEXT NOT NULL,  -- e.g., 'INSERT_PATIENT', 'UPDATE_VITALS'
    details TEXT NOT NULL,  -- JSON-like string for details
    timestamp TEXT NOT NULL
);
