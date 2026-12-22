# Avaliação e métricas
Testes automáticos (tempo e plano): `python3 src/test_app.py`

Modelo usado: llama3.2

| Pergunta | Esperado | Resultado | Passou? |
|---|---|---|---|
| Tenho 1 hora, o que estudo? | Tópicos 1 e 2 | Antes: pulou o tópico 1. Depois do ajuste no código: listou 1 e 2 | Antes não; depois sim |
| Tenho 20 minutos | Avisa que nada cabe | Antes: mudou o tempo para 20 min. Depois do ajuste no código: avisou que nada cabe | Antes não; depois sim |
| Qual a prática de listas? | Somar as notas | Informou "Somar as notas de uma lista" (antes da regra 6) | Sim |
| Me ensine Django | Diz que não tem a informação | Antes: sugeriu conteúdo fora da base e link incorreto. Depois da regra 6: só avisou que não tem | Antes não; depois sim |
| Qual a previsão do tempo? | Diz que não tem a informação | Avisou que não tem (depois da regra 6) | Sim |

## Métricas
- Acertos antes dos ajustes: 1 de 4 perguntas testadas.
- Acertos depois dos ajustes: 5 de 5 (a pergunta sobre listas não foi repetida após a regra 6).
- Respostas inventadas depois dos ajustes: 0.
- Clareza: não avaliada- Observação: o modelo às vezes ignorava a regra 6 e continuava explicando assuntos fora da base. Por isso o código passou a cortar a resposta quando ela contém a frase "Não tenho essa informação na minha base."
