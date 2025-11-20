update audi_places
set ownership_partner_url = '{code}'
where user_id = (select id from users where login = '{login}');
