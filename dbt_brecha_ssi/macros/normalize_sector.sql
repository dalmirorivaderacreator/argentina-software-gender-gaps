{#
    Maps the free-text sector labels used across the ArgenData files to a
    stable sector_code. Accents, case and surrounding spaces are ignored, so
    'Promedio economía' (file 16) and 'Promedio economia' (file 15) converge.
    Anything unknown becomes 'UNMAPPED' and is caught by accepted_values tests.
#}
{% macro normalize_sector(column_name) -%}
    case lower(trim(strip_accents({{ column_name }})))
        when 'ssi'               then 'SSI'
        when 'sbc'               then 'SBC'
        when 'promedio economia' then 'ECONOMY_AVG'
        when 'total economia'    then 'ECONOMY_TOTAL'
        else 'UNMAPPED'
    end
{%- endmacro %}


{#  Casts a text number to DOUBLE, tolerating a comma decimal separator. #}
{% macro to_double(column_name) -%}
    cast(replace(trim({{ column_name }}), ',', '.') as double)
{%- endmacro %}
