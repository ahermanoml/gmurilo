# Resumo da gravação — "Minha gravação 20" (50,9 min)

Conversa em português (aparentemente entre familiares: quem fala é médico, "Antônio"; o interlocutor é "Murilo"). O objetivo declarado: entregar "o mapa" — convencer o interlocutor da magnitude da IA atual e sugerir que ele comece a usá-la (baixar o Claude e conversar).

## Conceitos discutidos

1. **Crescimento exponencial** (~11–13 min) — lenda do tabuleiro de xadrez (grãos de trigo dobrando por casa); analogia com quem avisou da COVID em janeiro de 2020 e foi chamado de louco; "as pessoas não conseguem conceitualizar o exponencial".

2. **Linha do tempo dos modelos** (~10–14 min) — ChatGPT no fim de 2022 (criou a página APMED de artigos médicos); Claude Opus 4.5 em novembro de 2025 como salto de capacidade; modelos seguintes (4.6, 4.7); o modelo "Mythos/Fábulo" (Fable) como ápice, com narrativa de restrições de segurança e governo (parte é opinião/boato do falante, não fato).

3. **"A palavra manifesta"** (~14–18 min) — programar descrevendo em linguagem natural. Apps que ele criou sem saber programar:
   - buscador de medicamentos + farmácias abertas com envio ao WhatsApp;
   - mapa de casas para alugar sobre o Google Maps (com rota de visitas);
   - **"Médico no Interior"**: IA que lê editais/diários oficiais e agrega vagas médicas de cidades pequenas (ex.: Matias Cardoso e Couto de Magalhães de Minas, MG).

4. **IA na medicina** (~18–23 min) — caso real do avô internado: usou o modelo para revisar exames e sugerir conduta (ecodopplercardiograma, edema de membros inferiores, cardiopatia prévia) e escreveu carta à médica; tese de que o modelo atual já é "melhor que um bom médico" e o próximo "melhor que todos juntos".

5. **IA no direito** — o tio advogado: cliente → IA do advogado monta a peça e a jurisprudência → IA do juiz analisa; humanos viram revisores.

6. **Medicina 2030/2036 — agentes** (~23–27 min) — cenário do "Jarvis/Alexa": dor periumbilical que migra para fossa ilíaca direita (sinal de alarme de apendicite); o agente da casa aciona o agente do amigo mais próximo, a ambulância e o hospital (remaneja centro cirúrgico) — agente conversando com agente.

7. **Escola do futuro** (~27–33 min) — tutor pessoal que conhece o aluno (séries que assiste, onde trava), mantém o desafio no "limite das ondas de aprendizagem" (zona de desenvolvimento proximal), usa exemplos da vida do aluno (eletrostática via cena de série); cita Andrej Karpathy: aprender ficará tão eficiente que será feito por prazer, como academia.

8. **Cenários futuros** (~40–48 min) — o modelo escreve a "vida da Rita" (caixa de supermercado) em 2036: abundância barata, renda básica, fim do trabalho braçal, e o risco do "vazio" (falta de propósito como nova escassez). O falante enumera três cenários: abundância ("mundo da Rita"), guerra, ou concentração de poder das elites — e mistura projeções com convicções espirituais/conspiratórias pessoais (bunkers, Epstein, Newton), que são opinião dele, não fato.

## Arquivos gerados

| Arquivo | O quê |
|---|---|
| `output/transcricao.txt` / `.srt` | transcrição completa com timestamps / legendas |
| `output/forma_de_onda.png`, `espectrograma.png`, `energia_rms.png` | análise do áudio (~70% de fala) |
| `scripts/transcrever.py`, `analise_audio.py`, `topicos.py` | pipeline reutilizável de processamento |
| `demos/index.html` | hub das demos + linha do tempo |
| `demos/exponencial.html` | tabuleiro de xadrez interativo + gráfico linear vs. exponencial |
| `demos/palavra-manifesta.html` | descrição em português → app (farmácias, casas, plantões) |
| `demos/vagas-medicas.html` | "Médico no Interior" com filtros e alertas (dados simulados) |
| `demos/medicina-2030.html` | simulação do cenário da apendicite com agentes se acionando |
| `demos/escola-futuro.html` | tutor adaptativo de eletrostática (zona de aprendizagem) |
