print("==== Investigacao SSH ====")

caminho = "evidences/public/run02-auth-events.log"

falhas = 0
sucessos = 0
falhas_por_ip = {}
falhas_por_usuario_ip = {}

with open(caminho, "r", encoding="utf-8") as arquivo:
	for linha in arquivo:
		if "Failed password" in linha:
			falhas += 1

			partes = linha.split()

			usuario = partes[partes.index("for") + 1]

			ip = partes[partes.index("from") + 1]

			print("Falha identificada:", usuario, "| IP:", ip)

			if ip not in falhas_por_ip:
				falhas_por_ip[ip] = 0

			falhas_por_ip[ip] += 1

			chave = (usuario, ip)

			if chave not in falhas_por_usuario_ip:
				falhas_por_usuario_ip[chave] = 0

			falhas_por_usuario_ip[chave] += 1

		if "Accepted password" in linha:
			sucessos += 1

print("\n==== Falhas por usuario e IP ====")

for chave in falhas_por_usuario_ip:
	quantidade = falhas_por_usuario_ip[chave]

	print("Usuario:", chave[0])
	print("IP:", chave[1])
	print("Falhas:", quantidade)

	if quantidade >=5:
		print("ALERTA: Multiplas falhas para esta conta!")

	print("---------------------------")

for ip in falhas_por_ip:
	print("IP:", ip, "| Falhas:", falhas_por_ip[ip])

print("Total de falhas:", falhas)
print("Total de sucessos:", sucessos)

if falhas >= 3:
	print("ALERTA: Multiplas falhas de autenticacao!")
else:
	print("Nenhum alerta gerado.")
