-- PostgreSQL 隔离验收库，只读。用实体映射的完整列清单替换示例，显式指定模式。
-- 先确认目标版本、检查账号的元数据可见性和预期表清单。空清单、漏表或权限不足均不能放行。
-- 只核对清单所列各表的列名，不覆盖列类型、约束和索引。额外列须核实用途，不自动删除。
WITH expected(schema_name, table_name, column_name) AS (
    VALUES ('sales', 'quote', 'id'),
           ('sales', 'quote', 'amount')
),
actual AS (
    SELECT c.table_schema AS schema_name, c.table_name, c.column_name
    FROM information_schema.columns AS c
    JOIN (SELECT DISTINCT schema_name, table_name FROM expected) AS t
      ON c.table_schema = t.schema_name AND c.table_name = t.table_name
)
SELECT COALESCE(e.schema_name, a.schema_name) AS schema_name,
       COALESCE(e.table_name, a.table_name) AS table_name,
       COALESCE(e.column_name, a.column_name) AS column_name,
       CASE WHEN e.column_name IS NULL THEN 'only_in_db'
            ELSE 'missing_in_db' END AS issue
FROM expected AS e
FULL JOIN actual AS a USING (schema_name, table_name, column_name)
WHERE e.column_name IS NULL OR a.column_name IS NULL
ORDER BY 1, 2, 3;
