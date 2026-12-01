-- Silver | Pivots the joined SSI series to one row per year, placing the
-- SSI sector side by side with its economy-wide benchmark.

with joined as (

    select * from {{ ref('int_ssi_labor_metrics_joined') }}

),

pivoted as (

    select
        year,
        max(case when sector_code = 'SSI'         then female_share   end) as ssi_female_share,
        max(case when sector_code = 'ECONOMY_AVG' then female_share   end) as economy_female_share,
        max(case when sector_code = 'SSI'         then gender_pay_gap end) as ssi_gender_pay_gap,
        max(case when sector_code = 'ECONOMY_AVG' then gender_pay_gap end) as economy_gender_pay_gap
    from joined
    group by year

)

select * from pivoted
