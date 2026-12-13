# Fundamentos de segurança da informação

Este arquivo apresenta conceitos básicos de segurança da informação e práticas defensivas para reduzir riscos. O objetivo é ajudar o estudante a reconhecer problemas e proteger sistemas, contas e dados.

## Vulnerabilidade

Uma **vulnerabilidade** é uma fraqueza em um sistema, aplicativo, dispositivo, processo ou configuração que pode ser explorada ou causar um problema de segurança.

Exemplos:
- um programa desatualizado que contém uma falha conhecida;
- uma senha fraca ou reutilizada;
- um serviço exposto à internet sem necessidade;
- uma configuração que permite acesso a dados para pessoas não autorizadas.

Uma vulnerabilidade não significa, por si só, que houve um ataque. Ela indica uma condição que precisa ser avaliada e, quando possível, corrigida ou mitigada.

## Ameaça

Uma **ameaça** é algo que pode causar dano a um sistema ou às informações. Pode ser uma pessoa mal-intencionada, um erro humano, uma falha técnica ou um evento físico, como incêndio ou queda de energia.

Exemplos incluem alguém tentando roubar credenciais, um funcionário enviando um arquivo ao destinatário errado, um defeito de hardware ou uma enchente que atinge um datacenter.

A ameaça pode existir sem conseguir causar impacto: isso depende, entre outros fatores, de haver vulnerabilidades e de as proteções serem suficientes.

## Risco

**Risco** é a possibilidade de uma ameaça aproveitar uma vulnerabilidade e causar impacto. Para avaliar um risco, considere principalmente:

- **Probabilidade:** quão provável é o evento acontecer;
- **Impacto:** quais seriam as consequências para pessoas, dados e operações.

Uma forma simples de priorizar é pensar em risco como **probabilidade × impacto**. Isso é uma referência para comparação, não uma medida exata universal. Um risco alto deve receber atenção antes de riscos com menor probabilidade ou impacto.

Exemplo: uma conta administrativa sem autenticação multifator pode ter maior risco se for acessível pela internet e der acesso a dados importantes.

## Tríade CID

A tríade **CID** reúne três objetivos da segurança da informação:

- **Confidencialidade:** somente pessoas e sistemas autorizados podem acessar a informação. Controle de acesso e criptografia ajudam a protegê-la.
- **Integridade:** a informação permanece correta e completa, e alterações são autorizadas e rastreáveis. Permissões, validações e registros de alterações contribuem para isso.
- **Disponibilidade:** pessoas autorizadas conseguem acessar sistemas e dados quando precisam. Redundância, manutenção e backups testados ajudam a manter ou recuperar o serviço.

Uma medida pode ajudar em mais de um objetivo. Por exemplo, backups protegidos ajudam na disponibilidade e também preservam a integridade dos dados recuperados.

## Boas práticas defensivas

- **Mantenha sistemas atualizados:** aplique atualizações de segurança em sistemas operacionais, aplicativos, bibliotecas e dispositivos.
- **Use autenticação forte:** crie senhas longas e únicas, use um gerenciador de senhas e ative autenticação multifator, especialmente em contas importantes.
- **Limite acessos:** conceda a cada pessoa apenas as permissões necessárias para sua tarefa e revise acessos regularmente.
- **Proteja os dados:** classifique informações sensíveis, compartilhe-as somente com quem precisa e use criptografia quando apropriado, inclusive em trânsito e em armazenamento.
- **Faça backups e teste a recuperação:** mantenha cópias protegidas, separadas dos sistemas principais, e verifique periodicamente se é possível restaurá-las.
- **Desconfie de solicitações inesperadas:** confirme por outro canal pedidos urgentes de senha, pagamento ou acesso. Evite abrir anexos e links suspeitos.
- **Reduza a exposição:** desative serviços e contas que não são necessários; configure redes, dispositivos e serviços para não expor mais do que o necessário.
- **Monitore e registre eventos:** mantenha registros relevantes, proteja-os contra alterações indevidas e investigue atividades incomuns.
- **Prepare-se para incidentes:** defina como comunicar, conter, investigar e recuperar-se de um incidente. Saiba quem deve ser avisado e como preservar evidências.
- **Desenvolva com segurança:** valide entradas, trate erros sem expor dados sensíveis, proteja segredos fora do código-fonte e revise dependências e permissões.

Nenhuma medida elimina todo o risco. Segurança é um processo contínuo: identificar o que precisa ser protegido, avaliar ameaças e vulnerabilidades, aplicar controles e revisar se eles continuam funcionando.
