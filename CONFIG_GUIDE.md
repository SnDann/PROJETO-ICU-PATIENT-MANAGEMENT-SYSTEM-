# Configuração Centralizada - CLI e Web

Sistema de gerenciamento de configuração que permite executar as interfaces CLI e Web com configurações HTTP divergentes mantendo banco de dados compartilhado.

## Arquivos de Configuração

| Arquivo | Descrição |
|---------|-----------|
| `config.py` | Módulo centralizado com classes de configuração para ambientes diferentes |
| `.env` | Arquivo de variáveis de ambiente (opcional, sobrescreve padrões) |
| `.env.example` | Template de exemplo com documentação de todas as variáveis |
| `run_app.py` | Script Python interativo com 6 opções de execução |
| `run_both.bat` | Script automatizado para Windows |
| `run_both.sh` | Script automatizado para Linux e macOS |

## Métodos de Execução

### Método 1: Script Interativo run_app.py

Executa menu com 6 opções de configuração:

```bash
python run_app.py
```

Opções:
1. Executar apenas CLI (porta padrão do banco de dados)
2. Executar apenas Web (porta 5000)
3. Executar ambas em terminais separados (simultânea)
4. Executar ambas em sequência (cli depois web)
5. Executar Web em porta customizada
6. Sair do menu

Esse método recomenda-se para desenvolvimento local.

### Método 2: Execução Manual em Terminais Separados

#### Windows:

```bash
# Terminal 1 - Interface CLI
python cli_improved.py

# Terminal 2 - Interface Web (porta 5000)
python app.py

# Ou Web em porta customizada
set ICU_WEB_PORT=8080
python app.py
```

#### Linux e macOS:

```bash
# Terminal 1 - Interface CLI
python cli_improved.py

# Terminal 2 - Interface Web (porta 5000)
python app.py

# Ou Web em porta customizada
export ICU_WEB_PORT=8080
python app.py
```

### Método 3: Scripts de Automação

#### Windows:
```bash
run_both.bat
```

Executa ambas as interfaces em janelas separadas: CLI em um terminal e Web em outro.

#### Linux e macOS:
```bash
chmod +x run_both.sh
./run_both.sh
```

Executa ambas as interfaces em abas de terminal separadas (suporta GNOME Terminal, Konsole, iTerm).

---

## Configuração via Arquivo .env

### Preparação

1. Crie o arquivo `.env` a partir do template:
```bash
cp .env.example .env
```

2. Edite conforme necessário para seu ambiente

3. Variáveis de ambiente sobrescrevem valores padrões em config.py

### Exemplo de Arquivo .env

```ini
# Database
ICU_DB_FILE=icu_patients.db
ICU_DB_TIMEOUT=5
ICU_DB_FOREIGN_KEYS=True

# Web Server
ICU_WEB_HOST=127.0.0.1
ICU_WEB_PORT=5000
ICU_WEB_DEBUG=True
ICU_WEB_THREADED=True

# Application
ICU_ENVIRONMENT=development
ICU_SECRET_KEY=chave-secreta-aqui
ICU_LOG_LEVEL=INFO

# CLI
ICU_CLI_THEME=default
ICU_CLI_AUTO_CLEAR=False

# Alerts
ICU_ALERT_O2_CRITICAL=80
ICU_ALERT_O2_WARNING=90
ICU_ALERT_HR_CRITICAL=140
ICU_ALERT_HR_WARNING=120

# Features
FEATURE_LOGS=True
FEATURE_ALERTS=True
FEATURE_API=False
```

---

## Variáveis de Ambiente e Valores Padrão

| Categoria | Variável | Padrão | Descrição |
|-----------|----------|--------|-----------|
| Database | `ICU_DB_FILE` | `icu_patients.db` | Caminho absoluto ou relativo do arquivo banco |
| Database | `ICU_DB_TIMEOUT` | `5` | Timeout de conexão em segundos |
| Database | `ICU_DB_FOREIGN_KEYS` | `True` | Ativar constraints de integridade referencial |
| Web | `ICU_WEB_HOST` | `127.0.0.1` | Endereço IP de escuta (0.0.0.0 = todos) |
| Web | `ICU_WEB_PORT` | `5000` | Porta TCP para servidor Flask |
| Web | `ICU_WEB_DEBUG` | `True` | Habilitar modo debug e auto-reload |
| Web | `ICU_WEB_THREADED` | `True` | Suportar múltiplas requisições concorrentes |
| App | `ICU_ENVIRONMENT` | `development` | development, production ou testing |
| App | `ICU_SECRET_KEY` | `gerada` | Chave secreta para sessões Flask |
| App | `ICU_LOG_LEVEL` | `INFO` | DEBUG, INFO, WARNING, ERROR, CRITICAL |
| CLI | `ICU_CLI_THEME` | `default` | Tema Rich (default, monokai, dracula) |
| CLI | `ICU_CLI_AUTO_CLEAR` | `False` | Limpar tela após cada ação |
| Alertas | `ICU_ALERT_O2_CRITICAL` | `80` | SpO₂ crítico em % |
| Alertas | `ICU_ALERT_O2_WARNING` | `90` | SpO₂ limite de aviso em % |
| Alertas | `ICU_ALERT_HR_CRITICAL` | `140` | Frequência cardíaca crítica em bpm |
| Alertas | `ICU_ALERT_HR_WARNING` | `120` | Frequência cardíaca limite de aviso em bpm |
| Features | `FEATURE_LOGS` | `True` | Habilitar sistema de logging |
| Features | `FEATURE_ALERTS` | `True` | Habilitar sistema de alertas |
| Features | `FEATURE_API` | `False` | Habilitar endpoints API REST (futuro) |

---

## Cenários de Uso

### Cenário 1: Desenvolvimento Local (CLI + Web)

```bash
# Terminal 1 - Interface de linha de comando
python cli_improved.py

# Terminal 2 - Interface web (porta 5000 padrão)
python app.py
```

Características:
- CLI acessa banco de dados localmente
- Web servidor em http://127.0.0.1:5000
- Ambas interfaces usam arquivo icu_patients.db compartilhado
- Mudanças em uma interface aparecem na outra em tempo real

### Cenário 2: Múltiplas Instâncias Web em Portas Diferentes

```bash
# Terminal 1 - Web porta 5000
python app.py

# Terminal 2 - Web porta 8080
set ICU_WEB_PORT=8080
python app.py
```

Características:
- Primeira instância em http://127.0.0.1:5000
- Segunda instância em http://127.0.0.1:8080
- Ambas compartilham banco de dados icu_patients.db
- Alterações em uma são visíveis na outra

Uso: Desenvolvimento de múltiplas telas ou testes de concorrência.

### Cenário 3: Execução em Produção

```bash
# Criar arquivo .env com configurações de produção
cat > .env << EOF
ICU_ENVIRONMENT=production
ICU_WEB_DEBUG=False
ICU_WEB_HOST=0.0.0.0
ICU_SECRET_KEY=$(python -c "import secrets; print(secrets.token_hex(32))")
ICU_LOG_LEVEL=WARNING
EOF

# Executar com servidor WSGI (Gunicorn)
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

Características:
- Modo debug desativado
- Chave secreta gerada aleatoriamente
- Servidor web acessível em todas as interfaces (0.0.0.0)
- 4 worker processes para concorrência
- Logging em nível WARNING para reduzir verbosidade

### Cenário 4: Testes Automatizados

```bash
# Executar suite de testes com ambiente de teste
set ICU_ENVIRONMENT=testing
python -m pytest tests/
```

Características:
- Banco de dados em memória (não escreve em disco)
- Modo debug ativado para facilitar debugging
- Configurações específicas para testes carregadas de TestingConfig

---

## Arquitetura de Configuração

```
┌─────────────────────────────────────────────────┐
│          Ordem de Carregamento                  │
├─────────────────────────────────────────────────┤
│ 1. Valores padrão em config.py                  │
│    (DevelopmentConfig, ProductionConfig, etc.)  │
│                  │                              │
│                  ▼                              │
│ 2. Variáveis de ambiente do sistema (.env)      │
│    (sobrescrevem valores padrão)               │
│                  │                              │
│                  ▼                              │
│ 3. Configuração final em 'config'               │
│    (utilizada por app.py, cli.py, etc.)         │
└─────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────┐
│        Fluxo de Utilização                      │
├─────────────────────────────────────────────────┤
│                                                 │
│  config.py (centralizado)                       │
│      │                                          │
│      ├─ app.py (web)                            │
│      ├─ cli_improved.py (cli)                   │
│      └─ icu_manager.py (database)               │
│                                                 │
│  Todas as três usam: icu_patients.db            │
│                                                 │
└─────────────────────────────────────────────────┘
```

---

## Adicionando Novas Variáveis de Configuração

1. Declare em `config.py` na classe base Config:
```python
MY_NEW_VARIABLE = os.getenv('ICU_MY_NEW_VARIABLE', 'valor_padrao')
```

2. Registre em `.env.example` com documentação:
```
# Descrição da variável
ICU_MY_NEW_VARIABLE=valor_padrao
```

3. Use em suas aplicações:
```python
from config import config
valor = config.MY_NEW_VARIABLE
```

---

## Resolução de Problemas

| Problema | Causa | Solução |
|----------|-------|--------|
| Porta já em uso | Outra aplicação na mesma porta | Alterar `ICU_WEB_PORT` ou desativar aplicação conflitante |
| `.env` não lido | Arquivo em diretório incorreto | Colocar `.env` no mesmo diretório que `config.py` |
| Banco de dados bloqueado | Múltiplas conexões simultâneas | Fechar todas as instâncias e deletar `icu_patients.db` para resetar |
| Erro de importação config | config.py não no path | Adicionar diretório ao sys.path ou executar do diretório raiz |
| Variáveis vazias | .env mal formatado | Verificar sem espaços em torno do sinal de igualdade |

### Diagnostic: Verificar Configuração Ativa

```bash
# Exibir todas as variáveis carregadas em JSON
python -c "from config import config; import json; print(json.dumps(config.to_dict(), indent=2))"
```

---

## Exemplo Prático: CLI + Web em Portas Diferentes

```bash
# Passo 1: Criar arquivo de configuração (opcional)
cp .env.example .env

# Passo 2: Abrir primeiro terminal - Interface CLI
python cli_improved.py

# Passo 3: Abrir segundo terminal - Interface Web em porta 8080
set ICU_WEB_PORT=8080
python app.py

# Passo 4: Abrir navegador em http://127.0.0.1:8080

# Passo 5: Adicionar paciente em CLI
# - Observar paciente aparecer em Web

# Passo 6: Editar paciente em Web
# - Observar alteração aparecer em CLI

# Resultado: Ambas interfaces compartilham icu_patients.db
```

---

## Validação da Configuração

Elementos a verificar após setup:

- [ ] Arquivo `.env` existe (opcional, pode usar defaults)
- [ ] Variáveis de ambiente definidas corretamente se usando `.env`
- [ ] CLI executa sem erros de módulo
- [ ] Web inicia em porta configurada (padrão 5000)
- [ ] Ambas interfaces acessam mesmo banco de dados
- [ ] Alterações em interface A aparecem em interface B
- [ ] Arquivo `icu_patients.db` criado corretamente
- [ ] Comando de diagnostic executa sem erros
- [ ] Verificou as configurações com `config.to_dict()`

---

## Notas

- Alterações em `.env` requerem restart da aplicação
- O banco de dados é compartilhado entre CLI e Web
- Cada variável tem um valor padrão seguro
- Compatível com Docker (usando ENV vars)
- Suporta ambientes múltiplos (dev, prod, teste)

---

**Criado em:** 21 de Janeiro de 2026  
**Versão:** 2.0  
**Status:** Funcional
