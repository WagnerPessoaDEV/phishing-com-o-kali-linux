# Phishing com o Kali Linux — laboratório de conscientização

Projeto educativo de Wagner Pessoa sobre identificação de phishing, engenharia social e proteção de contas. A demonstração usa uma empresa fictícia, **Rede Aurora**, para analisar uma mensagem suspeita e praticar uma resposta defensiva.

## Relação com o desafio da DIO

O [desafio original](https://github.com/cassiano-dio/cibersecurity-desafio-phishing) propõe usar Kali Linux e SEToolkit para clonar uma página de login do Facebook e capturar senhas.

**Este projeto é uma adaptação defensiva:** não executa o SEToolkit, não clona o Facebook e não coleta credenciais. Por isso, não constitui evidência de execução da prática original com captura de senhas. O resultado demonstrado é um laboratório interativo de conscientização, acompanhado de análise técnica, medidas de defesa e testes HTTP locais.

O Kali Linux pode ser usado para executar este laboratório, mas não é um requisito. A validação registrada foi feita no Windows com Python. Não houve execução desta versão em Kali Linux.

## O que foi desenvolvido

- Uma página de treinamento claramente identificada, com marca e endereços fictícios.
- Uma mensagem de exemplo com quatro sinais: urgência, domínio inesperado, pedido de segredo e aparência de autoridade.
- Explicações que podem ser abertas individualmente e um exercício com feedback e reinício.
- Um servidor Python limitado ao endereço `127.0.0.1`, acessível neste computador.
- Um servidor sem armazenamento de respostas ou logs de requisições, com rejeição de POST e acesso restrito aos três arquivos da página.
- Documentação de ameaças, controles, decisões e limites da validação.

As alternativas do exercício são processadas apenas na memória da aba. Não há formulário de login, analytics, serviços externos, cookies ou armazenamento no navegador. A página não envia e-mails e não faz campanhas de abordagem de pessoas.

## Como executar

Requisito: Python 3.10 ou superior com biblioteca padrão. Nenhum pacote adicional é necessário.

No Windows, abra um terminal na pasta do projeto:

```powershell
cd "E:\Dio.me\Desafios\Phishing-com-o-Kali-Linux"
python server.py
```

No Kali Linux, a partir da pasta em que copiou o projeto:

```bash
python3 server.py
```

Acesse **http://127.0.0.1:8765** no mesmo computador. Para encerrar, use `Ctrl+C` no terminal. Se a porta estiver ocupada, execute `python server.py --port 8766` e abra a porta escolhida no navegador.

Se o servidor for executado dentro de uma máquina virtual, abra o navegador nessa própria máquina virtual. O servidor não é publicado na rede e não exige alterações no firewall nem na configuração de rede da VM.

## Como experimentar

1. Leia a mensagem fictícia da Rede Aurora.
2. Abra os quatro sinais de alerta e observe por que eles justificam uma verificação independente.
3. Escolha uma alternativa e clique em **Conferir resposta**.
4. Experimente as outras alternativas para comparar as explicações.
5. Use **Recomeçar** para limpar a seleção e fechar os detalhes.

O domínio `.invalid` é usado apenas como texto de exemplo e não pode ser aberto pela interface. Não existe uma página de autenticação por trás dele.

## Raciocínio técnico

Phishing explora confiança e tomada de decisão. A [técnica T1566 do MITRE ATT&CK](https://attack.mitre.org/techniques/T1566/) descreve o uso de mensagens de engenharia social para obter acesso. A associação neste projeto é conceitual: nenhuma mensagem foi enviada e nenhum acesso indevido foi realizado.

O cenário representa a tentativa de convencer alguém a revelar um segredo. A discussão de seus sinais e controles está em [docs/analise-defensiva.md](docs/analise-defensiva.md). A aparência visual, a ausência de erros de português ou a presença de HTTPS, isoladamente, não bastam para provar que uma solicitação é legítima.

## Arquivos

| Arquivo | Finalidade |
| --- | --- |
| [server.py](server.py) | Servidor HTTP local com rotas limitadas e sem recebimento de formulários |
| [site/index.html](site/index.html) | Cenário fictício, explicações e exercício |
| [site/styles.css](site/styles.css) | Interface responsiva, sem fontes ou imagens externas |
| [site/app.js](site/app.js) | Feedback e reinício do exercício na aba |
| [tests/test_server.py](tests/test_server.py) | Verificações de acesso, políticas HTTP e rejeição de envio |
| [docs/analise-defensiva.md](docs/analise-defensiva.md) | Ameaça, risco, prevenção e resposta |
| [docs/roteiro-capturas.md](docs/roteiro-capturas.md) | Roteiro de capturas manuais |
| [evidencias/validacao.txt](evidencias/validacao.txt) | Resultado dos testes efetivamente executados |
| [evidencias/navegador.md](evidencias/navegador.md) | Ações e resultados observados na interface |
| [images/README.md](images/README.md) | Estado das capturas e instruções de organização |

## Verificação

```text
python -m unittest discover -s tests -v
```

Os testes usam um servidor temporário em loopback e porta disponível. Verificam abertura da página, carregamento de CSS/JavaScript, rejeição de POST, bloqueio de arquivos fora da página, políticas do navegador e ausência de reflexão de parâmetros na resposta.

São testes funcionais locais; não constituem pentest nem auditoria completa de segurança. O resultado preservado está em [evidencias/validacao.txt](evidencias/validacao.txt). As capturas de tela só serão incluídas depois que forem feitas e conferidas.

Na execução registrada, os **seis testes passaram**. O [registro de verificação no navegador](evidencias/navegador.md) descreve a conferência das três alternativas, do caso sem seleção, da explicação de urgência e do reinício do exercício.

## Aprendizados

O estudo destaca a diferença entre reproduzir uma aparência visual e comprovar a identidade de um serviço. A defesa combina verificação por canais independentes, proteção da autenticação, filtros e orientação ao usuário. Uma única medida não elimina todos os riscos.

O laboratório mantém a investigação no nível de reconhecimento e prevenção, sem registrar senhas ou envolver usuários de serviços reais.

## Referências

- [Enunciado e referência do desafio da DIO](https://github.com/cassiano-dio/cibersecurity-desafio-phishing).
- [MITRE ATT&CK — Phishing, T1566](https://attack.mitre.org/techniques/T1566/).
- [CISA — quatro práticas de proteção online](https://www.cisa.gov/sites/default/files/2024-09/Secure-Our-World-4-Easy-Ways-Stay-Safe-Online-Tip-Sheet.pdf).
- [Python — biblioteca http.server](https://docs.python.org/3/library/http.server.html).
- [RFC 2606 — nomes de domínio reservados](https://www.rfc-editor.org/rfc/rfc2606.html).
