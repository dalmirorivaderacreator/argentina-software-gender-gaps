-- Gold | Main fact table: female participation and gender pay gap
-- for SSI and the economy-wide average, 1996-2022.
-- Grain: one row per year x sector_code (long format, BI-friendly).

with metrics as (

    select * from {{ ref('int_ssi_labor_metrics_variations') }}

),

sectors as (

    select sector_code, sector_name_en, sector_role
    from {{ ref('dim_sector') }}

),

final as (

    select
        m.sector_code || '-' || cast(m.year as varchar) as sector_year_key,
        m.year,
        m.sector_code,
        s.sector_name_en,
        s.sector_role,

        -- core metrics (proportions 0-1)
        m.female_share,
        m.gender_pay_gap,

        -- presentation-ready percentages
        round(m.female_share   * 100, 2) as female_share_pct,
        round(m.gender_pay_gap * 100, 2) as gender_pay_gap_pct,

        -- variations
        m.female_share_yoy_pp,
        m.gender_pay_gap_yoy_pp,
        m.female_share_cum_change_pp,
        m.gender_pay_gap_cum_change_pp,
        m.female_share_index,
        m.gender_pay_gap_index,
        m.female_share_3y_avg,
        m.gender_pay_gap_3y_avg,

        m.base_year,
        m.year = max(m.year) over (partition by m.sector_code) as is_latest_year
    from metrics as m
    left join sectors as s
        on m.sector_code = s.sector_code

)

select * from final
