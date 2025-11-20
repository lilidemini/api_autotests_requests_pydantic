select es.sender_email_id,
       ec.start_at,
       ec.execution_rate,
       ec.completed,
       ec.step,
       ec.last_sent_step,
       ec.scenario_type_id,
       ec.params,
       ec.is_cpa
from users u
    join emails_scenariomail es on es.user_id = u.id
    join emails_communicationscenario ec  on ec.id = es.scenario_id
    join distribution_dict_communication_scenario_type dd on dd.id = ec.scenario_type_id
where u.login='{login}'
