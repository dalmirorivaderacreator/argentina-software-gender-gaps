-- Silver | Unifies the female-participation series (file 15) and the
-- gender-pay-gap series (file 16) on the same year x sector grain.
-- A FULL OUTER JOIN is used deliberately so that any year/sector present in
-- only one source surfaces as a NULL metric (and is caught by tests) instead
-- of being silently dropped.

with participation as (

    select
        year,
        sector_code,
        female_share
    from {{ ref('stg_argendata__participacion_femenina_ssi') }}

),

pay_gap as (

    select
        year,
        sector_code,
        gender_pay_gap
    from {{ ref('stg_argendata__brecha_salarial_ssi') }}

),

joined as (

    select
        coalesce(p.year, g.year)               as year,
        coalesce(p.sector_code, g.sector_code) as sector_code,
        p.female_share,
        g.gender_pay_gap,
        p.year is not null                     as has_participation_data,
        g.year is not null                     as has_pay_gap_data
    from participation as p
    full outer join pay_gap as g
        on  p.year        = g.year
        and p.sector_code = g.sector_code

)

select * from joined
