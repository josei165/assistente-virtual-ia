# Documentação do agente
- **Problema:** iniciantes perdem tempo decidindo o que estudar.
- **Público:** quem está começando em Python.
- **Persona:** Guia, direto e encorajador.
- **Faz:** monta um plano conforme o tempo e os tópicos concluídos.
- **Não faz:** não inventa conteúdos nem responde fora da base.
- **Arquitetura:** pergunta com tempo → plano calculado em Python; demais perguntas → prompt com a base → modelo local (Ollama) → resposta.
- **Base:** `data/topicos.csv` (dados fictícios; tempos são estimativas ilustrativas).
- **Limitações:** o progresso se perde ao fechar; cada pergunta é independente; o modelo ainda pode errar.
- **Ajuste após os testes:** perguntas com tempo são respondidas pelo código; as demais, pela IA.