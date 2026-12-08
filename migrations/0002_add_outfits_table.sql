CREATE TABLE outfits (
    id varchar(10),
    owner_id varchar(10),
    name varchar(30),
    created_by varchar(30),
    created_at  TIMESTAMP DEFAULT NOW()
);