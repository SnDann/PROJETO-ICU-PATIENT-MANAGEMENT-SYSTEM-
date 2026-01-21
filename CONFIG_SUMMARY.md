# Resumo da Implementação de Configuração Centralizada

Documento de referência rápida para arquitetura de configuração do sistema ICU Patient Management.

## Arquivos Criados

| Arquivo | Tamanho | Descrição |
|---------|---------|-----------|
| `config.py` | 5.3 KB | Módulo centralizado com classes Config, DevelopmentConfig, ProductionConfig, TestingConfig |
| `.env.example` | 3.3 KB | Template com 25+ variáveis de ambiente documentadas |
| `run_app.py` | 4.1 KB | Script interativo com 6 opções de execução |
| `run_both.bat` | 1.4 KB | Automação para Windows (CLI + Web simultâneo) |
| `run_both.sh` | 2.8 KB | Automação para Linux/macOS (CLI + Web simultâneo) |

## Arquivos Modificados

| Arquivo | Mudanças |
|---------|----------|
| `icu_manager.py` | Importa config, usa config.DB_FILE com timeout e foreign_keys |
| `app.py` | Importa config, usa config.WEB_HOST, WEB_PORT, SECRET_KEY, WEB_DEBUG |
| `cli_improved.py` | Importa config, usa config.CLI_THEME e config.DB_FILE |

## Componentes de Configuração

### Banco de Dados
```python
DB_FILE = 'icu_patients.db'           # Arquivo SQLite
DB_TIMEOUT = 5                         # Timeout em segundos
DB_FOREIGN_KEYS = True                 # Constraints ativadas
```

### Servidor Web
```python
WEB_HOST = '127.0.0.1'                # Endereço de escuta
WEB_PORT = 5000                        # Porta TCP
WEB_DEBUG = True                       # Modo debug (dev apenas)
WEB_THREADED = True                    # Suporta concorrência
SECRET_KEY = 'valor-gerado'            # Chave para sessões
```

### Alertas
```python
ALERT_O2_CRITICAL = 80                 # SpO₂ crítico (%)
ALERT_O2_WARNING = 90                  # SpO₂ aviso (%)
ALERT_HR_CRITICAL = 140                # FC crítica (bpm)
ALERT_HR_WARNING = 120                 # FC aviso (bpm)
```

### Features
```python
FEATURE_LOGS = True                    # Sistema de logging
FEATURE_ALERTS = True                  # Sistema de alertas
FEATURE_API = False                    # API REST (futuro)
```

## Cenários de Uso
```

---

## 🎓 Exemplos Rápidos

### Rodar CLI
```bash
python cli_improved.py
```

### Rodar Web (porta 5000)
```bash
python app.py
```

### Rodar Web (porta 8080)
```bash
set ICU_WEB_PORT=8080 && python app.py
```

### Rodar Ambas (Menu)
```bash
python run_app.py
```

### Rodar Ambas (Windows automático)
```bash
run_both.bat
```

### Rodar Ambas (Linux/Mac automático)
```bash
chmod +x run_both.sh
./run_both.sh
```

---

## ⚙️ Configurações Principais

| Variável | Padrão | Descrição |
|----------|--------|-----------|
### Desenvolvimento: CLI + Web em Portas Diferentes

```bash
# Terminal 1 - CLI
python cli_improved.py

# Terminal 2 - Web (porta 8080)
set ICU_WEB_PORT=8080
python app.py
```

Características: Ambas interfaces acessam icu_patients.db. Mudanças em uma aparecem na outra.

### Múltiplas Instâncias Web

```bash
# Terminal 1 - Web (porta 5000)
python app.py

# Terminal 2 - Web (porta 8080)
set ICU_WEB_PORT=8080
python app.py
```

Características: Compartilham mesmo banco de dados. Alterações sincronizadas em tempo real.

### Execução Automatizada

```bash
# Windows
run_both.bat

# Linux/macOS
./run_both.sh
```

Características: Abre CLI e Web em terminais/abas separadas automaticamente.

### Menu Interativo (Recomendado)

```bash
python run_app.py
```

Oferece 6 opções para escolher método de execução.

---

## Ordem de Carregamento de Configuração

1. Valores padrão em classes de configuração (config.py)
2. Variáveis de ambiente do arquivo .env (sobrescreve padrão)
3. Variáveis de ambiente do sistema operacional (sobrescreve .env)

---

## Referência Rápida de Variáveis

| Categoria | Variável | Padrão | Descrição |
|-----------|----------|--------|-----------|
| Database | `ICU_DB_FILE` | icu_patients.db | Caminho banco de dados |
| Database | `ICU_DB_TIMEOUT` | 5 | Timeout conexão (seg) |
| Database | `ICU_DB_FOREIGN_KEYS` | True | Constraints ativadas |
| Web | `ICU_WEB_HOST` | 127.0.0.1 | Endereço de escuta |
| Web | `ICU_WEB_PORT` | 5000 | Porta TCP |
| Web | `ICU_WEB_DEBUG` | True | Modo debug |
| Web | `ICU_WEB_THREADED` | True | Requisições concorrentes |
| App | `ICU_ENVIRONMENT` | development | Ambiente (dev/prod/test) |
| App | `ICU_SECRET_KEY` | gerada | Chave secreta Flask |
| App | `ICU_LOG_LEVEL` | INFO | DEBUG/INFO/WARNING/ERROR |
| CLI | `ICU_CLI_THEME` | default | Tema Rich |
| CLI | `ICU_CLI_AUTO_CLEAR` | False | Limpar tela |
| Alertas | `ICU_ALERT_O2_CRITICAL` | 80 | SpO₂ crítico (%) |
| Alertas | `ICU_ALERT_O2_WARNING` | 90 | SpO₂ aviso (%) |
| Alertas | `ICU_ALERT_HR_CRITICAL` | 140 | FC crítica (bpm) |
| Alertas | `ICU_ALERT_HR_WARNING` | 120 | FC aviso (bpm) |
| Features | `FEATURE_LOGS` | True | Sistema logging |
| Features | `FEATURE_ALERTS` | True | Sistema alertas |
| Features | `FEATURE_API` | False | API REST (futuro) |

---

## Estrutura de Diretórios

```
projeto/
├── config.py                    # Novo: Configuração centralizada
├── .env                         # Novo: Variáveis ambiente (criar de .env.example)
├── .env.example                 # Novo: Template com documentação
├── run_app.py                   # Novo: Menu interativo
├── run_both.bat                 # Novo: Automação Windows
├── run_both.sh                  # Novo: Automação Linux/macOS
├── icu_manager.py               # Modificado: Usa config.DB_FILE
├── app.py                       # Modificado: Usa config.WEB_*
├── cli_improved.py              # Modificado: Usa config.CLI_*
├── CONFIG_GUIDE.md              # Guia detalhado
├── CONFIG_SUMMARY.md            # Este arquivo
└── ... outros arquivos
```

---

## Vantagens da Implementação

**Centralização**: Uma única fonte de verdade para todas configurações.

**Flexibilidade**: Suporta múltiplos ambientes (development, production, testing) e variáveis de ambiente.

**Compartilhamento de Dados**: CLI e Web acessam mesmo banco de dados (icu_patients.db), com sincronização automática.

**Múltiplas Portas**: Web pode rodar em portas diferentes simultaneamente (5000, 8080, etc.).

**Portabilidade**: Fácil mudar de máquina - arquivo .env carrega configurações.

**Pronto para Produção**: Suporta Gunicorn, múltiplos workers, modo debug desativado.

---

## Próximas Etapas

1. Executar `python run_app.py` para teste rápido
2. Copiar `.env.example` para `.env` se precisar customizar
3. Testar CLI + Web com `run_both.bat` ou `run_both.sh`
4. Verificar sincronização de dados entre interfaces
5. Consultar CONFIG_GUIDE.md para cenários avançados

---

## Informações Técnicas

**Versão**: 2.0  
**Data**: 21 de Janeiro de 2026  
**Status**: Implementado e testado  
**Python**: 3.7+  
**Dependências**: Flask 2.3.2, Rich 13.5.2, SQLite3  

Para mais detalhes técnicos, consulte [CONFIG_GUIDE.md](CONFIG_GUIDE.md)
