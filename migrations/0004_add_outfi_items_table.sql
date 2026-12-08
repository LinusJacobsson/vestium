CREATE TABLE outfit_items (
    id varchar(10),
    outfit_id varchar(10),
    garment_id varchar(10),
    layer int,
    position TEXT,
    created_by varchar(30),
    created_at TIMESTAMP DEFAULT NOW()
);