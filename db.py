import streamlit as st
from sqlalchemy import create_engine, URL, text
from sqlalchemy.orm import sessionmaker


SQLITE_DB_PATH = "pediatrace_demo.db"

_DEMO_PATIENTS = [
    (16, "D-0001", "2021-11-22", "Boy", "2026-11-22 02:46:35"),
    (17, "D-0002", "2024-06-10", "Girl", "2026-11-22 02:46:36"),
    (18, "D-0003", "2022-11-04", "Boy", "2026-11-22 02:46:36"),
    (19, "D-0004", "2022-06-05", "Girl", "2026-11-22 02:46:36"),
    (20, "D-0005", "2026-09-23", "Boy", "2026-11-22 02:46:36"),
]

_DEMO_VISITS = [
    (83, 16, "2022-01-17", 5.50, 57.80, 38.20, 0.125, -0.044, 0.206, -0.575, "Recumbent Length", 57.80, 16.46),
    (84, 16, "2022-03-20", 6.89, 61.90, 41.50, -0.054, -0.823, 0.575, -0.005, "Recumbent Length", 61.90, 17.98),
    (85, 16, "2022-08-31", 9.33, 73.30, 44.50, 0.359, 0.434, 0.163, -0.487, "Recumbent Length", 73.30, 17.36),
    (86, 16, "2022-11-04", 9.93, 75.90, 45.10, 0.399, 0.371, 0.265, -0.614, "Recumbent Length", 75.90, 17.24),
    (87, 16, "2023-03-12", 11.88, 80.20, 46.70, 1.175, 0.158, 1.475, -0.176, "Recumbent Length", 80.20, 18.47),
    (88, 16, "2023-05-18", 11.70, 81.20, 47.00, 0.639, -0.322, 1.161, -0.255, "Recumbent Length", 81.20, 17.74),
    (89, 16, "2023-11-13", 10.73, 84.10, 48.80, -1.046, -1.134, -0.488, 0.433, "Recumbent Length", 84.10, 15.17),
    (90, 16, "2024-06-08", 10.92, 91.40, 49.00, -1.737, -0.267, -2.493, 0.010, "Standing Height", 91.40, 13.07),
    (91, 16, "2025-06-11", 12.78, 99.30, 50.20, -1.537, -0.230, -2.215, 0.199, "Standing Height", 99.30, 12.96),
    (92, 16, "2025-12-08", 14.04, 103.00, 49.60, -1.243, -0.314, -1.652, -0.436, "Recumbent Length", 102.30, 13.42),
    (93, 16, "2026-06-11", 14.58, 105.10, 50.50, -1.379, -0.428, -1.764, -0.013, "Standing Height", 105.10, 13.20),
    (94, 16, "2026-06-22", 14.59, 105.80, 50.80, -1.398, -0.314, -1.919, 0.180, "Standing Height", 105.80, 13.03),
    (95, 16, "2026-08-11", 15.47, 108.00, 51.00, -1.056, -0.178, -1.512, 0.268, "Recumbent Length", 107.30, 13.44),
    (96, 16, "2026-11-22", 15.30, 108.80, 50.90, -1.357, -0.250, -1.965, 0.109, "Standing Height", 108.80, 12.93),
    (97, 17, "2024-06-11", 1.99, 47.90, 33.50, -3.010, -0.762, -4.378, -0.413, "Recumbent Length", 47.90, 8.67),
    (98, 17, "2024-07-18", 3.10, 52.50, 36.30, -2.605, -1.069, -2.882, -0.623, "Recumbent Length", 52.50, 11.25),
    (99, 17, "2024-08-02", 3.33, 53.60, 37.10, -2.892, -1.325, -3.020, -0.640, "Recumbent Length", 53.60, 11.59),
    (100, 17, "2024-11-26", 5.98, 62.20, 41.20, -1.442, -1.244, -0.982, -0.527, "Recumbent Length", 62.20, 15.46),
    (101, 17, "2025-03-22", 7.62, 68.70, 42.80, -0.725, -0.795, -0.381, -0.882, "Recumbent Length", 68.70, 16.15),
    (102, 17, "2025-05-31", 8.84, 71.90, 44.00, -0.029, -0.665, 0.471, -0.586, "Recumbent Length", 71.90, 17.10),
    (103, 17, "2025-08-30", 9.36, 76.80, 44.30, -0.144, -0.118, -0.123, -0.932, "Recumbent Length", 76.80, 15.87),
    (104, 17, "2025-12-28", 10.41, 79.50, 45.20, 0.043, -0.617, 0.562, -0.829, "Recumbent Length", 79.50, 16.47),
    (105, 17, "2026-06-29", 10.65, 84.70, 46.60, -0.701, -0.476, -0.650, -0.477, "Standing Height", 84.70, 14.85),
    (106, 17, "2026-11-22", 11.94, 90.10, 47.00, -0.424, -0.033, -0.664, -0.618, "Standing Height", 90.10, 14.71),
    (107, 18, "2023-02-28", 6.48, 62.60, 40.60, -0.542, -0.414, -0.415, -0.702, "Recumbent Length", 62.60, 16.54),
    (108, 18, "2023-08-04", 9.17, 69.70, 44.70, 0.282, -0.993, 1.152, -0.228, "Recumbent Length", 69.70, 18.88),
    (109, 18, "2023-11-08", 9.65, 75.60, 45.70, -0.025, -0.124, 0.075, -0.312, "Recumbent Length", 75.60, 16.88),
    (110, 18, "2024-01-25", 9.70, 78.30, 46.70, -0.495, -0.201, -0.515, -0.030, "Recumbent Length", 78.30, 15.82),
    (111, 18, "2024-05-15", 10.91, 81.30, 47.20, -0.079, -0.474, 0.307, -0.171, "Recumbent Length", 81.30, 16.51),
    (112, 18, "2024-11-09", 12.12, 86.00, 47.60, -0.049, -0.643, 0.501, -0.495, "Recumbent Length", 85.30, 16.66),
    (113, 18, "2025-04-28", 13.21, 89.00, 48.80, -0.031, -0.813, 0.679, -0.080, "Standing Height", 89.00, 16.68),
    (114, 18, "2025-11-22", 14.23, 96.00, 49.50, -0.123, -0.315, 0.070, -0.005, "Recumbent Length", 95.30, 15.67),
    (115, 18, "2026-05-24", 13.95, 97.90, 49.70, -0.824, -0.581, -0.728, -0.147, "Standing Height", 97.90, 14.55),
    (116, 18, "2026-11-22", 15.47, 102.20, 49.60, -0.480, -0.346, -0.414, -0.438, "Standing Height", 102.20, 14.81),
    (117, 19, "2022-07-03", 2.66, 51.60, 34.30, -3.013, -0.911, -3.557, -1.773, "Recumbent Length", 51.60, 9.99),
    (118, 19, "2022-10-20", 4.45, 60.90, 38.30, -3.279, -1.003, -3.646, -2.147, "Recumbent Length", 60.90, 12.00),
    (119, 19, "2022-11-27", 4.83, 63.60, 40.00, -3.290, -0.764, -3.841, -1.559, "Recumbent Length", 63.60, 11.94),
    (120, 19, "2023-02-25", 5.80, 68.10, 41.50, -2.856, -0.683, -3.394, -1.648, "Recumbent Length", 68.10, 12.51),
    (121, 19, "2023-06-04", 6.01, 73.10, 43.00, -3.336, -0.336, -4.363, -1.387, "Recumbent Length", 73.10, 11.25),
    (122, 19, "2023-09-15", 6.87, 75.60, 43.40, -2.900, -0.830, -3.439, -1.696, "Recumbent Length", 75.60, 12.02),
    (123, 19, "2024-11-16", 8.46, 86.40, 46.70, -3.330, -1.090, -3.972, -0.831, "Standing Height", 86.40, 11.33),
    (124, 19, "2025-05-17", 9.38, 92.30, 46.80, -3.136, -0.614, -4.177, -1.174, "Standing Height", 92.30, 11.01),
    (125, 19, "2026-05-20", 10.67, 98.50, 47.50, -3.111, -0.914, -3.836, -1.270, "Standing Height", 98.50, 11.00),
    (126, 19, "2026-11-22", 12.05, 100.30, 47.60, -2.585, -1.248, -2.728, -1.426, "Standing Height", 100.30, 11.98),
    (127, 20, "2026-11-22", 4.90, 58.00, 39.00, -0.978, -0.165, -1.283, -0.071, "Recumbent Length", 58.00, 14.57),
]

_DEMO_ANALYSIS_RESULTS = [
    (
        18, 16, 96, "random_forest", "rf_v2", "Potential Growth Anomaly", 0.9698, 14,
        '{"reason": "weight: Variability (SD of z-scores) = +0.97 (raises concern, SHAP +0.112); weight: Overall change (first to latest) = -1.48 (raises concern, SHAP +0.089); weight: Largest single-visit decline = -1.69 (raises concern, SHAP +0.062)", "fired_rules": ["R6"], "alert_source": "trajectory model", "model_status": "Potential Growth Anomaly", "baseline_status": "Watch"}',
        "2026-11-22 03:01:46",
    ),
    (
        19, 17, 106, "random_forest", "rf_v2", "Normal", 0.0231, 10,
        '{"reason": "weight: Minimum z-score = -3.01 (lowers concern, SHAP -0.124); length/height: Slope (z-score per month) = +0.03 (lowers concern, SHAP -0.044); BMI: Minimum z-score = -4.38 (lowers concern, SHAP -0.037)", "fired_rules": [], "alert_source": "neither", "model_status": "Normal", "baseline_status": "Normal"}',
        "2026-11-22 03:03:52",
    ),
    (
        20, 18, 116, "random_forest", "rf_v2", "Normal", 0.1287, 10,
        '{"reason": "head circumference: Variability (SD of z-scores) = +0.23 (lowers concern, SHAP -0.039); weight: Overall change (first to latest) = +0.06 (lowers concern, SHAP -0.035); weight: Variability (SD of z-scores) = +0.33 (lowers concern, SHAP -0.032)", "fired_rules": [], "alert_source": "neither", "model_status": "Normal", "baseline_status": "Normal"}',
        "2026-11-22 03:04:06",
    ),
    (
        21, 19, 126, "random_forest", "rf_v2", "Potential Growth Anomaly", 0.0515, 10,
        '{"reason": "weight: Mean z-score = -3.08 (lowers concern, SHAP -0.079); weight: Maximum z-score = -2.58 (lowers concern, SHAP -0.070); weight: Minimum z-score = -3.34 (lowers concern, SHAP -0.055)", "fired_rules": ["R1", "R3"], "alert_source": "WHO cut-off rule", "model_status": "Normal", "baseline_status": "Potential Growth Anomaly"}',
        "2026-11-22 03:04:34",
    ),
]


def _init_sqlite_demo(engine):
    with engine.begin() as conn:
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS patient_code_sequence (
                sequence_id INTEGER PRIMARY KEY,
                last_number INTEGER NOT NULL
            )
        """))
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS patients (
                patient_id INTEGER PRIMARY KEY AUTOINCREMENT,
                patient_code VARCHAR(32) NOT NULL UNIQUE,
                date_of_birth DATE NOT NULL,
                sex VARCHAR(16) NOT NULL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """))
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS visits (
                visit_id INTEGER PRIMARY KEY AUTOINCREMENT,
                patient_id INTEGER NOT NULL,
                visit_date DATE NOT NULL,
                weight_kg REAL,
                height_cm REAL,
                head_circumference_cm REAL,
                waz REAL,
                haz REAL,
                bmiz REAL,
                hcz REAL,
                measurement_type VARCHAR(32),
                adjusted_length_height_cm REAL,
                bmi REAL,
                FOREIGN KEY (patient_id) REFERENCES patients(patient_id)
            )
        """))
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS analysis_results (
                result_id INTEGER PRIMARY KEY AUTOINCREMENT,
                patient_id INTEGER NOT NULL,
                visit_id INTEGER NOT NULL,
                method VARCHAR(64),
                model_version VARCHAR(32),
                risk_status VARCHAR(64),
                score REAL,
                n_valid_visits INTEGER,
                explanation TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (patient_id) REFERENCES patients(patient_id),
                FOREIGN KEY (visit_id) REFERENCES visits(visit_id)
            )
        """))

        # Seed demo data only if the database is empty
        count = conn.execute(text("SELECT COUNT(*) FROM patients")).scalar()
        if count == 0:
            conn.execute(
                text("INSERT INTO patient_code_sequence (sequence_id, last_number) VALUES (1, 5)")
            )
            conn.execute(
                text(
                    "INSERT INTO patients (patient_id, patient_code, date_of_birth, sex, created_at) "
                    "VALUES (:pid, :code, :dob, :sex, :created)"
                ),
                [
                    {"pid": r[0], "code": r[1], "dob": r[2], "sex": r[3], "created": r[4]}
                    for r in _DEMO_PATIENTS
                ],
            )
            conn.execute(
                text(
                    "INSERT INTO visits ("
                    "visit_id, patient_id, visit_date, weight_kg, height_cm, head_circumference_cm, "
                    "waz, haz, bmiz, hcz, measurement_type, adjusted_length_height_cm, bmi"
                    ") VALUES ("
                    ":vid, :pid, :vdate, :w, :h, :hc, :waz, :haz, :bmiz, :hcz, :mtype, :adj_h, :bmi"
                    ")"
                ),
                [
                    {
                        "vid": r[0], "pid": r[1], "vdate": r[2], "w": r[3], "h": r[4],
                        "hc": r[5], "waz": r[6], "haz": r[7], "bmiz": r[8], "hcz": r[9],
                        "mtype": r[10], "adj_h": r[11], "bmi": r[12],
                    }
                    for r in _DEMO_VISITS
                ],
            )
            conn.execute(
                text(
                    "INSERT INTO analysis_results ("
                    "result_id, patient_id, visit_id, method, model_version, "
                    "risk_status, score, n_valid_visits, explanation, created_at"
                    ") VALUES ("
                    ":rid, :pid, :vid, :method, :ver, :status, :score, :n, :expl, :created"
                    ")"
                ),
                [
                    {
                        "rid": r[0], "pid": r[1], "vid": r[2], "method": r[3], "ver": r[4],
                        "status": r[5], "score": r[6], "n": r[7], "expl": r[8], "created": r[9],
                    }
                    for r in _DEMO_ANALYSIS_RESULTS
                ],
            )


@st.cache_resource
def get_session_factory():
    if "database" in st.secrets:
        cfg = st.secrets["database"]

        url = URL.create(
            "mysql+mysqlconnector",
            username=cfg["user"],
            password=cfg["password"],
            host=cfg["host"],
            port=int(cfg["port"]),
            database=cfg["database"],
        )

        engine = create_engine(
            url,
            pool_pre_ping=True,
            pool_recycle=1800,
        )
    else:
        engine = create_engine(
            f"sqlite:///{SQLITE_DB_PATH}",
            connect_args={"check_same_thread": False},
        )
        _init_sqlite_demo(engine)

    return sessionmaker(
        bind=engine,
        expire_on_commit=False,
    )


SessionLocal = get_session_factory()