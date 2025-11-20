select id
from distribution_dict_notify_type
where place_id = {place_id}
    and not disabled
    and not is_promo
    and caption_en not like 'CPA_%'
