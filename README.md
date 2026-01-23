# Hackathon CGDF – Acesso à Informação (Detecção de Dados Pessoais)

**Linguagem:** Python 3.9+

Solução para identificar automaticamente pedidos de acesso à informação marcados como públicos que contenham dados pessoais
(ex.: CPF, e-mail, telefone, RG), apoiando a triagem e prevenindo divulgação indevida.

---

## Como executar

### 1) Criar ambiente e instalar dependências
```bash
python -m venv .venv
# Windows (PowerShell): .\.venv\Scripts\Activate.ps1
# Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
