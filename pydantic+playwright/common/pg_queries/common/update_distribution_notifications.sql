update distribution_notifications
set dt_readed = '{dt_readed}'
where user_id = (
    select id
    from users
    where login = '{login}'
) and id = {current_promo_block}
