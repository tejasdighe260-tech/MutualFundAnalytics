-- Bluestock Mutual Fund Database Schema

CREATE TABLE fund_master (
    amfi_code INTEGER,
    scheme_name TEXT,
    fund_house TEXT
);

CREATE TABLE nav_history (
    amfi_code INTEGER,
    nav REAL,
    date TEXT
);