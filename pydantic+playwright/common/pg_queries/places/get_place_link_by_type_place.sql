SELECT apl.link
FROM audi_placelink apl
         join audi_places ap on ap.linkobj_id=apl.id
where ap.type_place_id={type_place_id}
order by random()
limit 5;
