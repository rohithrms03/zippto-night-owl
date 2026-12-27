# Answer table

## Q1
```
 delivered_orders
           316981
```
```sql
SELECT count(*) delivered_orders FROM fact;
```

## Q2
```
     city     net_gmv
Bengaluru 32123771.74
   Mumbai 29164027.49
 Gurugram 17017372.66
Hyderabad 16815852.52
```
```sql
SELECT city, round(sum(gmv-refund),2) net_gmv FROM fact WHERE since_launch GROUP BY 1 ORDER BY 2 DESC;
```

## Q3
```
 night_share_pct
           16.89
```
```sql
SELECT round(100*avg((band='night')::INT),2) night_share_pct FROM fact WHERE since_launch;
```

## Q4
```
 band    aov
night 475.08
  day 575.30
```
```sql
SELECT band, round(avg(gmv),2) aov FROM fact WHERE since_launch GROUP BY 1 ORDER BY 1 DESC;
```

## Q5
```
 band  on_time_pct
night        80.31
  day        66.58
```
```sql
SELECT band, round(100*avg((delivered<=promised)::INT),2) on_time_pct FROM fact WHERE since_launch GROUP BY 1 ORDER BY 1 DESC;
```

## Q6
```
 band  cm_per_order
night        -21.52
  day         97.17
```
```sql
WITH v AS (SELECT band, count(*) n, sum(net_rev-rider-packaging) m FROM fact WHERE since_launch GROUP BY 1)
SELECT band, round((m - CASE WHEN band='night' THEN (SELECT sum(cost) FROM store_nights) ELSE 0 END)/n,2) cm_per_order FROM v ORDER BY 1 DESC;
```

## Q7
```
     city  night_cm_per_order
Hyderabad              -52.14
 Gurugram              -50.65
   Mumbai               -9.41
Bengaluru               -1.77
```
```sql
WITH v AS (SELECT city, count(*) n, sum(net_rev-rider-packaging) m FROM fact WHERE since_launch AND band='night' GROUP BY 1),
s AS (SELECT city, sum(cost) c FROM store_nights GROUP BY 1)
SELECT city, round((m-c)/n,2) night_cm_per_order FROM v JOIN s USING(city) ORDER BY 2;
```

## Q8
```
 repeat_pct  night_customers
      85.72             8968
```
```sql
SELECT round(100*avg((n>=2)::INT),2) repeat_pct, count(*) night_customers FROM (SELECT customer_id, count(*) n FROM fact WHERE since_launch AND band='night' GROUP BY 1);
```

## Q9
```
 band  refund_rate_pct
night            2.719
  day            1.810
```
```sql
SELECT band, round(100*sum(refund)/sum(gmv),3) refund_rate_pct FROM fact WHERE since_launch GROUP BY 1 ORDER BY 1 DESC;
```

## Q10
```
 duplicate_rows
           3702
```
```sql
SELECT (SELECT count(*) FROM typed)-(SELECT count(*) FROM dedup) duplicate_rows;
```

## Q11
```
 utc_rows
   102224
```
```sql
SELECT count(*) utc_rows FROM raw WHERE created_at LIKE '%Z';
```

## Q12
```
            g  users  night_orders  per_user  lift_pct
      control  20902         13589    0.6501      0.00
free_delivery  21098         15754    0.7467     14.85
```
```sql
WITH a AS (SELECT experiment_group g, count(*) users FROM exp GROUP BY 1),
o AS (SELECT grp g, count(*) n FROM fact WHERE since_launch AND band='night' GROUP BY 1),
r AS (SELECT g, users, n, n*1.0/users per_user FROM a JOIN o USING(g))
SELECT g, users, n night_orders, round(per_user,4) per_user, round(100*(per_user/(SELECT per_user FROM r WHERE g='control')-1),2) lift_pct FROM r ORDER BY g;
```
