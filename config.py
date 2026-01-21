#!/usr/bin/env python3
"""
ICU Patient Management System - Centralized Configuration
This module manages all configuration for CLI, Web, and Database
"""

import os
from pathlib import Path

# Get the project root directory
PROJECT_ROOT = Path(__file__).parent.resolve()


class Config:
    """Base configuration class"""
    
    # ==================== Database Configuration ====================
    DB_FILE = os.getenv('ICU_DB_FILE', str(PROJECT_ROOT / 'icu_patients.db'))
    DB_TIMEOUT = int(os.getenv('ICU_DB_TIMEOUT', '5'))
    DB_FOREIGN_KEYS = os.getenv('ICU_DB_FOREIGN_KEYS', 'True').lower() == 'true'
    
    # ==================== Web Server Configuration ====================
    WEB_HOST = os.getenv('ICU_WEB_HOST', '127.0.0.1')
    WEB_PORT = int(os.getenv('ICU_WEB_PORT', '5000'))
    WEB_DEBUG = os.getenv('ICU_WEB_DEBUG', 'True').lower() == 'true'
    WEB_THREADED = os.getenv('ICU_WEB_THREADED', 'True').lower() == 'true'
    
    # ==================== Application Configuration ====================
    SECRET_KEY = os.getenv('ICU_SECRET_KEY', 'icu-patient-management-secret-key-change-in-production')
    ENVIRONMENT = os.getenv('ICU_ENVIRONMENT', 'development')  # development, production, testing
    LOG_LEVEL = os.getenv('ICU_LOG_LEVEL', 'INFO')
    
    # ==================== CLI Configuration ====================
    CLI_THEME = os.getenv('ICU_CLI_THEME', 'default')  # default, dark, light
    CLI_AUTO_CLEAR = os.getenv('ICU_CLI_AUTO_CLEAR', 'False').lower() == 'true'
    
    # ==================== Alert Configuration ====================
    ALERT_O2_THRESHOLD_CRITICAL = int(os.getenv('ICU_ALERT_O2_CRITICAL', '80'))
    ALERT_O2_THRESHOLD_WARNING = int(os.getenv('ICU_ALERT_O2_WARNING', '90'))
    ALERT_HR_THRESHOLD_CRITICAL = int(os.getenv('ICU_ALERT_HR_CRITICAL', '140'))
    ALERT_HR_THRESHOLD_WARNING = int(os.getenv('ICU_ALERT_HR_WARNING', '120'))
    
    # ==================== Feature Flags ====================
    FEATURE_LOGS = os.getenv('ICU_FEATURE_LOGS', 'True').lower() == 'true'
    FEATURE_ALERTS = os.getenv('ICU_FEATURE_ALERTS', 'True').lower() == 'true'
    FEATURE_API = os.getenv('ICU_FEATURE_API', 'True').lower() == 'true'
    
    @classmethod
    def get_db_path(cls):
        """Get the database file path"""
        return cls.DB_FILE
    
    @classmethod
    def get_web_url(cls):
        """Get the web server URL"""
        protocol = 'https' if cls.ENVIRONMENT == 'production' else 'http'
        return f"{protocol}://{cls.WEB_HOST}:{cls.WEB_PORT}"
    
    @classmethod
    def is_production(cls):
        """Check if running in production environment"""
        return cls.ENVIRONMENT == 'production'
    
    @classmethod
    def is_development(cls):
        """Check if running in development environment"""
        return cls.ENVIRONMENT == 'development'
    
    @classmethod
    def to_dict(cls):
        """Convert configuration to dictionary"""
        return {
            'database': {
                'file': cls.DB_FILE,
                'timeout': cls.DB_TIMEOUT,
                'foreign_keys': cls.DB_FOREIGN_KEYS,
            },
            'web': {
                'host': cls.WEB_HOST,
                'port': cls.WEB_PORT,
                'debug': cls.WEB_DEBUG,
                'url': cls.get_web_url(),
            },
            'application': {
                'environment': cls.ENVIRONMENT,
                'log_level': cls.LOG_LEVEL,
            },
            'cli': {
                'theme': cls.CLI_THEME,
                'auto_clear': cls.CLI_AUTO_CLEAR,
            },
            'alerts': {
                'o2_critical': cls.ALERT_O2_THRESHOLD_CRITICAL,
                'o2_warning': cls.ALERT_O2_THRESHOLD_WARNING,
                'hr_critical': cls.ALERT_HR_THRESHOLD_CRITICAL,
                'hr_warning': cls.ALERT_HR_THRESHOLD_WARNING,
            },
            'features': {
                'logs': cls.FEATURE_LOGS,
                'alerts': cls.FEATURE_ALERTS,
                'api': cls.FEATURE_API,
            }
        }


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    WEB_DEBUG = True
    ENVIRONMENT = 'development'


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    WEB_DEBUG = False
    ENVIRONMENT = 'production'
    SECRET_KEY = os.getenv('ICU_SECRET_KEY', 'change-me-in-production')


class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    ENVIRONMENT = 'testing'
    DB_FILE = ':memory:'  # Use in-memory database for tests
    WEB_DEBUG = False


def get_config(environment=None):
    """Get configuration based on environment"""
    if environment is None:
        environment = os.getenv('ICU_ENVIRONMENT', 'development')
    
    config_map = {
        'development': DevelopmentConfig,
        'production': ProductionConfig,
        'testing': TestingConfig,
    }
    
    return config_map.get(environment, DevelopmentConfig)


# Default configuration instance
config = get_config()

if __name__ == '__main__':
    # Print current configuration
    import json
    print("Current Configuration:")
    print(json.dumps(config.to_dict(), indent=2))
