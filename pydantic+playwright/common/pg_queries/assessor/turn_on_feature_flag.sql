insert into util_featurerelease (feature, release_dt)
values ('{flag}', now()::date - 1)
on conflict do nothing
