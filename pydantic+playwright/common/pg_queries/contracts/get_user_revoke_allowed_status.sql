select distinct u.login
from contract c
	join users u on c.user_id = u.id
	join rights_mroleuser rm on rm.user_id = u.id
	join signup_form sf on c.user_id = sf.user_id
	join contract_form cf on cf.person_id = c.person_id
where u.login ='{login}' and rm.role_id =136 and sf.is_closed = true and cf.ticket is not null
