-- Gold | SSI benchmarked against the economy-wide average, one row per year.
-- Answers: "Is SSI more/less feminized than the economy, and is its pay gap
-- wider or narrower?" in a single wide row, ready for dumbbell/slope charts.

with pivoted as (

    select * from {{ ref('int_ssi_vs_economy_pivoted') }}

),

final as (

    select
        year,

        ssi_female_share,
        economy_female_share,
        (ssi_female_share - economy_female_share) * 100        as female_share_diff_pp,
        ssi_female_share / nullif(economy_female_share, 0)      as female_representation_ratio,

        ssi_gender_pay_gap,
        economy_gender_pay_gap,
        (ssi_gender_pay_gap - economy_gender_pay_gap) * 100    as pay_gap_diff_pp,

        ssi_female_share   > economy_female_share   as ssi_more_feminized_than_economy,
        ssi_gender_pay_gap < economy_gender_pay_gap as ssi_pay_gap_narrower_than_economy
    from pivoted

)

select * from final
