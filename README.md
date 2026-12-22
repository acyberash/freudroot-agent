<div align="center">

# 🤖 Freud Root Agent.

<p>
<img alt="IA Agente" src="https://img.shields.io/badge/AGENTE%20IA-6D4AFF?style=for-the-badge">
<img alt="Neurociência" src="https://img.shields.io/badge/NEUROCI%C3%8ANCIA-0EA5E9?style=for-the-badge">
<img alt="Cibersegurança" src="https://img.shields.io/badge/CIBERSEGURAN%C3%87A-14B8A6?style=for-the-badge">
<img alt="Psicanálise" src="https://img.shields.io/badge/PSICAN%C3%81LISE-C026D3?style=for-the-badge">
</p>

</div>

---

O Freud Root Agent foi desenvolvido para estudantes de Cibersegurança. Ele ensina conceitos, técnicas, boas práticas de segurança digital sem deixar em segundo plano o principal fator de tudo, pessoas.

O projeto nasceu de um trabalho prático educacional com o intuito de ir um pouco além da tecnologia. Mais do que técnicas e ferramentas (que são essenciais) o Agent incentiva o estudante a olhar por outra perspectiva: o fator humano na segurança digital. Conscientização, clima organizacional, cansaço mental e a relação das pessoas com os principais ativos das empresas, detalhes de grande importância, mas que muitas vezes não merecem devida atenção e investimentos.

## Por que "Freud Root"
O primeiro nome faz referência a Sigmund Freud, o pai da Psicanálise. Já sua composição é um tipo de usuário, Root ou Super-Usuário, que é a conta com permissão máxima em alguns sistemas operacionais.

Ele **não** prevê comportamento como um oráculo nem faz diagnóstico psicológico! Ele apenas ensina a olhar para as condições que produzem erro
humano.

## Para estudantes
- Explica conceitos de segurança, vulnerabilidades, ameaças, riscos e severidade;
- Ensina análise defensiva: como profissionais investigam configuração, versão, log, exposição e processo;
- Ajuda a reconhecer padrões em mensagens de phishing reais, agrupando os gatilhos
  (autoridade, urgência, medo, curiosidade, ganho, coerção de MFA);
- Ajuda o aprendiz a criar a **sua própria** mensagem de phishing simulada. Depois utiliza a própria criação para: mostrar os gatilhos usados e a checklist de detecção.

## Exemplo prático
### Prompt
<p align="center">
  <img src="tests/Prompt Estudante.png" alt="Prompt Estudante" width="700">
</p>

### Resposta
<p align="center">
  <img src="tests/Resposta Estudante.png" alt="Resposta Estudante" width="700">
</p>

## Para organizações
- Orienta como levantar sinais referentes a satisfação, conscientização e desgaste dos colaboradores;
- Sugere controles precavidos em vez de reativos — processo simples, caminho seguro mais fácil, reporte sem punição, ajuste de carga;
- Trata o humano como camada de defesa, não como "elo fraco".

## Exemplo prático
### Prompt
<p align="center">
  <img src="tests/Prompt Corporativo.png" alt="Prompt Corporativo" width="700">
</p>

### Resposta
<p align="center">
  <img src="tests/Resposta Corporativo.png" alt="Resposta Corporativo" width="700">
</p>

## 🗂️ Estrutura do repositório

```
Freud-Root-Agent/

├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe.
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```
