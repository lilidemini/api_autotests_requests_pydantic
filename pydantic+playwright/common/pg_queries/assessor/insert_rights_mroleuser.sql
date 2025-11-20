insert into rights_mroleuser (role_id, user_id)
values ({role_id}, {user_id})
ON CONFLICT DO NOTHING
