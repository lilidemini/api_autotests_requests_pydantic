SELECT {columns}
FROM {table_name} s JOIN dict_general dg
on s.page = dg.page_id
WHERE {type_stat} {additional_filters}
GROUP BY {pure_columns};
