select dn.id as id, notification_type_id, notification_site_id, dynamic_params, is_read, is_deleted
from distribution_notifications dn
    join users u on u.id = dn.user_id
where u.login ='{login}'
