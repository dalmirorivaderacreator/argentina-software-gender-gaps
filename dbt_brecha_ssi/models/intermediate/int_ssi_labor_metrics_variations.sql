-- Silver | Time-series metrics per sector over the joined SSI series:
-- year-over-year changes (percentage points), base-year indices and
-- 3-year rolling averages.

with joined as (

    select * from {{ ref('int_ssi_labor_metrics_joined') }}

),

windowed as (

    select
        year,
        sector_code,
        female_share,
        gender_pay_gap,

        lag(female_share)   over (partition by sector_code order by year) as female_share_prev_year,
        lag(gender_pay_gap) over (partition by sector_code order by year) as gender_pay_gap_prev_year,

        first_value(female_share) over (
            partition by sector_code order by year
            rows between unbounded preceding and unbounded following
        ) as female_share_base_year,
        first_value(gender_pay_gap) over (
            partition by sector_code order by year
            rows between unbounded preceding and unbounded following
        ) as gender_pay_gap_base_year,
        min(year) over (partition by sector_code) as base_year,

        avg(female_share) over (
            partition by sector_code order by year
            rows between 2 preceding and current row
        ) as female_share_3y_avg,
        avg(gender_pay_gap) over (
            partition by sector_code order by year
            rows between 2 preceding and current row
        ) as gender_pay_gap_3y_avg

    from joined

),

final as (

    select
        year,
        sector_code,
        base_year,
        female_share,
        gender_pay_gap,

        (female_share   - female_share_prev_year)   * 100 as female_share_yoy_pp,
        (gender_pay_gap - gender_pay_gap_prev_year) * 100 as gender_pay_gap_yoy_pp,

        (female_share   - female_share_base_year)   * 100 as female_share_cum_change_pp,
        (gender_pay_gap - gender_pay_gap_base_year) * 100 as gender_pay_gap_cum_change_pp,

        female_share   / nullif(female_share_base_year, 0)   * 100 as female_share_index,
        gender_pay_gap / nullif(gender_pay_gap_base_year, 0) * 100 as gender_pay_gap_index,

        female_share_3y_avg,
        gender_pay_gap_3y_avg
    from windowed

)

select * from final
