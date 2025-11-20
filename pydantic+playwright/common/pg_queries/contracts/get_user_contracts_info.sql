select distinct c.id, c.external_id, c.contract_start_dt_actual, c.contract_end_dt_actual, c.contract_id,
                go.id as go_id, go.is_self_employed, go.yandex_service_id, c.contract_type, pdr.*, cf.is_resident,
                sf.revoke_allowed
from contract c
	join users u on c.user_id = u.id
	join group_offers go on c.external_id = go.external_id
	join payment_data_resident pdr on pdr.paymentdata_ptr_id = go.payment_data_id
	join contract_form cf on cf.person_id = c.person_id
	join signup_form sf on c.user_id = sf.user_id
where u.login ='{login}';
