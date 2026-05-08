import smtplib
from email.message import EmailMessage

# Configurações que você encontra no Thunderbird (Exemplo para Gmail)
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

email = 
# Recomenda-se não deixar a senha exposta no código por segurança
password = 
receiveremail = input("Quem irá receber o email: ")

subject = input("Assunto: ")
body = input('Corpo do email: ')

# Criando a mensagem de forma estruturada
msg = EmailMessage()
msg['Subject'] = subject
msg['From'] = email
msg['To'] = receiveremail
msg.set_content(body)

def menu():
    print("Escolha qual formato deseja: ")
    print("1) Laboral")    
    print("2) Reunião com o RH")
    print("3) Promoção")    
try:
    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()  # Segurança TLS
        server.login(email, password)
        server.send_message(msg)
    print("E-mail enviado com sucesso!")
except Exception as e:
    print(f"Erro ao enviar e-mail: {e}")
