SELECT distinct go.external_id
FROM public.group_offers go
join public.contract c on c.external_id = go.external_id
join users u on c.user_id =u.id
where u.login ='{login}' and c.end_dt_actual is Null
