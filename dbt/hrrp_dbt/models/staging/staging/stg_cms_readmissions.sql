WITH source AS (
    SELECT * FROM {{ source('raw', 'cms_readmissions') }}
),

cleaned AS (
    SELECT
        FACILITY_ID,
        FACILITY_NAME,
        STATE,
        MEASURE_NAME,
        TRY_CAST(NUMBER_OF_DISCHARGES AS INT)        AS total_discharges,
        TRY_CAST(EXCESS_READMISSION_RATIO AS FLOAT)  AS excess_readmission_ratio,
        TRY_CAST(PREDICTED_READMISSION_RATE AS FLOAT) AS predicted_readmission_rate,
        TRY_CAST(EXPECTED_READMISSION_RATE AS FLOAT)  AS expected_readmission_rate,
        TRY_CAST(NUMBER_OF_READMISSIONS AS INT)       AS number_of_readmissions,
        TRY_CAST(START_DATE AS DATE)                  AS start_date,
        TRY_CAST(END_DATE AS DATE)                    AS end_date
    FROM source
    WHERE FACILITY_ID IS NOT NULL
)

SELECT * FROM cleaned
