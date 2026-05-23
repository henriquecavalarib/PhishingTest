# Phishing Test Simulation

Este projeto é uma ferramenta de simulação de phishing para fins educacionais e testes de conscientização de segurança. Ele consiste em uma API para coletar dados e um script Python para enviar e-mails formatados em HTML.

## Pré-requisitos

Antes de começar, você precisará ter instalado em sua máquina:
- [Python 3.8+](https://www.python.org/)
- Pip (Gerenciador de pacotes do Python)

## Instalação

1. **Clone o repositório ou baixe os arquivos.**

2. **Instale as dependências necessárias:**
   ```bash
   pip install fastapi uvicorn python-dotenv
   ```

3. **Configuração de Variáveis de Ambiente:**
   Crie um arquivo chamado `.env` na raiz do projeto e adicione sua senha de aplicativo (especialmente se estiver usando Gmail):
   ```env
   Password=sua_senha_de_aplicativo_aqui
   ```

4. **Templates HTML:**
   Certifique-se de que os arquivos `Laboral.html`, `ReuniaoRH.html` e `Promocao.html` existam na mesma pasta do script `mail-test.py`.

## Como Executar

O sistema funciona em duas partes: o servidor que recebe os dados e o script que envia o phishing.

### 1. Iniciar a API (Servidor de Coleta)

A API é responsável por receber os dados inseridos pelas "vítimas" nos formulários HTML.

```bash
uvicorn API:app --reload
```
A API estará disponível em `http://127.0.0.1:8000`. 
*Nota: O script de frontend deve estar configurado para enviar dados para esta URL.*

### 2. Executar o Script de E-mail

Este script enviará o e-mail de phishing simulado.

```bash
python mail-test.py
```

Durante a execução, o script solicitará:
1. O e-mail do destinatário.
2. O assunto do e-mail.
3. A escolha de um dos modelos HTML pré-definidos.

## Visualizando Resultados

Após o envio, se alguém interagir com o seu formulário e enviar os dados, você poderá visualizar o que foi coletado acessando:

- **Endpoint de resultados:** `http://127.0.0.1:8000/api/resultados`

## Aviso Legal

Este código é fornecido estritamente para fins educacionais e de teste de penetração autorizado. **Nunca** utilize estas ferramentas para atividades maliciosas ou sem o consentimento explícito dos envolvidos. O uso indevido pode ter consequências legais.

## Estrutura do Projeto

- `API.py`: Servidor FastAPI para recebimento e armazenamento de dados em memória.
- `mail-test.py`: Script para automação do envio de e-mails via SMTP.
- `.env`: Arquivo de configuração de credenciais (não deve ser compartilhado).
- `*.html`: Templates de e-mail utilizados na simulação.