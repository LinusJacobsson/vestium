CREATE TABLE users (
    id varchar(10),
    name varchar(30),
    avatar_id varchar(10),
    created_by varchar(30),
    created_at  TIMESTAMP DEFAULT NOW()


)