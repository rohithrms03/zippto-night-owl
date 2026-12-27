-- Q1
SELECT count(*) delivered_orders FROM fact;
-- Q2
SELECT city, round(sum(gmv-refund),2) net_gmv FROM fact WHERE since_launch GROUP BY 1 ORDER BY 2 DESC;
-- Q3
SELECT round(100*avg((band='night')::INT),2) night_share_pct FROM fact WHERE since_launch;
-- Q4
SELECT band, round(avg(gmv),2) aov FROM fact WHERE since_launch GROUP BY 1 ORDER BY 1 DESC;
-- Q5
SELECT band, round(100*avg((delivered<=promised)::INT),2) on_time_pct FROM fact WHERE since_launch GROUP BY 1 ORDER BY 1 DESC;
-- Q6 (includes cost of store-nights with no orders)
WITH v AS (SELECT band, count(*) n, sum(net_rev-rider-packaging) m FROM fact WHERE since_launch GROUP BY 1)
SELECT band, round((m - CASE WHEN band='night' THEN (SELECT sum(cost) FROM store_nights) ELSE 0 END)/n,2) cm_per_order FROM v ORDER BY 1 DESC;
-- Q7
WITH v AS (SELECT city, count(*) n, sum(net_rev-rider-packaging) m FROM fact WHERE since_launch AND band='night' GROUP BY 1),
s AS (SELECT city, sum(cost) c FROM store_nights GROUP BY 1)
SELECT city, round((m-c)/n,2) night_cm_per_order FROM v JOIN s USING(city) ORDER BY 2;
-- Q8
SELECT round(100*avg((n>=2)::INT),2) repeat_pct, count(*) night_customers FROM (SELECT customer_id, count(*) n FROM fact WHERE since_launch AND band='night' GROUP BY 1);
-- Q9
SELECT band, round(100*sum(refund)/sum(gmv),3) refund_rate_pct FROM fact WHERE since_launch GROUP BY 1 ORDER BY 1 DESC;
-- Q10
SELECT (SELECT count(*) FROM typed)-(SELECT count(*) FROM dedup) duplicate_rows;
-- Q11
SELECT count(*) utc_rows FROM raw WHERE created_at LIKE '%Z';
-- Q12
WITH a AS (SELECT experiment_group g, count(*) users FROM exp GROUP BY 1),
o AS (SELECT grp g, count(*) n FROM fact WHERE since_launch AND band='night' GROUP BY 1),
r AS (SELECT g, users, n, n*1.0/users per_user FROM a JOIN o USING(g))
SELECT g, users, n night_orders, round(per_user,4) per_user, round(100*(per_user/(SELECT per_user FROM r WHERE g='control')-1),2) lift_pct FROM r ORDER BY g;
