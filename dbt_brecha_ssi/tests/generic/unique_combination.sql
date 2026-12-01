{#
    Grain test: the combination of the given columns must be unique.
    (Lightweight, dependency-free alternative to dbt_utils.unique_combination_of_columns.)
#}
{% test unique_combination(model, combination_of_columns) %}

{%- set cols = combination_of_columns | join(', ') %}

select {{ cols }}, count(*) as n_records
from {{ model }}
group by {{ cols }}
having count(*) > 1

{% endtest %}
