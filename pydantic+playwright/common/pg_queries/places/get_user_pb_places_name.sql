select ap.name
from audi_places ap
	join users u on u.id = ap.user_id
where u.login = '{login}'
and ap.registered_from_cpa = true
