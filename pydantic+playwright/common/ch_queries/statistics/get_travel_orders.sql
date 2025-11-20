select *
from {table_name}
where page in {page_ids} and type_stat in {types_stat}
order by dt desc;
