create schema us_market;

create table us_market.instruments (
    symbol varchar(10) primary key,
    name varchar(255) not null,
    instrument_type varchar(50) not null,
    market varchar(50) not null,
    currency varchar(10) not null default 'USD',
    is_active boolean not null default true,
    created_at timestamp with time zone default current_timestamp,
    updated_at timestamp with time zone default current_timestamp
);

create table us_market.daily_price_history (
    symbol varchar(10) not null,
    trade_date date not null,
    open_price numeric(18, 4) not null,
    high_price numeric(18, 4) not null,
    low_price numeric(18, 4) not null,
    close_price numeric(18, 4) not null,
    volume bigint not null default 0,
    ath numeric(18, 4) not null,
    ma20 numeric(18, 4) not null default 0,
    ma50 numeric(18, 4) not null default 0,
    ma120 numeric(18, 4) not null default 0,
    ma200 numeric(18, 4) not null default 0,
    ma360 numeric(18, 4) not null default 0,
    created_at timestamp with time zone default current_timestamp,
    updated_at timestamp with time zone default current_timestamp,

    constraint pk_daily_price_history primary key (symbol, trade_date),
    constraint fk_instrument foreign key (symbol) references us_market.instruments(symbol)
);

comment on column us_market.daily_price_history.ath is 'all time high';

create index idx_daily_price_history_trade_date on us_market.daily_price_history (trade_date);
