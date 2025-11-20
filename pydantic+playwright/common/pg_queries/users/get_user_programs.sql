SELECT distinct go.yandex_service_id
FROM public.group_offers go
join public.contract c on c.external_id = go.external_id
join users u on c.user_id =u.id
where u.login ='{login}' and c.contract_end_dt_actual is Null and c.contract_type =7;
