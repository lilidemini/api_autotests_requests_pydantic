insert into signup_inn_valid_rule_list (inn, validation_type) values ({inn}, 1)
on conflict do nothing
