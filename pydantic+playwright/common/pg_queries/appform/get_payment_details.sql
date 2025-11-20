select distinct account_nr, bank_id
from payment_data_resident
where account_nr similar to '{pattern}'
limit 1
