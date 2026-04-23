WITH staging AS (
    SELECT * FROM {{ ref('stg_cms_readmissions') }}
)

SELECT DISTINCT
    FACILITY_ID,
    FACILITY_NAME,
    STATE
FROM staging
WHERE FACILITY_ID IS NOT NULL