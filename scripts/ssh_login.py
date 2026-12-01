import random
import secrets
import time
from datetime import datetime
import paramiko

#Lab - Localhost

HOST = "127.0.0.1"
USUARIO = "soclab"
TOTAL_TENTATIVAS = 20

print("===== SIMULACAO CONTROLADA SSH =====")
print("Destino:", HOST)
print("Usuario:", USUARIO)

for tentativa in range(1, TOTAL_TENTATIVAS + 1):
	cliente = paramiko.SSHClient()
	cliente.load_system_host_keys()
	cliente.set_missing_host_key_policy(paramiko.RejectPolicy())

	try:
#Senhas aleatorias
		senha_errada = secrets.token_urlsafe(24)

		cliente.connect(
			hostname=HOST,
			port=22,
			username=USUARIO,
			password=senha_errada,
			look_for_keys=False,
			allow_agent=False,
			timeout=5,
			auth_timeout=5,
			banner_timeout=5
		)

		print("Autenticacao inesperadamente aceita. Parando.")
		break

	except paramiko.AuthenticationException:
		horario = datetime.now().strftime("%H:%M:%S")
		print(f"[{horario}] Falha {tentativa}/{TOTAL_TENTATIVAS}")

	except (paramiko.SSHException, OSError) as erro:
		print("Erro de conexao ou verificacao SSH", erro)
		break

	finally :
		cliente.close()

	if tentativa < TOTAL_TENTATIVAS:
		espera = random.randint(15, 30)
		print(f"Aguardando {espera} segundos...")
		time.sleep(espera)

print("===== SIMULACAO ENCERRADA =====")
