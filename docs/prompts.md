# Prompts
O prompt completo está em `src/prompt.txt`. Principais regras: usar só a base e o plano, não alterar tempos, responder em português e dizer "Não tenho essa informação na minha base." quando o assunto não existir.

## Exemplos
| Pergunta | Resposta esperada |
|---|---|
| Tenho 1 hora, o que estudo? | Plano calculado pelo código: Variáveis e tipos e Condicionais |
| Qual a prática de listas? | Somar as notas de uma lista |
| Me ensine Django | Não tenho essa informação na minha base. |

## Casos-limite
- **Assunto fora da base:** a regra 6 manda só avisar que não tem a informação, sem links nem sugestões.
- **Pergunta com tempo:** respondida pelo código, porque a IA errava a conta nos testes (ver `docs/avaliacao.md`).
- **Tempo curto demais:** o código responde que nenhum tópico cabe.
