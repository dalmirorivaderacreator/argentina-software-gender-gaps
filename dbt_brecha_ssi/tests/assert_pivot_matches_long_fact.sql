-- Singular test (reconciliation): the wide SSI-vs-economy fact must carry
-- exactly the same values as the long fact for each year. Guards against
-- pivot/mapping errors between the two gold tables.

with long_ssi as (
    select year, female_share, gender_pay_gap
    from {{ ref('fct_brecha_y_participacion_ssi') }}
    where sector_code = 'SSI'
),

wide as (
    select year, ssi_female_share, ssi_gender_pay_gap
    from {{ ref('fct_ssi_vs_economia_anual') }}
)

select w.year
from wide as w
left join long_ssi as l on w.year = l.year
where l.year is null
   or abs(w.ssi_female_share   - l.female_share)   > 1e-9
   or abs(w.ssi_gender_pay_gap - l.gender_pay_gap) > 1e-9
