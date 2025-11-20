select *
from {table_name}
where page in {page_ids} and type_stat in {types_stat} and order_status_id = 2 and partner_reward > 0
order by dt desc;
