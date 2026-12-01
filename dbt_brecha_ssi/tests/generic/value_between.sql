{#
    Fails for every row whose value falls outside [min_value, max_value].
    Nulls are ignored (pair it with not_null when needed).
#}
{% test value_between(model, column_name, min_value, max_value) %}

select {{ column_name }}
from {{ model }}
where {{ column_name }} is not null
  and ({{ column_name }} < {{ min_value }} or {{ column_name }} > {{ max_value }})

{% endtest %}
