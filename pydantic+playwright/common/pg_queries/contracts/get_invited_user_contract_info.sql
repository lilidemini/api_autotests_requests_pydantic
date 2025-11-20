select distinct c.id, c.external_id, c.contract_start_dt_actual, c.contract_end_dt_actual, c.firm_id, f.caption_ru, f.caption_en
from users u
	join contract c on c.user_id = u.id
	join distribution_dict_firm f on f.id = c.firm_id
where u.login ='{login}' and c.external_id = c.external_id_parent and contract_end_dt_actual is null
