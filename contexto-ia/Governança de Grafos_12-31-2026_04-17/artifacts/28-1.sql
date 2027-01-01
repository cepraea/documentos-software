-- Promoção definitiva de T45 e T46 para R15 na tabela normativa
INSERT INTO allowed_triples (src_type, predicate, inv_pred, dst_type, rel_group, same_type)
VALUES
  ('VER', 'comprovado_por', 'comprova', 'EVI', 'R15', 0),
  ('VAL', 'comprovado_por', 'comprova', 'EVI', 'R15', 0);

-- Consulta determinística base do AUD-12:
-- retorna VER ou VAL concluídas sem nenhuma EVI vigente com hash válido
SELECT n.node_key, n.type, n.status
FROM nodes n
WHERE n.type IN ('VER', 'VAL')
  AND n.status IN ('CONCLUIDO', 'ACEITA', 'EM_REVISAO')
  AND NOT EXISTS (
    SELECT 1
    FROM edges e
    JOIN nodes evi ON evi.node_key = e.dst_key
    WHERE e.src_key = n.node_key
      AND e.predicate = 'comprovado_por'
      AND evi.type = 'EVI'
      AND evi.status = 'VIGENTE'
      AND evi.artifact_path IS NOT NULL
      AND length(evi.artifact_sha256) = 64
      AND evi.artifact_sha256 <> 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'
  );