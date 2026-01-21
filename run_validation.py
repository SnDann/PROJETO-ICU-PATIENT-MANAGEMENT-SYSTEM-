#!/usr/bin/env python3
"""
Script de Validacao - ICU Patient Management System
Executa testes funcionais e valida integridade do codigo
"""

import sys
import os
import sqlite3
import tempfile
import shutil
import datetime
from pathlib import Path

# Adicionar diretorio ao path para importar icu_manager
sys.path.insert(0, str(Path(__file__).parent))

try:
    import icu_manager
except ImportError as e:
    print(f"Erro ao importar icu_manager: {e}")
    sys.exit(1)


class TestValidator:
    """Validador de testes para o ICU Manager"""
    
    def __init__(self):
        self.tests_passed = 0
        self.tests_failed = 0
        self.tmpdir = None
        self.orig_db_file = None
        
    def setup_test_env(self):
        """Configura ambiente de teste isolado"""
        self.tmpdir = tempfile.mkdtemp(prefix="icu_validation_")
        self.orig_db_file = icu_manager.DB_FILE
        self.db_path = os.path.join(self.tmpdir, "test.db")
        icu_manager.DB_FILE = self.db_path
        
    def cleanup_test_env(self):
        """Limpa ambiente de teste"""
        icu_manager.DB_FILE = self.orig_db_file
        if self.tmpdir and os.path.exists(self.tmpdir):
            shutil.rmtree(self.tmpdir, ignore_errors=True)
    
    def assert_test(self, condition, message):
        """Helper para assert"""
        if condition:
            self.tests_passed += 1
            print(f"  [PASS] {message}")
            return True
        else:
            self.tests_failed += 1
            print(f"  [FAIL] {message}")
            return False
    
    def run_test_1_schema_creation(self):
        """Teste 1: Criacao de schema"""
        print("\n[Teste 1] Criacao de Schema")
        try:
            icu_manager.create_tables()
            
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
            tables = {row[0] for row in cursor.fetchall()}
            conn.close()
            
            expected_tables = {'patients', 'vitals', 'medications', 'logs'}
            self.assert_test(expected_tables.issubset(tables), 
                           f"Todas as tabelas criadas: {tables}")
            return True
        except Exception as e:
            print(f"  [FAIL] Erro: {e}")
            self.tests_failed += 1
            return False
    
    def run_test_2_add_patient(self):
        """Teste 2: Adicionar paciente"""
        print("\n[Teste 2] Adicionar Paciente")
        try:
            pid = icu_manager.add_patient("Maria Silva", 35, "ICU-01")
            self.assert_test(isinstance(pid, int) and pid > 0, 
                           f"Paciente adicionado com ID {pid}")
            
            patients = icu_manager.get_patients()
            found = any(p[1] == "Maria Silva" for p in patients)
            self.assert_test(found, "Paciente encontrado na query SELECT")
            return True
        except Exception as e:
            print(f"  [FAIL] Erro: {e}")
            self.tests_failed += 1
            return False
    
    def run_test_3_vitals_recording(self):
        """Teste 3: Registrar sinais vitais"""
        print("\n[Teste 3] Registrar Sinais Vitais")
        try:
            pid = icu_manager.add_patient("Joao Santos", 62, "ICU-02")
            
            # Vitals normais
            icu_manager.add_vitals(pid, 72, "120/80", 36.8, 98, 16)
            vitals = icu_manager.get_vitals(pid)
            self.assert_test(len(vitals) > 0, "Vitals registrados e recuperados")
            
            # Validar valores
            vitals_record = vitals[0]
            self.assert_test(vitals_record[1] == pid, f"Patient ID correto: {pid}")
            return True
        except Exception as e:
            print(f"  [FAIL] Erro: {e}")
            self.tests_failed += 1
            return False
    
    def run_test_4_critical_alerts(self):
        """Teste 4: Alertas criticos"""
        print("\n[Teste 4] Deteccao de Alertas Criticos")
        try:
            # Paciente normal
            p_normal = icu_manager.add_patient("Pedro Normal", 45, "ICU-03")
            icu_manager.add_vitals(p_normal, 70, "115/75", 36.5, 97, 15)
            
            # Paciente critico (O2 baixo)
            p_critico = icu_manager.add_patient("Ana Critica", 58, "ICU-04")
            icu_manager.add_vitals(p_critico, 65, "110/70", 36.6, 87, 14)
            
            alerts = icu_manager.critical_alerts()
            found_critical = any(a[0] == "Ana Critica" for a in alerts)
            found_normal = any(a[0] == "Pedro Normal" for a in alerts)
            
            self.assert_test(found_critical, "Paciente critico detectado")
            self.assert_test(not found_normal, "Paciente normal nao alertado")
            return True
        except Exception as e:
            print(f"  [FAIL] Erro: {e}")
            self.tests_failed += 1
            return False
    
    def run_test_5_medication_logging(self):
        """Teste 5: Registrar medicacoes"""
        print("\n[Teste 5] Registrar Medicacoes")
        try:
            pid = icu_manager.add_patient("Carlos Medicado", 71, "ICU-05")
            
            icu_manager.add_medication(
                pid, 
                "Antibiotico XYZ", 
                "500mg", 
                "Dra. Carla",
                "Infeccao respiratoria"
            )
            
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT patient_id, medication_name FROM medications WHERE patient_id = ?", (pid,))
            med_record = cursor.fetchone()
            conn.close()
            
            self.assert_test(med_record is not None, "Medicacao registrada")
            if med_record:
                self.assert_test(med_record[1] == "Antibiotico XYZ", 
                               "Nome da medicacao correto")
            return True
        except Exception as e:
            print(f"  [FAIL] Erro: {e}")
            self.tests_failed += 1
            return False
    
    def run_test_6_validation_errors(self):
        """Teste 6: Validacao de entrada"""
        print("\n[Teste 6] Validacao de Entrada")
        tests_passed = 0
        
        # Teste: Nome vazio
        try:
            icu_manager.add_patient("", 30, "ICU-06")
            print("  [FAIL] Deveria rejeitar nome vazio")
            self.tests_failed += 1
        except ValueError:
            print("  [PASS] Nome vazio rejeitado")
            tests_passed += 1
        
        # Teste: Idade negativa
        try:
            icu_manager.add_patient("Invalid Age", -5, "ICU-06")
            print("  [FAIL] Deveria rejeitar idade negativa")
            self.tests_failed += 1
        except ValueError:
            print("  [PASS] Idade negativa rejeitada")
            tests_passed += 1
        
        # Teste: Heart rate fora do range
        try:
            pid = icu_manager.add_patient("Test HR", 40, "ICU-06")
            icu_manager.add_vitals(pid, 350, "120/80", 36.8, 95, 16)  # HR > 300
            print("  [FAIL] Deveria rejeitar HR > 300")
            self.tests_failed += 1
        except ValueError:
            print("  [PASS] Heart rate > 300 rejeitado")
            tests_passed += 1
        
        # Teste: Temperatura fora do range
        try:
            pid = icu_manager.add_patient("Test Temp", 40, "ICU-07")
            icu_manager.add_vitals(pid, 80, "120/80", 50.0, 95, 16)  # Temp > 45
            print("  [FAIL] Deveria rejeitar temperatura > 45")
            self.tests_failed += 1
        except ValueError:
            print("  [PASS] Temperatura > 45C rejeitada")
            tests_passed += 1
        
        if tests_passed == 4:
            self.tests_passed += 4
        return tests_passed == 4
    
    def run_test_7_audit_logging(self):
        """Teste 7: Logging de auditoria"""
        print("\n[Teste 7] Logging de Auditoria")
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM logs WHERE action = 'CREATE_TABLES'")
            log_count_start = cursor.fetchone()[0]
            conn.close()
            
            pid = icu_manager.add_patient("Audit Test", 50, "ICU-08")
            
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM logs WHERE action = 'ADD_PATIENT'")
            log_count = cursor.fetchone()[0]
            conn.close()
            
            self.assert_test(log_count > 0, f"Log de ADD_PATIENT registrado ({log_count} entradas)")
            return True
        except Exception as e:
            print(f"  [FAIL] Erro: {e}")
            self.tests_failed += 1
            return False
    
    def run_test_8_database_isolation(self):
        """Teste 8: Isolamento de dados por paciente"""
        print("\n[Teste 8] Isolamento de Dados")
        try:
            p1 = icu_manager.add_patient("Paciente 1", 30, "ICU-09")
            p2 = icu_manager.add_patient("Paciente 2", 40, "ICU-10")
            
            icu_manager.add_vitals(p1, 70, "120/80", 36.8, 98, 16)
            icu_manager.add_vitals(p2, 80, "130/85", 37.2, 97, 17)
            
            vitals_p1 = icu_manager.get_vitals(p1)
            all_correct = all(v[1] == p1 for v in vitals_p1)
            
            self.assert_test(all_correct, 
                           f"Vitals de P1 isolados (recuperou {len(vitals_p1)} registros)")
            return True
        except Exception as e:
            print(f"  [FAIL] Erro: {e}")
            self.tests_failed += 1
            return False
    
    def run_all_tests(self):
        """Executa toda a suite de testes"""
        print("=" * 70)
        print("VALIDACAO DO ICU PATIENT MANAGEMENT SYSTEM")
        print("=" * 70)
        
        self.setup_test_env()
        
        try:
            # Criar tabelas uma vez
            icu_manager.create_tables()
            
            # Executar testes
            self.run_test_1_schema_creation()
            self.run_test_2_add_patient()
            self.run_test_3_vitals_recording()
            self.run_test_4_critical_alerts()
            self.run_test_5_medication_logging()
            self.run_test_6_validation_errors()
            self.run_test_7_audit_logging()
            self.run_test_8_database_isolation()
            
        finally:
            self.cleanup_test_env()
        
        # Resumo
        print("\n" + "=" * 70)
        print("RESUMO DOS TESTES")
        print("=" * 70)
        total = self.tests_passed + self.tests_failed
        print(f"Testes Passados: {self.tests_passed}")
        print(f"Testes Falhados: {self.tests_failed}")
        print(f"Total: {total}")
        print(f"Taxa de Sucesso: {self.tests_passed/total*100:.1f}%")
        
        if self.tests_failed == 0:
            print("\nTODOS OS TESTES PASSARAM! Projeto validado com sucesso.")
            return 0
        else:
            print(f"\n{self.tests_failed} teste(s) falharam. Verifique os detalhes acima.")
            return 1


if __name__ == "__main__":
    validator = TestValidator()
    exit_code = validator.run_all_tests()
    sys.exit(exit_code)
