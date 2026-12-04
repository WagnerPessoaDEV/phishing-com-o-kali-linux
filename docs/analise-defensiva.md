# Análise defensiva do cenário

## Ativo, ameaça e risco

O ativo representado é uma conta em um serviço fictício. A ameaça é uma mensagem que tenta induzir seu titular a compartilhar senha e código de verificação. O risco depende da exposição à mensagem, da decisão da pessoa e dos controles do serviço. Não foi medida uma probabilidade numérica neste laboratório.

Se segredos fossem expostos em um caso real, poderiam ocorrer acesso indevido a informações, alteração de dados ou perda de acesso à conta. São consequências hipotéticas; não foram observadas no projeto.

## O que a mensagem tenta provocar

| Elemento do exemplo | Efeito pretendido | Resposta defensiva |
| --- | --- | --- |
| “Suspensa em 10 minutos” | Pressionar para agir sem verificar | Pausar e confirmar a situação por um canal conhecido |
| Nome “Central de Atendimento” | Transmitir autoridade | Conferir a identidade além do nome de exibição |
| Domínio inesperado | Desviar a pessoa do serviço conhecido | Abrir o aplicativo ou endereço oficial independentemente |
| Solicitação de senha e código | Obter segredos de autenticação | Não responder com credenciais ou códigos recebidos |

Nem toda mensagem legítima é perfeita e nem todo golpe contém erros visíveis. Os sinais orientam a investigação; não substituem a confirmação da origem.

## Defesa em camadas

Para o usuário, conferir solicitações em canais oficiais, usar senhas únicas e um gerenciador de senhas e habilitar autenticação multifator reduz a exposição. MFA não deve ser tratado como proteção absoluta contra phishing; os métodos diferem em resistência.

Para uma organização, filtros de mensagens, autenticação de e-mail, controles de acesso e orientação contínua complementam essa verificação. SPF, DKIM e DMARC ajudam no tratamento de falsificação de remetentes, mas não bloqueiam todo golpe nem provam a boa intenção de quem controla um domínio.

O MITRE relaciona treinamento de usuários, filtragem e autenticação de e-mail à mitigação de phishing. A CISA recomenda reconhecer e reportar mensagens suspeitas, usar senhas fortes, MFA e manter software atualizado. Consulte as fontes do README para o contexto dessas orientações.

## Se uma pessoa forneceu uma senha em um caso real

Use um dispositivo confiável e acesse o serviço oficial sem seguir o link suspeito. Altere a senha exposta, revise as sessões e os mecanismos de recuperação e siga o procedimento de suporte do serviço. Se a senha foi reutilizada, revise as outras contas afetadas. Em ambiente corporativo, reporte o ocorrido à equipe responsável e siga seu processo de resposta.

## Decisões de implementação

1. Marca fictícia e aviso educativo no cabeçalho para que a interface seja reconhecida como treinamento.
2. Endereços `.invalid` em texto, sem link de navegação ou redirecionamento.
3. Alternativas fechadas em vez de campos de credenciais ou texto livre.
4. Resposta do exercício mantida apenas na memória da aba, sem APIs, cookies ou armazenamento persistente.
5. Servidor em loopback com lista explícita de arquivos, sem leitura de diretórios arbitrários.
6. POST rejeitado, logs de requisição desativados e política do navegador bloqueando envio de formulários e conexões por scripts.

Essas decisões delimitam o laboratório, mas não transformam o servidor Python em um serviço apropriado para produção. Sua finalidade é servir os arquivos neste computador durante o estudo.

## O que não foi executado

Não houve uso do SEToolkit, clonagem de página de autenticação, coleta de credenciais, envio de mensagens a terceiros, teste contra o Facebook nem publicação de um serviço de rede. A demonstração não comprova a etapa operacional exigida no exercício original. Não foram simulados evasão de filtros, roubo de sessão ou contorno de MFA.
