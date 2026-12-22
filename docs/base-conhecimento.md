# Base de conhecimento
O assistente usa um único arquivo: `data/topicos.csv` (dados fictícios, com tempos estimados).

| Coluna | Para que serve |
|---|---|
| id | Número do tópico |
| topico | Nome do tópico de Python |
| minutos | Tempo estimado de estudo |
| prerequisito | id do tópico que precisa vir antes (vazio se não houver) |
| pratica | Exercício sugerido |

**Como é usada:** o código lê o CSV, calcula o plano de estudo respeitando tempo e pré-requisitos, e envia a base inteira à IA dentro do prompt.

**Limites:** são 7 tópicos de Python básico. Qualquer assunto fora deles não consta na base.
