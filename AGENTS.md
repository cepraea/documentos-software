# Instrucoes de Operacao — Base de Conhecimento de Historicos

Este repositorio e um cofre Obsidian dedicado exclusivamente a historicos conversacionais e conhecimento estruturado (separado de codigo de produto).

## 1. Regra de Consumo Minimo (Contexto Frugal)

1. **Nunca abra arquivos YAML de historico inteiros** para responder perguntas transversais: use `python3 scripts/consultar_contexto.py` sobre `indice-historicos.sqlite`.
   - Ocorrencias de chave: `python3 scripts/consultar_contexto.py --key "<dominio/tema>" --limit 100 --format md`
   - Decisoes por dominio: `python3 scripts/consultar_contexto.py --decisoes --estado aceita --prefix "<dominio>/" --format md` *(estados: `proposta`, `pendente`, `aceita`, `rejeitada`, `substituida`)*
   - Descobrir chaves: `python3 scripts/consultar_contexto.py --list-keys --prefix "<dominio>/" --min-histories 1`
   - Ao citar fontes na resposta, **preserve sempre a ancora `#assunto-ass-nnnn`** devolvida pela CLI e informe quando `verification.status` for `pendente`.
2. **Antes de catalogar ou corrigir um historico**, leia o nucleo normativo em [Guia de Catalogacao de Historicos](./docs/guia-catalogacao-historicos.md) e consulte `taxonomia-assuntos.yml` para reutilizar chaves `subject_key` existentes.
3. **Carregue modulos N2 apenas sob demanda**:
   - Schemas fechados: [Referencia de Schemas](./docs/ref-schemas.md)
   - Comandos CLI, codigos de erro e autocorrecao: [Operacao dos Scripts](./docs/ref-operacao-scripts.md)
   - Exemplos validos e invalidos: [Exemplos de Conformidade](./docs/ref-exemplos.md)

## 2. Portao Obrigatorio de Entrega

- Ao criar ou alterar qualquer historico ou taxonomia, execute em sequencia:
  1. `python3 scripts/validar_registros.py "<caminho-do-registro.yml>"`
  2. `python3 scripts/compilar_indice.py --root .`
- Se qualquer script retornar codigo de saida diferente de `0`, siga integralmente o protocolo de correcao e parada em [Operacao dos Scripts](./docs/ref-operacao-scripts.md) — Seção 3.
- Nunca altere scripts de validacao, guias normativos, textos originais de Markdown ou IDs ja publicados para forcar aprovacao.
- Mantenha `verification.status: pendente` ate revisao semantica humana explicita.
