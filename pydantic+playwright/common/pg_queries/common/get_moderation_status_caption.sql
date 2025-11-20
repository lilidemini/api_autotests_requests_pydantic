select ddms.caption_en
from auto_distribution_sub_application adsa
join distribution_dict_moderation_status ddms
on ddms.id = adsa.moderation_status_id
where ticket_id='{ticket_id}';
