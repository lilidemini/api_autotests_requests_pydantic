select sft.*
from signup_form us
	join users u on u.id = us.user_id
	join signup_form_type sft on sft.id  = us.form_type_id
where u.login ='{login}'
