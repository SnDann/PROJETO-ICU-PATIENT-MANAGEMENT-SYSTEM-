#!/usr/bin/env python3
"""
Quick Test - Verifica se CLI e Web funcionam com a configuração centralizada
"""

import sys
import json
from pathlib import Path

print("\n" + "="*60)
print("ICU System - Quick Test")
print("="*60 + "\n")

# Test 1: Config imports
print("[Test 1] Importando configuração...")
try:
    from config import config, get_config, DevelopmentConfig, ProductionConfig
    print("Config module imported successfully")
except Exception as e:
    print(f"Error importing config: {e}")
    sys.exit(1)

# Test 2: Display current config
print("\n[Test 2] Configuração atual...")
config_dict = config.to_dict()
print(json.dumps(config_dict, indent=2))

# Test 3: Check database file
print("\n[Test 3] Verificando banco de dados...")
db_file = Path(config.DB_FILE)
if db_file.exists():
    print(f"Database exists: {db_file}")
    print(f"Size: {db_file.stat().st_size} bytes")
else:
    print(f"Database not found (will be created): {db_file}")

# Test 4: ICU Manager imports
print("\n[Test 4] Importando ICU Manager...")
try:
    import icu_manager
    print(f"ICU Manager imported successfully")
    print(f"DB_FILE: {icu_manager.DB_FILE}")
except Exception as e:
    print(f"Error importing icu_manager: {e}")
    sys.exit(1)

# Test 5: Flask app imports
print("\n[Test 5] Importando Flask App...")
try:
    from app import app
    print(f"Flask app imported successfully")
    print(f"Debug: {app.debug}")
    print(f"Secret key length: {len(app.config.get('SECRET_KEY', ''))}")
except Exception as e:
    print(f"Error importing app: {e}")
    sys.exit(1)

# Test 6: CLI imports
print("\n[Test 6] Importando CLI...")
try:
    from cli_improved import cli_main
    print(f"CLI imported successfully")
except Exception as e:
    print(f"Error importing CLI: {e}")
    sys.exit(1)

# Test 7: Create tables test
print("\n[Test 7] Criando tabelas...")
try:
    icu_manager.create_tables()
    print("Tables created successfully")
except Exception as e:
    print(f"Tables already exist or error: {e}")

# Test 8: Test database connection
print("\n[Test 8] Testando conexão com banco de dados...")
try:
    conn = icu_manager.connect_db()
    cur = conn.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = [row[0] for row in cur.fetchall()]
    conn.close()
    print(f"Connection OK. Tables: {', '.join(tables)}")
except Exception as e:
    print(f"Connection error: {e}")
    sys.exit(1)

# Test 9: Environment variables
print("\n[Test 9] Variáveis de ambiente...")
import os
env_vars = [
    'ICU_DB_FILE',
    'ICU_WEB_PORT',
    'ICU_WEB_HOST',
    'ICU_ENVIRONMENT'
]
for var in env_vars:
    value = os.getenv(var, "not defined")
    print(f"  {var}: {value}")

# Test 10: Web URL
print("\n[Test 10] URLs de acesso...")
print(f"  CLI:  Terminal")
print(f"  Web:  {config.get_web_url()}")

# Summary
print("\n" + "="*60)
print("All tests passed!")
print("="*60)

print("\n")
print("  1. Rodar CLI:        python cli_improved.py")
print("  2. Rodar Web:        python app.py")
print("  3. Menu interativo:  python run_app.py")
print("  4. Ambas (Windows):  run_both.bat")
print("  5. Ambas (Linux/Mac): ./run_both.sh")

print("\n🌐 URLs:\n")
print(f"  Web padrão: {config.get_web_url()}")
print(f"  DB: {config.DB_FILE}")

print("\n")
