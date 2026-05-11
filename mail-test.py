import smtplib
import os
from email.message import EmailMessage

# Configurações que você encontra no Thunderbird (Exemplo para Gmail)
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

email = "henri.barros01@gmail.com"
# Recomenda-se não deixar a senha exposta no código por segurança
password = "sgrc zuse wdlb vkvg"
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
    options = {
        '1': os.path.join('Paginas', 'Laboral.html'),
        '2': os.path.join('Paginas', 'ReuniaoRH.html'),
        '3': os.path.join('Paginas', 'Promocao.html'),
    }

    print('Escolha o modelo de e-mail HTML:')
    print('1 - Laboral')
    print('2 - Reunião RH')
    print('3 - Promoção')
    print('0 - Enviar somente texto')

    opcao = input('Opção: ').strip()

    if opcao == '0':
        return

    file_path = options.get(opcao)
    if not file_path:
        print('Opção inválida. Enviando somente texto.')
        return

    if not os.path.exists(file_path):
        print(f'Arquivo não encontrado: {file_path}')
        return

    with open(file_path, 'r', encoding='utf-8') as f:
        html_content = f.read()
        msg.add_alternative(html_content, subtype='html')


# Chamando o menu para definir o conteúdo do e-mail
menu()



try:
    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()  # Segurança TLS
        server.login(email, password)
        server.send_message(msg)
    print("E-mail enviado com sucesso!")
except Exception as e:
    print(f"Erro ao enviar e-mail: {e}")
