# SSH Authentication Investigation — SOC Lab

**SOC N1 | Blue Team | Linux Security | Log Analysis**

## Sobre o projeto

Este projeto apresenta uma investigação de eventos de autenticação SSH em um ambiente Linux controlado.

O objetivo foi simular tentativas de autenticação malsucedidas, coletar e analisar logs reais do OpenSSH, identificar padrões suspeitos e desenvolver um detector básico utilizando Python.

O laboratório foi realizado como exercício prático de investigação de segurança, com foco em competências relevantes para SOC N1 e Blue Team.

## Ambiente utilizado

| Componente                    |               Tecnologia |
|-------------------------------|--------------------------|
| Host                          |    MacBook Apple Silicon |
| Virtualização                  |               UTM (QEMU) |
| Sistema operacional           |      Ubuntu Server ARM64 |
| Serviço monitorado            |                  OpenSSH |
| Coleta de logs                |               journalctl |
| Análise automatizada          |                 Python 3 |
| Origem das conexões           |    127.0.0.1 (localhost) |

O servidor SSH foi configurado para aceitar conexões somente pelo endereço de loopback, mantendo os testes restritos à própria máquina virtual.

## Metodologia

O experimento foi desenvolvido nas seguintes etapas:

1. Configuração do Ubuntu Server e do serviço OpenSSH.
2. Criação de uma conta de laboratório denominada `soclab`.
3. Restrição da comunicação SSH ao localhost.
4. Execução de 20 tentativas automatizadas de autenticação SSH com senhas incorretas e intervalos variáveis de 15 a 30 segundos.
5. Realização de uma autenticação manual, incluindo uma tentativa malsucedida seguida de login bem-sucedido.
6. Coleta das evidências com `journalctl`.
7. Investigação dos eventos e avaliação de uma regra experimental de detecção.
8. Processamento dos logs utilizando scripts Python.

## Resultados da investigação

A análise dos eventos coletados em 30/11/2026 identificou:

| Indicador                     |                 Resultado|
|-------------------------------|--------------------------|            
| Autenticações malsucedidas    |                       21 |
| Autenticações bem-sucedidas   |                        1 |
| Usuário investigado           |                   soclab |
| IP de origem                  |                127.0.0.1 |
| Primeira falha                |             16:19:33 UTC |
| Última falha                  |             16:30:03 UTC |
| Login bem-sucedido            |             16:30:13 UTC |

Foram identificadas **13 falhas em 4 minutos e 38 segundos**, satisfazendo o critério experimental de cinco ou mais falhas dentro de uma janela de cinco minutos.

O último evento de falha e o login bem-sucedido compartilharam o mesmo processo SSH e a mesma porta de origem, indicando que ocorreram na mesma conexão.

O conjunto de registros contém 20 falhas compatíveis com as tentativas executadas pelo simulador automatizado e uma falha adicional produzida durante a autenticação manual. Após essa última falha, foi realizado um login bem-sucedido na mesma conexão SSH. Portanto, a autenticação correta não foi resultado da descoberta de uma senha pelo simulador.

## Detector em Python

Foi desenvolvido um protótipo de análise de logs com funcionalidades de:

- Leitura de arquivos de eventos SSH.
- Contagem de autenticações malsucedidas e bem-sucedidas.
- Extração de usuários e endereços IP.
- Agrupamento de falhas por IP e por combinação de usuário/IP.
- Geração de alertas baseados em limiares de ocorrências.

O detector realiza análise de arquivos previamente coletados e não implementa monitoramento em tempo real ou janelas temporais deslizantes.

A avaliação temporal foi realizada separadamente durante a investigação.

## Como executar o projeto

### Requisitos

- Python 3
- Ubuntu Server ou outro ambiente Linux para reproduzir a simulação SSH
- OpenSSH Server para gerar os eventos
- Biblioteca Paramiko para executar o simulador

### Executar a análise dos logs

O repositório inclui um arquivo de evidências coletadas durante o laboratório.

Na pasta raiz do projeto, execute:

```bash
python3 scripts/detector_ssh.py
```

**Resultado esperado:**

- 21 falhas de autenticação
- 1 autenticação bem-sucedida
- Identificação do usuário `soclab`
- Identificação do IP `127.0.0.1`
- Alerta por múltiplas falhas

Para extrair e organizar os horários das falhas:

```bash
python3 scripts/analise_temporal.py
```

### Reproduzir a simulação SSH

A simulação deve ser executada exclusivamente em um ambiente de laboratório autorizado, com o OpenSSH configurado para escutar em `127.0.0.1:22` e uma conta de teste chamada `soclab`.

No Ubuntu, instale a dependência:

```bash
sudo apt install python3-paramiko
```

Confirme que a chave pública do servidor SSH local está registrada e é confiável.

Execute:

```bash
python3 scripts/ssh_login.py
```

O script realiza até 20 tentativas controladas de autenticação com senhas incorretas e intervalos variáveis.

**Observação:** a execução do simulador gera novos eventos no servidor SSH, mas não altera automaticamente o arquivo de evidências incluído neste repositório. Para analisar uma nova execução, é necessário coletar os logs novamente.

### Limitações do detector

O detector trabalha com arquivos previamente coletados. Os alertas utilizam contagens de eventos, sem aplicar automaticamente uma janela temporal deslizante.

A avaliação de cinco ou mais falhas em cinco minutos foi realizada separadamente durante a investigação.

## Análise de segurança

O padrão observado pode estar associado à técnica:

**MITRE ATT&CK — T1110.001: Password Guessing**

A concentração de falhas seguida de autenticação bem-sucedida é um comportamento relevante para triagem em um SOC.

Entretanto, o cenário foi reproduzido intencionalmente em laboratório. Não houve evidência de ataque externo ou comprometimento malicioso.

## Evidências e documentação

- [Relatório técnico da investigação](report/investigation-report.md)
- [Eventos SSH coletados](evidences/public/run02-auth-events.log)
- [Detector Python](scripts/detector_ssh.py)
- [Simulador controlado](scripts/ssh_login.py)
- [Análise temporal](scripts/analise_temporal.py)

## Evidence Screenshots

### SSH Authentication Logs

![SSH Authentication Logs](evidences/public/ssh-authentication-events-log.png)

### Python Detection Output

![Python SSH Detector](evidences/public/detector-output.png)

### Full Investigation Evidence

O registro completo dos eventos de autenticação está disponível em:
[run02-auth-events.log](evidences/public/run02-auth-events.log).

## Limitações

O laboratório utiliza exclusivamente localhost e uma conta de teste.

Os scripts foram desenvolvidos para os formatos de eventos observados durante o experimento e não constituem uma solução pronta para produção.

A regra de detecção utiliza um limiar experimental, que exigiria validação e ajustes em um ambiente corporativo.

## Conclusão

Este projeto permitiu aplicar conhecimentos de administração Linux, monitoramento de autenticações, interpretação de logs, correlação temporal, análise de possíveis atividades suspeitas e automação básica com Python.

O resultado é uma investigação documentada e reproduzível de eventos SSH em ambiente controlado, com evidências técnicas e análise de suas limitações.

## Referências

- [MITRE ATT&CK — T1110.001](https://attack.mitre.org/techniques/T1110/001/)
- [OpenSSH](https://www.openssh.com/)
- [Ubuntu Server Documentation](https://documentation.ubuntu.com/server/)