WITH staging AS (
    SELECT * FROM {{ ref('stg_cms_readmissions') }}
),

risk_scored AS (
    SELECT
        FACILITY_ID,
        FACILITY_NAME,
        STATE,
        MEASURE_NAME,
        total_discharges,
        excess_readmission_ratio,
        predicted_readmission_rate,
        expected_readmission_rate,
        number_of_readmissions,
        start_date,
        end_date,

        -- Risk tier logic
        CASE
            WHEN excess_readmission_ratio > 1.2 THEN 'HIGH'
            WHEN excess_readmission_ratio BETWEEN 1.0 AND 1.2 THEN 'MEDIUM'
            ELSE 'LOW'
        END AS risk_tier,

        -- Estimated CMS penalty (up to 3% of Medicare payments)
        ROUND(
            COALESCE(total_discharges, 0) * 15000 * 0.03 *
            GREATEST(COALESCE(excess_readmission_ratio, 0) - 1, 0),
        2) AS estimated_penalty_usd

    FROM staging
)

SELECT * FROM risk_scored