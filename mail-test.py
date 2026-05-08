import smtplib
from email.message import EmailMessage

# Configurações que você encontra no Thunderbird (Exemplo para Gmail)
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

email = input("Seu email: ")
# Recomenda-se não deixar a senha exposta no código por segurança
password = input("Sua senha (ou App Password): ")
receiveremail = input("Quem irá receber o email: ")

subject = input("Assunto: ")
body = input('Corpo do email: ')

# Criando a mensagem de forma estruturada
msg = EmailMessage()
msg['Subject'] = subject
msg['From'] = email
msg['To'] = receiveremail
msg.set_content(body)

try:
    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()  # Segurança TLS
        server.login(email, password)
        server.send_message(msg)
    print("E-mail enviado com sucesso!")
except Exception as e:
    print(f"Erro ao enviar e-mail: {e}")
