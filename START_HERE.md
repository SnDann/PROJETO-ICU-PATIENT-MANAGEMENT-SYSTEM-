# ICU Patient Management System - Versão 2.0

## Descrição Geral

Sistema de gerenciamento de pacientes em Unidade de Terapia Intensiva implementado em Python com arquitetura modular. O sistema fornece duas interfaces de acesso complementares:

- Interface de linha de comando (CLI) com formatação avançada via Rich
- Interface web responsiva implementada com Flask
- Configuração centralizada através de arquivo de configuração unificado
- Compartilhamento de banco de dados entre interfaces
- Suporte para múltiplas portas e ambientes de execução

## Iniciação Rápida

### Opção 1: Interface Interativa (Recomendado)

```bash
python run_app.py
```

Apresenta um menu interativo permitindo escolher qual(is) interface(s) executar.

### Opção 2: CLI e Web em Terminais Separados

```bash
# Terminal 1
python cli_improved.py

# Terminal 2
python app.py
```

Acesso web: http://127.0.0.1:5000

### Opção 3: Múltiplas Instâncias de Web com Portas Diferentes

```bash
# Terminal 1
python app.py

# Terminal 2
set ICU_WEB_PORT=8080 && python app.py
```

Ambas as instâncias compartilham o mesmo banco de dados SQLite.

### Opção 4: Execução Automática (Windows)

```bash
run_both.bat
```

### Opção 5: Execução Automática (Linux/macOS)

```bash
chmod +x run_both.sh && ./run_both.sh
```

## Documentação Técnica

| Documento | Escopo |
|-----------|--------|
| CONFIG_GUIDE.md | Referência técnica completa de configuração |
| GUIA_INTERFACES.md | Comparação técnica entre CLI e Web |
| IMPLEMENTATION_COMPLETE.md | Especificações de implementação |

## Características Funcionais

### Interface de Linha de Comando (CLI)

- Tabelas formatadas com biblioteca Rich para legibilidade
- Prompts interativos para entrada de dados com validação
- Código de cores para indicadores de status: normal (verde), crítico (vermelho)
- Visualização de histórico de atividades e logs
- Navegação por menu numerado

### Interface Web

- Dashboard com métricas agregadas em tempo real
- Design responsivo para múltiplos tamanhos de tela
- Tabelas HTML com formatação consistente
- Visualização destacada de alertas críticos
- Endpoints REST em JSON para integração

### Configuração Centralizada

- Arquivo config.py como única fonte de verdade para todos os parâmetros
- Suporte para variáveis de ambiente via arquivo .env
- Múltiplos perfis de ambiente: desenvolvimento, produção, testes
- Ativação/desativação de funcionalidades via feature flags
- Validação de valores com defaults seguros

## Cenários de Uso

### Cenário 1: Desenvolvimento Local

CLI e web compartilham banco de dados na mesma máquina:

```bash
# Terminal 1
python cli_improved.py

# Terminal 2
python app.py
```

### Cenário 2: Múltiplas Instâncias de Web

Duas instâncias web acessando o mesmo banco de dados:

```bash
# Terminal 1
python app.py              # Porta 5000

# Terminal 2
set ICU_WEB_PORT=8080 && python app.py  # Porta 8080
```

### Cenário 3: Ambiente de Produção

```bash
set ICU_ENVIRONMENT=production
set ICU_WEB_HOST=0.0.0.0
set ICU_WEB_PORT=80
python app.py
```

## Parâmetros de Configuração

Os parâmetros de configuração podem ser definidos via variáveis de ambiente ou arquivo .env.

### Banco de Dados

| Parâmetro | Padrão | Descrição |
|-----------|--------|-----------|
| ICU_DB_FILE | icu_patients.db | Caminho do arquivo de banco de dados SQLite |
| ICU_DB_TIMEOUT | 5 | Timeout de conexão em segundos |
| ICU_DB_FOREIGN_KEYS | True | Ativar validação de chaves estrangeiras |

### Servidor Web

| Parâmetro | Padrão | Descrição |
|-----------|--------|-----------|
| ICU_WEB_HOST | 127.0.0.1 | Host de vinculação (127.0.0.1 ou 0.0.0.0) |
| ICU_WEB_PORT | 5000 | Porta de escuta |
| ICU_WEB_DEBUG | True | Modo debug (False em produção) |
| ICU_WEB_THREADED | True | Permitir requisições concorrentes |

### Aplicação

| Parâmetro | Padrão | Descrição |
|-----------|--------|-----------|
| ICU_ENVIRONMENT | development | Ambiente de execução (development, production, testing) |
| ICU_SECRET_KEY | (valor padrão) | Chave secreta Flask para sessões |
| ICU_LOG_LEVEL | INFO | Nível de logging (DEBUG, INFO, WARNING, ERROR) |

### Alertas

| Parâmetro | Padrão | Descrição |
|-----------|--------|-----------|
| ICU_ALERT_O2_CRITICAL | 80 | Limiar crítico de saturação de oxigênio (%) |
| ICU_ALERT_O2_WARNING | 90 | Limiar de aviso de saturação de oxigênio (%) |
| ICU_ALERT_HR_CRITICAL | 140 | Limiar crítico de frequência cardíaca (bpm) |
| ICU_ALERT_HR_WARNING | 120 | Limiar de aviso de frequência cardíaca (bpm) |

Para consultar todas as configurações disponíveis, consulte o arquivo .env.example.

## Estrutura de Arquivos

```
projeto/
├── config.py                    Configuração centralizada
├── .env.example                 Variáveis de ambiente exemplo
├── run_app.py                   Interface interativa de execução
├── run_both.bat                 Script de execução automática (Windows)
├── run_both.sh                  Script de execução automática (Linux/macOS)
├── test_config.py               Testes de configuração
│
├── icu_manager.py               Lógica de negócio (atualizado)
├── app.py                       Aplicação Flask (atualizado)
├── cli_improved.py              Interface CLI (atualizado)
│
├── CONFIG_GUIDE.md              Guia técnico de configuração
├── GUIA_INTERFACES.md           Documentação de interfaces
├── IMPLEMENTATION_COMPLETE.md   Especificações técnicas
├── START_HERE.md                Este arquivo
│
├── templates/                   Templates HTML Jinja2
├── static/
│   ├── css/style.css           Estilos CSS
│   └── js/main.js              JavaScript
├── tests/
│   └── test_icu_manager.py      Testes unitários
├── criar-tabela.sql            Schema do banco de dados
└── requirements.txt            Dependências Python
```

## Validação da Instalação

Para verificar se a configuração está correta:

```bash
python test_config.py
```

Este script executará 8 testes de verificação:
- Importação do módulo config
- Formatação da configuração em JSON
- Verificação da existência do banco de dados
- Importação do módulo icu_manager
- Importação da aplicação Flask
- Importação da interface CLI
- Criação de tabelas
- Validação de conexão com banco de dados

Todos os testes devem passar com status confirmado.

## Fluxo de Dados

```
Interface CLI ou Web
    |
    v
icu_manager.py (camada de lógica de negócio)
    |
    v
config.py (parâmetros de configuração)
    |
    v
icu_patients.db (banco de dados SQLite)
    |
    v
Sincronização automática entre interfaces
```

Alterações realizadas em qualquer interface são imediatamente visíveis na outra, pois compartilham o mesmo banco de dados.

## Exemplos de Uso

### Executar CLI

```bash
python cli_improved.py
```

Apresenta um menu com as seguintes operações:
- Adicionar paciente
- Registrar sinais vitais
- Adicionar medicação
- Listar pacientes
- Ver sinais vitais de um paciente
- Ver alertas críticos
- Ver histórico de atividades

### Executar Web

```bash
python app.py
```

Acesse via navegador: http://127.0.0.1:5000

Funcionalidades disponíveis:
- Dashboard com métricas
- Gerenciamento de pacientes
- Registro de sinais vitais
- Histórico de medicações
- Visualização de alertas
- Auditoria de atividades

### Execução Interativa

```bash
python run_app.py
```

Oferece menu com 6 opções de execução diferentes.

### Customizar Porta Web

```bash
set ICU_WEB_PORT=8080 && python app.py
```

Acesse via navegador: http://127.0.0.1:8080

## Requisitos de Segurança

- Validação de entrada em todos os campos
- Ativação de chaves estrangeiras no SQLite
- Configuração de chave secreta Flask personalizável
- Timeouts de conexão com banco de dados
- Tratamento robusto de exceções
- Logging de auditoria para todas as operações

## Plataformas Suportadas

| Plataforma | CLI | Web |
|-----------|-----|-----|
| Windows | Suportado | Suportado |
| Linux | Suportado | Suportado |
| macOS | Suportado | Suportado |
| Mobile | Não aplicável | Suportado (responsivo) |

## Sincronização de Dados

Os dados são compartilhados entre CLI e Web através de um banco de dados SQLite centralizado. Operações executadas em uma interface são imediatamente visíveis na outra:

- Adição de pacientes
- Registro de sinais vitais
- Registro de medicações
- Histórico de atividades
- Detecção de alertas críticos

## Orientações de Uso

1. Uso do menu interativo

```bash
python run_app.py
```

O menu oferece as opções mais simples para execução.

2. Configuração do arquivo .env

```bash
cp .env.example .env
```

Edite os valores conforme necessário para o seu ambiente.

3. Validação de configuração

```bash
python test_config.py
```

Garante que todas as dependências estão instaladas corretamente.

4. Visualização da configuração atual

```bash
python config.py
```

Exibe a configuração em formato JSON.

5. Ambiente de produção

Defina ICU_ENVIRONMENT=production antes de executar.

## Resolução de Problemas

| Problema | Solução |
|----------|---------|
| Porta em uso | Modificar ICU_WEB_PORT: `set ICU_WEB_PORT=8080` |
| Banco de dados travado | Remover arquivo e recriar: `del icu_patients.db` |
| Erro de importação | Instalar dependências: `pip install -r requirements.txt` |
| Configuração não carregada | Verificar se .env está no diretório raiz |
| Conexão recusada | Verificar se porta está disponível |

## Dependências

Para instalar as dependências necessárias:

```bash
pip install -r requirements.txt
```

Dependências principais:
- Flask 2.3.2 ou superior: Framework web
- Rich 13.5.2 ou superior: Formatação de terminal
- Python 3.7 ou superior
- SQLite3 (incluído em Python)

## Performance

- Sem overhead de rede, banco de dados local
- Resposta imediata da interface CLI
- Carregamento web em menos de 100ms
- Suporte para múltiplas requisições simultâneas
- Sincronização automática entre interfaces sem latência

## Próximas Etapas

1. Instalar dependências

```bash
pip install -r requirements.txt
```

2. Validar instalação

```bash
python test_config.py
```

3. Escolher método de execução

```bash
python run_app.py
```

4. Acessar a aplicação

- CLI: Terminal
- Web: http://127.0.0.1:5000

## Documentação Adicional

Para informações técnicas detalhadas, consulte:
- CONFIG_GUIDE.md: Referência técnica completa
- GUIA_INTERFACES.md: Especificações de interfaces
- IMPLEMENTATION_COMPLETE.md: Detalhes de implementação

## Informações do Projeto

Sistema de gerenciamento de pacientes em Unidade de Terapia Intensiva.

Desenvolvido com:
- Python 3.7+
- Flask 2.3.2
- Rich 13.5.2
- SQLite3

Versão: 2.0
Data: 21 de Janeiro de 2026

---
