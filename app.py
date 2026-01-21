#!/usr/bin/env python3
"""
ICU Patient Management System - Web Interface
Flask-based web application with HTML/CSS
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
import icu_manager
import sqlite3
from datetime import datetime
from config import config

app = Flask(__name__, template_folder='templates')
app.secret_key = config.SECRET_KEY
app.debug = config.WEB_DEBUG

# ==================== Helper Functions ====================

def get_db_connection():
    """Get database connection."""
    return icu_manager.connect_db()

def format_timestamp(timestamp):
    """Format ISO timestamp to readable format."""
    try:
        dt = datetime.fromisoformat(timestamp)
        return dt.strftime("%d/%m/%Y %H:%M")
    except:
        return timestamp

# ==================== Routes ====================

@app.route('/')
def index():
    """Home page with dashboard."""
    try:
        patients = icu_manager.get_patients()
        alerts = icu_manager.critical_alerts()
        
        conn = get_db_connection()
        cur = conn.execute('SELECT COUNT(*) FROM logs')
        total_logs = cur.fetchone()[0]
        
        cur = conn.execute(
            'SELECT action, details, timestamp FROM logs ORDER BY timestamp DESC LIMIT 5'
        )
        recent_logs = cur.fetchall()
        conn.close()
        
        stats = {
            'total_patients': len(patients),
            'total_alerts': len(alerts),
            'total_logs': total_logs
        }
        
        return render_template('index.html', 
                             stats=stats, 
                             alerts=alerts,
                             recent_logs=recent_logs,
                             format_timestamp=format_timestamp)
    except Exception as e:
        flash(f"Erro: {e}", "error")
        return redirect(url_for('index'))

@app.route('/patients')
def patients_list():
    """Display all patients."""
    try:
        patients = icu_manager.get_patients()
        patients_data = []
        
        for p in patients:
            admission_date = p[3][:10] if len(p[3]) >= 10 else p[3]
            patients_data.append({
                'id': p[0],
                'name': p[1],
                'age': p[2],
                'admission_date': admission_date,
                'room': p[4]
            })
        
        return render_template('patients.html', patients=patients_data)
    except Exception as e:
        flash(f"Erro ao carregar pacientes: {e}", "error")
        return redirect(url_for('index'))

@app.route('/patient/<int:patient_id>')
def patient_detail(patient_id):
    """Display patient details and vitals."""
    try:
        patients = icu_manager.get_patients()
        patient = None
        
        for p in patients:
            if p[0] == patient_id:
                patient = {
                    'id': p[0],
                    'name': p[1],
                    'age': p[2],
                    'admission_date': p[3],
                    'room': p[4]
                }
                break
        
        if not patient:
            flash("Paciente não encontrado", "error")
            return redirect(url_for('patients_list'))
        
        vitals = icu_manager.get_vitals(patient_id)
        vitals_data = []
        
        for v in vitals:
            timestamp = v[2][:16] if len(v[2]) >= 16 else v[2]
            vitals_data.append({
                'id': v[0],
                'timestamp': timestamp,
                'heart_rate': v[3],
                'blood_pressure': v[4],
                'temperature': v[6],
                'oxygen_saturation': v[5],
                'respiratory_rate': v[7],
                'status': 'critical' if v[5] < 90 or v[3] > 120 else 'normal'
            })
        
        conn = get_db_connection()
        cur = conn.execute(
            'SELECT medication_name, dosage, timestamp, administered_by FROM medications WHERE patient_id = ? ORDER BY timestamp DESC LIMIT 10',
            (patient_id,)
        )
        medications = cur.fetchall()
        conn.close()
        
        medications_data = []
        for m in medications:
            medications_data.append({
                'medication': m[0],
                'dosage': m[1],
                'timestamp': m[2][:16],
                'administered_by': m[3]
            })
        
        return render_template('patient_detail.html',
                             patient=patient,
                             vitals=vitals_data,
                             medications=medications_data)
    except Exception as e:
        flash(f"Erro ao carregar detalhes: {e}", "error")
        return redirect(url_for('patients_list'))

@app.route('/add-patient', methods=['GET', 'POST'])
def add_patient():
    """Add new patient."""
    if request.method == 'POST':
        try:
            name = request.form['name']
            age = request.form['age']
            room = request.form['room']
            
            patient_id = icu_manager.add_patient(name, age, room)
            flash(f"Paciente adicionado com ID {patient_id}", "success")
            return redirect(url_for('patient_detail', patient_id=patient_id))
        except ValueError as e:
            flash(f"Erro de validação: {e}", "error")
        except Exception as e:
            flash(f"Erro ao adicionar paciente: {e}", "error")
    
    return render_template('add_patient.html')

@app.route('/add-vitals/<int:patient_id>', methods=['GET', 'POST'])
def add_vitals(patient_id):
    """Add vitals for a patient."""
    try:
        patients = icu_manager.get_patients()
        patient = None
        
        for p in patients:
            if p[0] == patient_id:
                patient = p[1]
                break
        
        if not patient:
            flash("Paciente não encontrado", "error")
            return redirect(url_for('patients_list'))
        
        if request.method == 'POST':
            try:
                icu_manager.add_vitals(
                    patient_id,
                    request.form['heart_rate'],
                    request.form['blood_pressure'],
                    request.form['temperature'],
                    request.form['oxygen_saturation'],
                    request.form['respiratory_rate']
                )
                flash("Sinais vitais registrados com sucesso", "success")
                return redirect(url_for('patient_detail', patient_id=patient_id))
            except ValueError as e:
                flash(f"Erro de validação: {e}", "error")
            except Exception as e:
                flash(f"Erro ao adicionar vitais: {e}", "error")
        
        return render_template('add_vitals.html', patient_id=patient_id, patient_name=patient)
    except Exception as e:
        flash(f"Erro: {e}", "error")
        return redirect(url_for('patients_list'))

@app.route('/alerts')
def alerts():
    """Display critical alerts."""
    try:
        critical_alerts = icu_manager.critical_alerts()
        alerts_data = []
        
        for alert in critical_alerts:
            timestamp = alert[3][:16] if len(alert[3]) >= 16 else alert[3]
            alerts_data.append({
                'patient_name': alert[0],
                'oxygen_saturation': alert[1],
                'heart_rate': alert[2],
                'timestamp': timestamp,
                'severity': 'high' if alert[1] < 80 or alert[2] > 140 else 'medium'
            })
        
        return render_template('alerts.html', alerts=alerts_data)
    except Exception as e:
        flash(f"Erro ao carregar alertas: {e}", "error")
        return redirect(url_for('index'))

@app.route('/logs')
def logs():
    """Display activity logs."""
    try:
        conn = get_db_connection()
        cur = conn.execute('SELECT action, details, timestamp FROM logs ORDER BY timestamp DESC LIMIT 50')
        logs_data = cur.fetchall()
        conn.close()
        
        logs_formatted = []
        for log in logs_data:
            logs_formatted.append({
                'action': log[0],
                'details': log[1],
                'timestamp': format_timestamp(log[2])
            })
        
        return render_template('logs.html', logs=logs_formatted)
    except Exception as e:
        flash(f"Erro ao carregar logs: {e}", "error")
        return redirect(url_for('index'))

@app.route('/add-medication/<int:patient_id>', methods=['GET', 'POST'])
def add_medication(patient_id):
    """Add medication for a patient."""
    try:
        patients = icu_manager.get_patients()
        patient = None
        
        for p in patients:
            if p[0] == patient_id:
                patient = p[1]
                break
        
        if not patient:
            flash("Paciente não encontrado", "error")
            return redirect(url_for('patients_list'))
        
        if request.method == 'POST':
            try:
                icu_manager.add_medication(
                    patient_id,
                    request.form['medication_name'],
                    request.form['dosage'],
                    request.form['administered_by'],
                    request.form.get('notes', '')
                )
                flash("Medicação registrada com sucesso", "success")
                return redirect(url_for('patient_detail', patient_id=patient_id))
            except ValueError as e:
                flash(f"Erro de validação: {e}", "error")
            except Exception as e:
                flash(f"Erro ao adicionar medicação: {e}", "error")
        
        return render_template('add_medication.html', patient_id=patient_id, patient_name=patient)
    except Exception as e:
        flash(f"Erro: {e}", "error")
        return redirect(url_for('patients_list'))

@app.route('/api/patients')
def api_patients():
    """API endpoint for patients data."""
    try:
        patients = icu_manager.get_patients()
        return jsonify({
            'status': 'success',
            'count': len(patients),
            'data': [
                {'id': p[0], 'name': p[1], 'age': p[2], 'room': p[4]}
                for p in patients
            ]
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/alerts')
def api_alerts():
    """API endpoint for critical alerts."""
    try:
        alerts = icu_manager.critical_alerts()
        return jsonify({
            'status': 'success',
            'count': len(alerts),
            'data': [
                {
                    'patient': alert[0],
                    'oxygen': alert[1],
                    'heart_rate': alert[2],
                    'timestamp': alert[3]
                }
                for alert in alerts
            ]
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

# ==================== Error Handlers ====================

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return render_template('404.html'), 404

@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors."""
    return render_template('500.html'), 500

# ==================== Main ====================

if __name__ == '__main__':
    try:
        icu_manager.create_tables()
    except Exception as e:
        print(f"Erro ao inicializar banco de dados: {e}")
    
    print(f"Iniciando servidor em {config.get_web_url()}")
    print(f"Banco de dados: {config.DB_FILE}")
    print(f"Ambiente: {config.ENVIRONMENT}")
    
    app.run(
        debug=config.WEB_DEBUG,
        host=config.WEB_HOST,
        port=config.WEB_PORT,
        threaded=config.WEB_THREADED
    )
