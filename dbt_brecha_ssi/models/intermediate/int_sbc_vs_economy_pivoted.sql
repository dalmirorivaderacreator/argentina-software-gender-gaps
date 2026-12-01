-- Silver | Pivots file 14 to one row per year: knowledge-based services (SBC)
-- next to the total-economy benchmark.

with sbc as (

    select * from {{ ref('stg_argendata__participacion_femenina_sbc') }}

),

pivoted as (

    select
        year,
        max(case when sector_code = 'SBC'           then female_share end) as sbc_female_share,
        max(case when sector_code = 'ECONOMY_TOTAL' then female_share end) as economy_female_share
    from sbc
    group by year

)

select * from pivoted
