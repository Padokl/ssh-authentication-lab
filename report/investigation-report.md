# LAB-SSH-001 — SSH Authentication Investigation

**Tipo:** Relatório de investigação SOC / Blue Team  
**Data:** 30/11/2026  
**Ambiente:** Ubuntu Server ARM64 — UTM  
**Classificação:** Simulação controlada  
**Técnica relacionada:** MITRE ATT&CK T1110.001 — Password Guessing

## 1. Executive Summary

Foi realizada uma investigação de eventos de autenticação SSH gerados em ambiente Linux controlado.

A análise identificou 21 registros de autenticação malsucedida para a conta `soclab`, provenientes do endereço `127.0.0.1`, entre 16:19:33 e 16:30:03 UTC.

Também foi identificado um login bem-sucedido às 16:30:13 UTC.

Dentro do período analisado, 13 falhas ocorreram em um intervalo de 4 minutos e 38 segundos, satisfazendo o critério experimental de detecção de cinco ou mais falhas em cinco minutos.

## 2. Investigation Scope

**Host:** ssh-lab  
**Serviço:** OpenSSH  
**Usuário investigado:** soclab  
**Origem:** 127.0.0.1  
**Fonte de evidência:** systemd journal, exportado por journalctl

O serviço SSH foi configurado para aceitar conexões somente no endereço de loopback, mantendo as atividades de teste restritas à própria máquina virtual.

## 3. Timeline

| Horário UTC |                                                   Evento |
|-------------|----------------------------------------------------------|
| 16:19:33    |                                Primeira falha registrada |
| 16:24:11    |     13ª falha, ainda dentro de cinco minutos da primeira |
| 16:27:21    |                                     20ª falha registrada |
| 16:30:03    |                                       21ª e última falha |
| 16:30:13    |                                Autenticação bem-sucedida |

## 4. Evidence Analysis

Os registros demonstram tentativas repetidas de autenticação contra a mesma conta, a partir do mesmo endereço IP.

Foi identificada uma concentração de falhas suficiente para satisfazer o limiar experimental definido para o laboratório.

O último evento de falha e a autenticação bem-sucedida compartilham o processo `sshd[1119]` e a porta de origem `60730`, indicando que ocorreram na mesma conexão SSH.

O laboratório foi executado com um simulador configurado para realizar 20 tentativas de autenticação SSH com senhas incorretas e intervalos variáveis. Posteriormente, durante uma autenticação manual, foi digitada uma senha incorreta antes do acesso bem-sucedido. Dessa forma, o conjunto final apresenta 21 falhas de autenticação e um login bem-sucedido. A última falha e o sucesso ocorreram na mesma conexão SSH, conforme os identificadores registrados.

## 5. Detection Assessment

**Regra avaliada:** cinco ou mais falhas de autenticação para a mesma combinação de usuário e IP em uma janela de cinco minutos.

**Resultado:** critério atendido.

**Mapeamento:** MITRE ATT&CK T1110.001 — Password Guessing.

A sequência é compatível com um padrão que justificaria investigação em um SOC. Entretanto, os eventos foram gerados em ambiente controlado e não representam um ataque externo confirmado.

## 6. Recommendations

Em um ambiente corporativo, as medidas recomendadas para investigação e prevenção incluiriam:

- Correlacionar falhas e sucessos por usuário, IP e intervalo de tempo.
- Verificar a legitimidade das autenticações bem-sucedidas.
- Priorizar autenticação por chaves SSH e restringir o acesso por rede.
- Avaliar políticas de limitação de tentativas e mecanismos de proteção contra autenticações abusivas.
- Monitorar eventos posteriores ao login quando houver suspeita de comprometimento.

## 7. Limitations

A investigação foi conduzida em localhost, sem atividade de origem externa.

Os eventos não comprovam comprometimento de credenciais.

O protótipo Python desenvolvido anteriormente realiza contagens e agrupamentos básicos, mas não implementa ainda uma detecção temporal automatizada por janela deslizante.

O conjunto de dados reúne eventos de uma simulação automatizada e de uma autenticação manual. Essa distinção foi considerada na interpretação das evidências, evitando atribuir o login bem-sucedido ao simulador automatizado.

## 8. Conclusion

A investigação demonstrou uma sequência de autenticações malsucedidas seguida de um login bem-sucedido, com concentração temporal suficiente para atender ao critério experimental de alerta.

O laboratório permitiu exercitar coleta e interpretação de logs Linux, correlação de eventos, identificação de padrões suspeitos e documentação técnica de uma investigação SOC.

**Resultado final:** padrão detectável de autenticações suspeitas em simulação controlada, sem evidência de comprometimento malicioso real.
