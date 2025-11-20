SELECT id, caption_{lang}, is_banned
FROM distribution_dict_countries_expanded
WHERE is_banned = false AND is_country = true;
