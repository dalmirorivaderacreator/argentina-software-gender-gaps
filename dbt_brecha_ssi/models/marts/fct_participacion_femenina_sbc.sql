-- Gold | Female participation in knowledge-based services (SBC) vs the
-- total economy, 2007-2023. Grain: one row per year.

with pivoted as (

    select * from {{ ref('int_sbc_vs_economy_pivoted') }}

),

final as (

    select
        year,
        sbc_female_share,
        economy_female_share,
        (sbc_female_share - economy_female_share) * 100   as female_share_diff_pp,
        sbc_female_share / nullif(economy_female_share, 0) as female_representation_ratio,
        (sbc_female_share - lag(sbc_female_share) over (order by year)) * 100 as sbc_female_share_yoy_pp
    from pivoted

)

select * from final
