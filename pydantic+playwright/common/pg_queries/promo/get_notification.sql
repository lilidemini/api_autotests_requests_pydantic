select distribution_notifications.id
from distribution_notifications
    join users u on distribution_notifications.user_id = u.id
    join distribution_dict_notify_type ddnt on distribution_notifications.notification_type_id = ddnt.id
where u.login = '{login}' and ddnt.caption_en like '%SELECT_%'
