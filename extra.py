story.append(PageBreak())
import duckdb, numpy as np
db=duckdb.connect(); db.execute(open('01_clean.sql').read()); one=lambda s:db.sql(s).fetchall()[0][0]
H("M1: counts before and after")
T([['Measure','Before','After']]+[[a,f"{one(b):,}",f"{one(c):,}"] for a,b,c in [
 ('All rows','select count(*) from raw','select count(*) from fact'),
 ('Delivered rows',"select count(*) from raw where status='DELIVERED'",'select count(*) from fact'),
 ('Duplicate extra rows','select (select count(*) from typed)-(select count(*) from dedup)','select count(*)-count(distinct order_id) from fact'),
 ('Test rows','select count(*) from typed where is_test','select count(*) from fact where is_test'),
 ('City spellings','select count(distinct city) from raw','select count(distinct city) from fact'),
 ('UTC-stamped rows',"select count(*) from raw where created_at like '%Z'",'select 0'),
 ('Negative GMV rows','select count(*) from raw where gmv::double<0','select count(*) from fact where gmv<0')]])
H("M2: margin build-up by hour band and city (Rs per order, since launch)")
q=p.assign(slot=np.select([p.hr<4,p.hr<12,p.hr<18,p.hr<22],['00-04','04-12','12-18','18-22'],'22-24'),goods=.22*(p.gmv-p.discount))
g=q.groupby(['slot','city'])[['gmv','discount','goods','fee','net_rev','rider','packaging','store_cost']].mean()
g['margin']=g.net_rev-g.rider-g.packaging-g.store_cost
T([['Hours','City','GMV','Discount','22% goods','Fee','Net rev','Rider','Pack','Store','Margin']]+[[a,b]+[f"{v:.1f}" for v in r] for (a,b),r in g.iterrows()])
H("M4: weekly lift in night orders per assigned user")
users=ex.experiment_group.value_counts(); rows=[['Week','Free','Control','Difference','95% CI']]
for w,d in n.groupby('week'):
    m={}; v={}
    for k in ['free_delivery','control']:
        c=d[d.grp==k].groupby('customer_id').size(); N=users[k]; m[k]=c.sum()/N; v[k]=((c**2).sum()/N-m[k]**2)/N
    df=m['free_delivery']-m['control']; e=1.96*np.sqrt(sum(v.values()))
    rows.append([str(w)[:10],f"{m['free_delivery']:.4f}",f"{m['control']:.4f}",f"{df:.4f}",f"{df-e:.4f} to {df+e:.4f}"])
T(rows)
