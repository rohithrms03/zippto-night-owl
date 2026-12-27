CREATE TABLE raw AS SELECT * FROM read_csv('orders.csv.gz', all_varchar=true);
CREATE TABLE stores AS FROM 'stores.csv';
CREATE TABLE cost AS FROM 'cost_rider_by_hour.csv';
CREATE TABLE exp AS FROM 'experiment_assignment.csv';
CREATE TABLE customers AS FROM 'customers.csv';
-- IST conversion, city mapping; refunds carry id suffix -R
CREATE TABLE typed AS SELECT regexp_replace(order_id,'-R$','') order_id, customer_id, store_id,
  CASE lower(trim(city)) WHEN 'bombay' THEN 'Mumbai' WHEN 'mumbai' THEN 'Mumbai' WHEN 'blr' THEN 'Bengaluru' WHEN 'bangalore' THEN 'Bengaluru' WHEN 'bengaluru' THEN 'Bengaluru' WHEN 'gurgaon' THEN 'Gurugram' WHEN 'gurugram' THEN 'Gurugram' WHEN 'hyd' THEN 'Hyderabad' WHEN 'hyderabad' THEN 'Hyderabad' END city,
  CASE WHEN created_at LIKE '%Z' THEN strptime(created_at,'%Y-%m-%dT%H:%M:%SZ') + INTERVAL 330 MINUTE ELSE strptime(created_at,'%Y-%m-%d %H:%M:%S') END ts,
  status, gmv::DOUBLE gmv, discount::DOUBLE discount, delivery_fee::DOUBLE fee, promised_minutes::INT promised,
  delivered_minutes::DOUBLE delivered, lower(is_test)='true' is_test FROM raw;
-- one row per order and status
CREATE TABLE dedup AS SELECT * FROM typed QUALIFY row_number() OVER (PARTITION BY order_id,status ORDER BY ts)=1;
CREATE TABLE refunds AS SELECT order_id, -sum(gmv) refund FROM dedup WHERE status='REFUNDED' AND NOT is_test GROUP BY 1;
-- refunds take the ORIGINAL order's time, not the refund row's
CREATE TABLE base AS SELECT d.*, coalesce(r.refund,0) refund, hour(ts) hr,
  CASE WHEN hour(ts)<4 THEN 'night' ELSE 'day' END band, ts>=TIMESTAMP '2026-09-28' since_launch,
  date_trunc('week',ts)::DATE AS week
  FROM dedup d LEFT JOIN refunds r USING(order_id) WHERE status='DELIVERED' AND NOT is_test;
-- night store cost: every night-enabled store x every night since launch
CREATE TABLE store_nights AS SELECT store_id, city, (DATE '2026-09-28' + i::INT) d, 2300.0 cost
  FROM stores, range(0,(SELECT max(ts::DATE) FROM base)-DATE '2026-09-28'+1) t(i) WHERE night_enabled;
CREATE TABLE fact AS SELECT b.*, e.experiment_group grp,
  0.22*(gmv-discount)+fee net_rev, c.rider_cost_per_order rider, 7.0 packaging,
  coalesce(s.cost/count(*) OVER (PARTITION BY b.store_id,b.ts::DATE,b.band),0) store_cost
  FROM base b JOIN cost c ON c.hour=b.hr LEFT JOIN exp e USING(customer_id)
  LEFT JOIN store_nights s ON b.band='night' AND s.store_id=b.store_id AND s.d=b.ts::DATE;
