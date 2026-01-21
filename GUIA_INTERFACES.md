#  ICU Patient Management System - Guia de Execução

## Instalação de Dependências

Antes de executar qualquer interface, instale as dependências:

```bash
pip install -r requirements.txt
```

---

## 1️ Interface CLI Melhorada (Rich)

A interface CLI foi completamente redesenhada com **Rich** para uma melhor experiência visual.

### Executar:

```bash
python cli_improved.py
```

### Recursos:

 **Tabelas formatadas** com cores
-  Visualização elegante de pacientes
-  Gráficos de sinais vitais com destaque para valores críticos
-  Alertas em vermelho para condições críticas

 **Interface intuitiva**
- Menu colorido com opções numeradas
- Painéis informativos (Panel)
- Mensagens de sucesso/erro com ícones
- Confirmações de ação com Prompt

 **Funcionalidades**
- Adicionar pacientes
- Registrar sinais vitais
- Adicionar medicações
- Listar pacientes
- Ver sinais vitais de um paciente
- Ver alertas críticos
- Visualizar logs de atividade

---

## 2️ Interface Web (Flask)

Acesse a aplicação em seu navegador com uma interface completa e responsiva.

### Executar:

```bash
python app.py
```

Depois acesse: **http://127.0.0.1:5000**

### Recursos:

 **Dashboard Responsivo**
- Estatísticas em tempo real
- Alertas críticos destacados
- Histórico de atividades

 **Páginas Principais**
- **Dashboard** - Visão geral do sistema
- **Pacientes** - Lista de todos os pacientes
- **Paciente (Detalhes)** - Informações completas com sinais vitais e medicações
- **Adicionar Paciente** - Formulário para novos pacientes
- **Registrar Sinais Vitais** - Com valores de referência
- **Adicionar Medicação** - Com lista de medicações comuns
- **Alertas** - Alertas críticos com severidade
- **Logs** - Auditoria completa de todas as operações

 **Design**
- Tema moderno com gradientes
- Cores padronizadas (sucesso, perigo, aviso, info)
- Animações suaves
- 100% responsivo (mobile, tablet, desktop)
- Dark/Light friendly

**Tabelas Interativas**
- Formatação clara com cores
- Destaque de linhas críticas
- Ícones informativos
- Botões de ação rápida

 **API Endpoints** (para integração futura)
- `GET /api/patients` - Listar pacientes em JSON
- `GET /api/alerts` - Obter alertas críticos em JSON

---

## 3️ Comparação entre Interfaces

| Recurso | CLI | Web |
|---------|-----|-----|
| Visualização | Terminal colorido | Navegador |
| Tabelas | Rich tables | HTML tables |
| Responsividade | N/A | Sim |
| Mobile friendly | Não | Sim |
| Gráficos | Tabelas | Tabelas + Bootstrap |
| Histórico | Últimas 20 ações | Últimas 50 ações |
| API | Não | Sim |
| Setup | Simples | Simples |

---

##  Como Usar

### Fluxo Típico no CLI:

1. Abra o programa
2. Escolha `[1] Add Patient`
3. Preencha os dados (nome, idade, quarto)
4. Paciente criado! Anote o ID
5. Escolha `[5] View Patient Vitals` ou `[2] Add Vitals`
6. Registre os sinais vitais
7. Veja os dados com `[4] List Patients`

### Fluxo Típico na Web:

1. Acesse http://127.0.0.1:5000
2. Clique em "➕ Paciente"
3. Preencha o formulário
4. Clique em "Ver Detalhes"
5. Registre sinais vitais
6. Veja os dados em tabelas formatadas

---

##  Valores Críticos

O sistema gera alertas quando:
- **O₂ Saturation** < 90% 
- **Heart Rate** > 120 bpm 
- **O₂ Saturation** < 80% (CRÍTICO)
- **Heart Rate** > 140 bpm  (CRÍTICO)

---

##  Desenvolvimento

### Estrutura do Projeto:

```
.
├── icu_manager.py           # Core business logic
├── cli_improved.py          # CLI melhorada com Rich
├── app.py                   # Flask web application
├── criar-tabela.sql         # Database schema
├── run_validation.py        # Testes automatizados
├── requirements.txt         # Dependências Python
├── templates/               # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── patients.html
│   ├── patient_detail.html
│   ├── add_patient.html
│   ├── add_vitals.html
│   ├── add_medication.html
│   ├── alerts.html
│   ├── logs.html
│   ├── 404.html
│   └── 500.html
└── static/                  # Static files
    ├── css/
    │   └── style.css
    └── js/
        └── main.js
```

### Tecnologias Utilizadas:

**Backend:**
- Python 3.7+
- SQLite3 (incluído)
- Flask 2.3.2
- Rich 13.5.2

**Frontend:**
- HTML5
- CSS3 (responsivo)
- JavaScript vanilla
- Bootstrap-like grid system

---

##  Notas

-  Ambas as interfaces usam o mesmo banco de dados
-  Mudanças em uma interface aparecem instantaneamente na outra
-  Todos os dados são auditados com logs
-  Validação completa em ambas as interfaces
-  Sem dependências externas pesadas (apenas Flask + Rich)

---

##  Troubleshooting

**Erro: ModuleNotFoundError: No module named 'flask'**
```bash
pip install -r requirements.txt
```

**Erro: Port 5000 already in use**
```bash
# Altere a porta em app.py, linha 295:
app.run(debug=True, host='127.0.0.1', port=5001)
```

**Erro: Database locked**
- Feche todas as instâncias da aplicação
- Delete `icu_patients.db`
- Execute novamente

---

##  Suporte

Para mais informações ou contribuições, consulte o README.md principal.

**Criado em:** 21 de Janeiro de 2026
**Versão:** 2.0 (CLI + Web)
