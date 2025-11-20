select distinct array_agg(item_billed_cost) as billed_cost,
                array_agg(partner_reward_item) as partner_reward,
                item_id
from (select distinct item_billed_cost, partner_reward_item,item_id, order_id
	  from market_orders_replicated  mo
	  order by order_status_event_id desc)
where order_id={order_id} and partner_reward_item != 0
group by item_id
