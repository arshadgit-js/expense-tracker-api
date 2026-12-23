CREATE TABLE users(
    id serial primary key,
    username varchar(50) not null unique
);

CREATE TABLE categories(
    id serial primary key,
    category varchar(50) not null unique
);

CREATE TABLE expenses(
    id serial primary key,
    user_id integer not null references users(id) on delete cascade,
    category_id integer not null references categories(id),
    amount numeric(10,2) not null,
    buy_date date not null,
    item_name varchar(100) not null
);