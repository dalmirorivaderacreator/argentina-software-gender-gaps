-- Singular test: every sector in the main fact table must cover the full
-- 1996-2022 window (27 consecutive years) with no gaps.
-- Returns offending sectors; passes when empty.

select
    sector_code,
    count(distinct year) as n_years,
    min(year)            as first_year,
    max(year)            as last_year
from {{ ref('fct_brecha_y_participacion_ssi') }}
group by sector_code
having count(distinct year) <> 27
    or min(year) <> 1996
    or max(year) <> 2022
