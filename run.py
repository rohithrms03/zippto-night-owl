import duckdb, re, numpy as np, pandas as pd
from scipy import stats
db=duckdb.connect(); db.execute(open('01_clean.sql').read()); q=lambda s:db.sql(s).df()
qs=re.split(r'(?m)^-- (Q\d+).*\n',open('02_questions.sql').read())[1:]
out='# Answer table\n'
for k,s in zip(qs[::2],qs[1::2]):
    r=q(s); print(k,r.to_dict('records')); out+=f'\n## {k}\n```\n{r.to_string(index=False)}\n```\n```sql\n{s.strip()}\n```\n'
open('answers.md','w').write(out)
f=q('from fact'); f.to_parquet('fact.parquet'); q('from store_nights').to_parquet('store_nights.parquet')
print('counts',q("select (select count(*) from raw) raw,(select count(*) from typed where is_test) test,(select count(*) from typed where is_test)-(select count(*) from dedup where is_test) testdup,(select count(*) from raw where trim(city) not in ('Mumbai','Bengaluru','Gurugram','Hyderabad') or city<>trim(city)) city,(select count(*) from dedup where status='REFUNDED') ref,(select count(*) from dedup where status='CANCELLED') canc,(select sum(cost) from store_nights) sc,(select count(*) from store_nights) sn").to_dict('records'))
p=f[f.since_launch].copy(); p['var']=p.net_rev-p.rider-p.packaging; p['cm']=p['var']-p.store_cost
for c in ['net_rev','rider','packaging','var','refund']: print(c,p.groupby('band')[c].mean().round(2).to_dict())
sn=q('from store_nights'); n=p[p.band=='night']
ct=(n.groupby('city')['var'].sum()-sn.groupby('city').cost.sum())/n.groupby('city').size(); print('city',ct.round(2).to_dict(), n.groupby('city').size().to_dict())
print('hour',((p.groupby('hr').cm.sum()-pd.Series({h:0 for h in range(24)}))/p.groupby('hr').size()).round(1).to_dict())
print('orders per storenight',len(n)/len(sn),'breakeven',2300/n['var'].mean(),'refund-adj',((n['var']-.22*n.refund).sum()-sn.cost.sum())/len(n))
w=n.groupby('week').agg(o=('order_id','size'),v=('var','sum'));w['cm']=(w.v-16*7*2300)/w.o;print(w.round(1).to_string())
# experiment, user level
u=q('from exp').merge(q('from customers'),on='customer_id').set_index('customer_id')
pre=f[~f.since_launch].groupby('customer_id').agg(pre_orders=('order_id','size'),pre_gmv=('gmv','sum'))
ng=n.groupby('customer_id').agg(orders=('order_id','size'),gmv=('gmv','sum'),var=('var','sum'),cm=('cm','sum'),fee=('fee','sum'))
al=p.groupby('customer_id').agg(all_orders=('order_id','size'),all_var=('var','sum'))
dy=p[p.band=='day'].groupby('customer_id').size().rename('day_orders')
u=u.join([pre,ng,al,dy]).fillna({c:0 for c in ['pre_orders','pre_gmv','orders','gmv','var','cm','fee','all_orders','all_var','day_orders']}); u['conv']=(u.orders>0)*1.0
a=u[u.experiment_group=='free_delivery'];b=u[u.experiment_group=='control']
print('SRM p',stats.chisquare([len(a),len(b)]).pvalue,'city p',stats.chi2_contingency(pd.crosstab(u.city,u.experiment_group)).pvalue)
u['signup']=pd.to_datetime(u.signup_date).map(pd.Timestamp.toordinal); a=u[u.experiment_group=='free_delivery'];b=u[u.experiment_group=='control']
res=[]
def add(name,x,y,d,se):
    res.append(dict(metric=name,free=x,control=y,diff=d,lo=d-1.96*se,hi=d+1.96*se,p=2*stats.norm.sf(abs(d/se))))
for m in ['pre_orders','pre_gmv','signup','conv','orders','var','cm','day_orders','all_orders','all_var']:
    add(m,a[m].mean(),b[m].mean(),a[m].mean()-b[m].mean(),np.sqrt(a[m].var()/len(a)+b[m].var()/len(b)))
for nm,num in [('AOV','gmv'),('margin_per_night_order','var'),('fee_per_night_order','fee')]:
    r=[];v=[]
    for g in (a,b):
        R=g[num].sum()/g.orders.sum(); r.append(R); v.append((g[num]-R*g.orders).var()/len(g)/g.orders.mean()**2)
    add(nm,r[0],r[1],r[0]-r[1],np.sqrt(sum(v)))
res=pd.DataFrame(res);res.to_csv('experiment_results.csv',index=False);print(res.round(5).to_string(index=False))
size=u.experiment_group.value_counts()
wk=n.groupby(['week','grp']).size().unstack()/size; wk['lift']=100*(wk.free_delivery/wk.control-1);print(wk.round(4).to_string())
# bonus: difference-in-differences of daytime orders per week, night users vs rest
u['nu']=u.orders>0; pw=f[(~f.since_launch)&(f.band=='day')].groupby('customer_id').size()
u['pre_day']=pw.reindex(u.index).fillna(0); print('dayDiD per week',(u.groupby('nu')[['pre_day','day_orders']].mean()/8).round(4).to_dict())
# forecast: mean of last 4 weeks by weekday
d=n.groupby(n.ts.dt.normalize()).size(); last=d.tail(28); fc=last.groupby(last.index.dayofweek).mean()
print('last date',d.index.max(),'forecast week',fc.sum(),'sd wk',[int(d.iloc[i:i+7].sum()) for i in range(0,len(d),7)])
# clean delivered orders used by app.py
night_ids=pd.read_csv('stores.csv').query('night_enabled').store_id.astype(str)
f.assign(night_store=f.store_id.astype(str).isin(night_ids))[['order_id','customer_id','store_id','city','ts','gmv','discount','fee','refund','rider','promised','delivered','night_store']].to_csv('orders_clean_delivered.csv.gz',index=False)
