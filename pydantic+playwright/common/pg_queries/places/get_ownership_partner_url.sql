select ap.ownership_partner_url
    from users u
         join audi_places ap on ap.user_id = u.id
where u.login = '{login}';
