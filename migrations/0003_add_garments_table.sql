CREATE TABLE garments (
    id varchar(10),
    owner_id varchar(10),
    name varchar(30),
    category TEXT,
    color TEXT,
    brand TEXT,
    size TEXT,
    status TEXT,
    created_by varchar(30),
    created_at  TIMESTAMP DEFAULT NOW()
);