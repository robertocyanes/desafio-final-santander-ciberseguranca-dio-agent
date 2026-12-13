

Markdown
# 🔴 DIO Agent — Desafio Final Santander Cibersegurança

> Entrega final do **Bootcamp Santander Cibersegurança** em parceria com a [DIO](https://dio.me), adaptada a partir do fork do projeto DIO Agent.

Como Analista de Qualidade (QA / Dev QA), participei deste desafio no Bootcamp Santander Cibersegurança para aprofundar meu conhecimento em testes, camadas de proteção e análise defensiva. A proposta foi adaptar a estrutura do agente ao contexto do curso, configurar suas diretrizes e skills, organizar o repositório e validar o funcionamento na prática por meio de testes registrados em imagem.

---

## O que aprendi e o contexto do desafio

Durante o Bootcamp Santander Cibersegurança e a execução deste desafio, aprofundei pontos importantes para a minha atuação em qualidade de software:

- **Testes e camadas de proteção:** enxergar falhas, pontos de exposição e validações de segurança como parte do ciclo de qualidade de uma aplicação, indo além de cenários felizes.
- **Comportamento e validação do agente:** avaliar não apenas o texto final exibido, mas a coerência entre o comando enviado, o contexto carregado e a resposta entregue em cada teste.
- **Organização e rastreabilidade:** manter o repositório atualizado no Git e no GitHub, renomeado para o desafio, com estrutura clara e evidências reais da execução.

---

## Ferramentas utilizadas

- **Git, Git Bash e GitHub:** gerenciamento do fork, atualização do repositório remoto (`https://github.com/robertocyanes/desafio-final-santander-ciberseguranca-dio-agent.git`), correção de extensões de arquivo e envio das alterações para a branch `main`.
- **Harness e ambiente do projeto:** execução do agente a partir do `AGENTS.md`, da persona (`agent/persona.md`), da base de conhecimento (`agent/knowledge/security-basics.md`), das skills e do `app.py`.
- **Capturas de tela (`prints/`):** registro visual dos comandos enviados e das respostas obtidas durante os testes.

---

## Skills configuradas no projeto

As habilidades orientam como o agente atua e responde de acordo com o contexto solicitado:

| Skill | Função no projeto |
|-------|-------------------|
| Análise de vulnerabilidades (`skills/vulnerability-analysis/SKILL.md`) | Avalia cenários de risco, classifica severidade e orienta caminhos de correção defensiva em contextos autorizados |
| Explicar conceito | Explica fundamentos técnicos de forma clara e aplicável aos estudos |
| Pesquisa na web | Apoia consultas pontuais com referências externas quando o ambiente dispõe de busca |
| Revisão de portfólio | Ajuda a revisar clareza, organização e apresentação de repositórios no GitHub |

---

## Evidências dos testes realizados

Os dois testes executados com sucesso estão registrados na pasta `prints/` — o primeiro dividido entre o comando enviado e a resposta do agente, e o segundo reunindo comando e resposta na mesma execução:

### Teste 1 — Comando enviado
![Teste 1 - Comando](prints/teste1-comando.jpg)

### Teste 1 — Resposta do agente
![Teste 1 - Resposta](prints/teste1-resposta.jpg)

### Teste 2 — Comando e resposta
![Teste 2 - Comando e Resposta](prints/teste2-comando-resposta.jpg)

---

## Estrutura do repositório

```text
desafio-final-santander-ciberseguranca-dio-agent/
├── README.md                          Documentação do desafio e evidências dos testes
├── AGENTS.md                          Definição principal do agente (lida pelo harness)
├── CLAUDE.md                          Atalho de configuração para o Claude Code
├── app.py                             Script auxiliar do projeto
├── agent/
│   ├── persona.md                     Persona configurada para o desafio
│   └── knowledge/
│       └── security-basics.md         Base de conhecimento em fundamentos de segurança
├── skills/
│   └── vulnerability-analysis/        Skill de análise defensiva de vulnerabilidades
│       ├── README.md
│       └── SKILL.md
├── prints/                            Capturas de tela dos testes realizados
│   ├── teste1-comando.jpg
│   ├── teste1-resposta.jpg
│   └── teste2-comando-resposta.jpg
└── docs/
    ├── glossary.md                    Glossário de termos
    └── youcom-mcp.md                  Configuração de busca com You.com

Em constante evolução na área de tecnologia, com foco em qualidade de software, testes e análise de segurança para entregar aplicações cada vez mais confiáveis e resilientes. 🚀
