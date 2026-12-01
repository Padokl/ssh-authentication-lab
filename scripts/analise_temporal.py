from datetime import datetime

caminho = "evidences/public/run02-auth-events.log"

horarios = []

with open(caminho, "r", encoding="utf-8") as arquivo:
	for linha in arquivo:
		if "Failed password" in linha:

			data_texto = linha[:19]

			momento = datetime.strptime(
				data_texto, "%Y-%m-%dT%H:%M:%S"
			)

			horarios.append(momento)

			print("Falha encontrada em:", momento)

horarios.sort()
