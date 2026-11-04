-- ==========================================
-- AGRICARE DATABASE
-- Plant Disease Detection Platform
-- ==========================================


-- ==========================================
-- TABLE 1: DISEASE GUIDANCE
-- ==========================================

CREATE TABLE IF NOT EXISTS disease_guidance (

    class_name VARCHAR(200) PRIMARY KEY,

    crop VARCHAR(100) NOT NULL,

    disease VARCHAR(150) NOT NULL,

    category VARCHAR(50) NOT NULL,

    cause TEXT,

    symptoms JSONB DEFAULT '[]'::jsonb,

    favorable_conditions TEXT,

    prevention JSONB DEFAULT '[]'::jsonb,

    management JSONB DEFAULT '[]'::jsonb,

    pesticide_note TEXT,

    sources JSONB DEFAULT '[]'::jsonb,

    updated_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP

);


-- ==========================================
-- TABLE 2: PLANT SCAN HISTORY
-- ==========================================

CREATE TABLE IF NOT EXISTS plant_scans (

    id BIGSERIAL PRIMARY KEY,

    image_name VARCHAR(255),

    predicted_class VARCHAR(200) NOT NULL
        REFERENCES disease_guidance(class_name),

    crop VARCHAR(100) NOT NULL,

    disease VARCHAR(150) NOT NULL,

    status VARCHAR(50) NOT NULL,

    model_score NUMERIC(5,2)
        CHECK (model_score >= 0 AND model_score <= 100),

    review_required BOOLEAN DEFAULT FALSE,

    review_reasons JSONB DEFAULT '[]'::jsonb,

    top_predictions JSONB DEFAULT '[]'::jsonb,

    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP

);


-- ==========================================
-- INDEXES FOR FASTER DATABASE QUERIES
-- ==========================================

CREATE INDEX IF NOT EXISTS idx_scans_created_at
ON plant_scans(created_at DESC);


CREATE INDEX IF NOT EXISTS idx_scans_crop
ON plant_scans(crop);


CREATE INDEX IF NOT EXISTS idx_scans_predicted_class
ON plant_scans(predicted_class);


-- ==========================================
-- AGRICARE DATABASE SETUP COMPLETE
-- ==========================================