import streamlit as st, random
def background():
    st.markdown("""<style>
.stApp{background:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A//www.w3.org/2000/svg%22%20viewBox%3D%220%200%201600%201000%22%3E%3Cg%20stroke%3D%22%238ea0ff%22%20stroke-width%3D%221%22%20opacity%3D%22.09%22%3E%3Cpath%20d%3D%22M0%200V1000%22/%3E%3Cpath%20d%3D%22M100%200V1000%22/%3E%3Cpath%20d%3D%22M200%200V1000%22/%3E%3Cpath%20d%3D%22M300%200V1000%22/%3E%3Cpath%20d%3D%22M400%200V1000%22/%3E%3Cpath%20d%3D%22M500%200V1000%22/%3E%3Cpath%20d%3D%22M600%200V1000%22/%3E%3Cpath%20d%3D%22M700%200V1000%22/%3E%3Cpath%20d%3D%22M800%200V1000%22/%3E%3Cpath%20d%3D%22M900%200V1000%22/%3E%3Cpath%20d%3D%22M1000%200V1000%22/%3E%3Cpath%20d%3D%22M1100%200V1000%22/%3E%3Cpath%20d%3D%22M1200%200V1000%22/%3E%3Cpath%20d%3D%22M1300%200V1000%22/%3E%3Cpath%20d%3D%22M1400%200V1000%22/%3E%3Cpath%20d%3D%22M1500%200V1000%22/%3E%3Cpath%20d%3D%22M0%200H1600%22/%3E%3Cpath%20d%3D%22M0%20100H1600%22/%3E%3Cpath%20d%3D%22M0%20200H1600%22/%3E%3Cpath%20d%3D%22M0%20300H1600%22/%3E%3Cpath%20d%3D%22M0%20400H1600%22/%3E%3Cpath%20d%3D%22M0%20500H1600%22/%3E%3Cpath%20d%3D%22M0%20600H1600%22/%3E%3Cpath%20d%3D%22M0%20700H1600%22/%3E%3Cpath%20d%3D%22M0%20800H1600%22/%3E%3Cpath%20d%3D%22M0%20900H1600%22/%3E%3C/g%3E%3Cpath%20d%3D%22M700%20400%20H400%20V600%20H700%20V500%22%20fill%3D%22none%22%20stroke%3D%22%238b7cf6%22%20stroke-width%3D%222%22%20opacity%3D%22.28%22/%3E%3Ccircle%20cx%3D%22700%22%20cy%3D%22500%22%20r%3D%226%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.7%22/%3E%3Ccircle%20cx%3D%22700%22%20cy%3D%22500%22%20r%3D%2215%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.15%22/%3E%3Cpath%20d%3D%22M200%20100%20H-100%20V300%20H100%20V100%22%20fill%3D%22none%22%20stroke%3D%22%238b7cf6%22%20stroke-width%3D%222%22%20opacity%3D%22.28%22/%3E%3Ccircle%20cx%3D%22100%22%20cy%3D%22100%22%20r%3D%226%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.7%22/%3E%3Ccircle%20cx%3D%22100%22%20cy%3D%22100%22%20r%3D%2215%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.15%22/%3E%3Cpath%20d%3D%22M700%20800%20H900%20V900%20H700%20V700%22%20fill%3D%22none%22%20stroke%3D%22%238b7cf6%22%20stroke-width%3D%222%22%20opacity%3D%22.28%22/%3E%3Ccircle%20cx%3D%22700%22%20cy%3D%22700%22%20r%3D%226%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.7%22/%3E%3Ccircle%20cx%3D%22700%22%20cy%3D%22700%22%20r%3D%2215%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.15%22/%3E%3Cpath%20d%3D%22M800%20300%20H500%20V400%20H700%20V300%22%20fill%3D%22none%22%20stroke%3D%22%238b7cf6%22%20stroke-width%3D%222%22%20opacity%3D%22.28%22/%3E%3Ccircle%20cx%3D%22700%22%20cy%3D%22300%22%20r%3D%226%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.7%22/%3E%3Ccircle%20cx%3D%22700%22%20cy%3D%22300%22%20r%3D%2215%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.15%22/%3E%3Cpath%20d%3D%22M500%20400%20H700%20V500%20H400%20V600%22%20fill%3D%22none%22%20stroke%3D%22%238b7cf6%22%20stroke-width%3D%222%22%20opacity%3D%22.28%22/%3E%3Ccircle%20cx%3D%22400%22%20cy%3D%22600%22%20r%3D%226%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.7%22/%3E%3Ccircle%20cx%3D%22400%22%20cy%3D%22600%22%20r%3D%2215%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.15%22/%3E%3Cpath%20d%3D%22M1200%20800%20H1000%20V700%20H800%20V900%22%20fill%3D%22none%22%20stroke%3D%22%238b7cf6%22%20stroke-width%3D%222%22%20opacity%3D%22.28%22/%3E%3Ccircle%20cx%3D%22800%22%20cy%3D%22900%22%20r%3D%226%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.7%22/%3E%3Ccircle%20cx%3D%22800%22%20cy%3D%22900%22%20r%3D%2215%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.15%22/%3E%3Cpath%20d%3D%22M800%20100%20H1000%20V-100%20H1200%20V0%22%20fill%3D%22none%22%20stroke%3D%22%238b7cf6%22%20stroke-width%3D%222%22%20opacity%3D%22.28%22/%3E%3Ccircle%20cx%3D%221200%22%20cy%3D%220%22%20r%3D%226%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.7%22/%3E%3Ccircle%20cx%3D%221200%22%20cy%3D%220%22%20r%3D%2215%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.15%22/%3E%3Cpath%20d%3D%22M600%20600%20H900%20V700%20H1200%20V900%22%20fill%3D%22none%22%20stroke%3D%22%232dd4bf%22%20stroke-width%3D%222%22%20opacity%3D%22.28%22/%3E%3Ccircle%20cx%3D%221200%22%20cy%3D%22900%22%20r%3D%226%22%20fill%3D%22%232dd4bf%22%20opacity%3D%22.7%22/%3E%3Ccircle%20cx%3D%221200%22%20cy%3D%22900%22%20r%3D%2215%22%20fill%3D%22%232dd4bf%22%20opacity%3D%22.15%22/%3E%3Cpath%20d%3D%22M500%20300%20H700%20V400%20H400%20V200%22%20fill%3D%22none%22%20stroke%3D%22%232dd4bf%22%20stroke-width%3D%222%22%20opacity%3D%22.28%22/%3E%3Ccircle%20cx%3D%22400%22%20cy%3D%22200%22%20r%3D%226%22%20fill%3D%22%232dd4bf%22%20opacity%3D%22.7%22/%3E%3Ccircle%20cx%3D%22400%22%20cy%3D%22200%22%20r%3D%2215%22%20fill%3D%22%232dd4bf%22%20opacity%3D%22.15%22/%3E%3Cpath%20d%3D%22M100%20700%20H300%20V900%20H500%20V800%22%20fill%3D%22none%22%20stroke%3D%22%232dd4bf%22%20stroke-width%3D%222%22%20opacity%3D%22.28%22/%3E%3Ccircle%20cx%3D%22500%22%20cy%3D%22800%22%20r%3D%226%22%20fill%3D%22%232dd4bf%22%20opacity%3D%22.7%22/%3E%3Ccircle%20cx%3D%22500%22%20cy%3D%22800%22%20r%3D%2215%22%20fill%3D%22%232dd4bf%22%20opacity%3D%22.15%22/%3E%3Cpath%20d%3D%22M600%20100%20H900%20V0%20H1200%20V100%22%20fill%3D%22none%22%20stroke%3D%22%232dd4bf%22%20stroke-width%3D%222%22%20opacity%3D%22.28%22/%3E%3Ccircle%20cx%3D%221200%22%20cy%3D%22100%22%20r%3D%226%22%20fill%3D%22%232dd4bf%22%20opacity%3D%22.7%22/%3E%3Ccircle%20cx%3D%221200%22%20cy%3D%22100%22%20r%3D%2215%22%20fill%3D%22%232dd4bf%22%20opacity%3D%22.15%22/%3E%3Cpath%20d%3D%22M500%20500%20H800%20V600%20H600%20V700%22%20fill%3D%22none%22%20stroke%3D%22%232dd4bf%22%20stroke-width%3D%222%22%20opacity%3D%22.28%22/%3E%3Ccircle%20cx%3D%22600%22%20cy%3D%22700%22%20r%3D%226%22%20fill%3D%22%232dd4bf%22%20opacity%3D%22.7%22/%3E%3Ccircle%20cx%3D%22600%22%20cy%3D%22700%22%20r%3D%2215%22%20fill%3D%22%232dd4bf%22%20opacity%3D%22.15%22/%3E%3C/svg%3E") center/cover fixed,linear-gradient(135deg,#0a0e1f,#131c42 55%,#08262e)}
[data-testid="stHeader"]{background:transparent}
.block-container{max-width:1100px;padding-top:12vh}
[data-testid="stForm"]{background:#15182b;border:1px solid #2b2f4d;border-radius:14px;padding:28px;box-shadow:0 20px 50px #0007;animation:up .6s ease}
.brand{animation:up .6s ease;padding-right:40px}
.brand h1{font-size:2.6rem;line-height:1.15;margin:28px 0 14px}.brand p{color:#a9acc7;font-size:1.05rem}
.brand li{color:#d5d7ea;margin:10px 0}
@keyframes up{from{opacity:0;transform:translateY(16px)}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}
</style>""",unsafe_allow_html=True)
import streamlit as st, json, hashlib, os, re
DB='users.json'   # demo storage: resets when a cloud app restarts
def load():
    try: return json.load(open(DB))
    except (OSError,ValueError): return {}
def save(u): json.dump(u,open(DB,'w'))
def hashed(pw,salt): return hashlib.pbkdf2_hmac('sha256',pw.encode(),bytes.fromhex(salt),200_000).hex()
def make(name,pw):
    salt=os.urandom(16).hex(); return {'name':name,'salt':salt,'hash':hashed(pw,salt),'role':'Analyst','city':'Bengaluru'}
def check(u,pw): return u is not None and hashed(pw,u['salt'])==u['hash']
def login_page():
    users=load()
    if 'demo@zippto.com' not in users: users['demo@zippto.com']=make('Demo User','nightowl123'); save(users)
    left,mid=st.columns([1.2,1],gap='large',vertical_alignment='center')
    logo='<svg width="40" height="40" viewBox="0 0 24 24" style="vertical-align:middle;margin-right:10px"><rect width="24" height="24" rx="6" fill="#6d5ef0"/><path d="M15.5 14.5A6 6 0 0 1 9.5 5.6 6.5 6.5 0 1 0 18 14a6 6 0 0 1-2.5.5z" fill="#fff"/></svg>'
    left.markdown(f'<div class="brand">{logo}<b>Zippto Night Owl</b><h1>Night delivery,<br>measured in full.</h1><p>Analytics for the midnight to 4 AM service across four cities.</p><ul><li>Unit economics by city and hour</li><li>Free-delivery experiment readout</li><li>Demand forecast and data assistant</li></ul></div>',unsafe_allow_html=True)
    with mid:
        st.markdown("### Welcome back"); st.caption("Version 2.0")
        signin,signup=st.tabs(["Sign in","Sign up"])
        with signin, st.form('in'):
            e=st.text_input("Email").strip().lower(); p=st.text_input("Password",type="password")
            if st.form_submit_button("Sign in",type="primary",width='stretch'):
                if check(users.get(e),p): st.session_state.user=e; st.rerun()
                else: st.error("Wrong email or password.")
            st.caption("Demo: demo@zippto.com / nightowl123")
        with signup, st.form('up'):
            n=st.text_input("Full name").strip(); e=st.text_input("Email ",placeholder="you@example.com").strip().lower()
            p=st.text_input("Password (8+ characters)",type="password"); c=st.text_input("Confirm password",type="password")
            if st.form_submit_button("Create account",type="primary",width='stretch'):
                if not n or not re.fullmatch(r'[^@\s]+@[^@\s]+\.[^@\s]+',e): st.error("Enter your name and a valid email.")
                elif e in users: st.error("That email already has an account.")
                elif len(p)<8 or p!=c: st.error("Passwords must match and have 8+ characters.")
                else: users[e]=make(n,p); save(users); st.session_state.user=e; st.rerun()
def profile_page(email):
    users=load(); u=users[email]
    st.subheader(f"👤 {u['name']}"); st.caption(email)
    with st.form('profile'):
        n=st.text_input("Name",u['name']); r=st.text_input("Role",u['role']); city=st.selectbox("Home city",['Bengaluru','Mumbai','Gurugram','Hyderabad'],index=['Bengaluru','Mumbai','Gurugram','Hyderabad'].index(u['city']))
        if st.form_submit_button("Save profile"): u.update(name=n.strip() or u['name'],role=r,city=city); save(users); st.success("Saved.")
    with st.form('pw',clear_on_submit=True):
        old=st.text_input("Current password",type="password"); new=st.text_input("New password",type="password")
        if st.form_submit_button("Change password"):
            if check(u,old) and len(new)>=8:
                u.update({k:v for k,v in make(u['name'],new).items() if k in ('salt','hash')}); save(users); st.success("Password changed.")
            else: st.error("Check your current password; the new one needs 8+ characters.")
import numpy as np, pandas as pd, plotly.graph_objects as go, plotly.express as px
CITIES=['Bengaluru','Mumbai','Gurugram','Hyderabad']; LAUNCH=pd.Timestamp('2026-09-28')
GREEN,RED,INDIGO='#34d399','#fb7185','#818cf8'
st.set_page_config(page_title="Zippto Night Owl",page_icon=":material/nightlight:",layout="wide")
st.markdown("""<style>.stApp{background:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A//www.w3.org/2000/svg%22%20viewBox%3D%220%200%201600%201000%22%3E%3Cg%20stroke%3D%22%238ea0ff%22%20stroke-width%3D%221%22%20opacity%3D%22.09%22%3E%3Cpath%20d%3D%22M0%200V1000%22/%3E%3Cpath%20d%3D%22M100%200V1000%22/%3E%3Cpath%20d%3D%22M200%200V1000%22/%3E%3Cpath%20d%3D%22M300%200V1000%22/%3E%3Cpath%20d%3D%22M400%200V1000%22/%3E%3Cpath%20d%3D%22M500%200V1000%22/%3E%3Cpath%20d%3D%22M600%200V1000%22/%3E%3Cpath%20d%3D%22M700%200V1000%22/%3E%3Cpath%20d%3D%22M800%200V1000%22/%3E%3Cpath%20d%3D%22M900%200V1000%22/%3E%3Cpath%20d%3D%22M1000%200V1000%22/%3E%3Cpath%20d%3D%22M1100%200V1000%22/%3E%3Cpath%20d%3D%22M1200%200V1000%22/%3E%3Cpath%20d%3D%22M1300%200V1000%22/%3E%3Cpath%20d%3D%22M1400%200V1000%22/%3E%3Cpath%20d%3D%22M1500%200V1000%22/%3E%3Cpath%20d%3D%22M0%200H1600%22/%3E%3Cpath%20d%3D%22M0%20100H1600%22/%3E%3Cpath%20d%3D%22M0%20200H1600%22/%3E%3Cpath%20d%3D%22M0%20300H1600%22/%3E%3Cpath%20d%3D%22M0%20400H1600%22/%3E%3Cpath%20d%3D%22M0%20500H1600%22/%3E%3Cpath%20d%3D%22M0%20600H1600%22/%3E%3Cpath%20d%3D%22M0%20700H1600%22/%3E%3Cpath%20d%3D%22M0%20800H1600%22/%3E%3Cpath%20d%3D%22M0%20900H1600%22/%3E%3C/g%3E%3Cpath%20d%3D%22M700%20400%20H400%20V600%20H700%20V500%22%20fill%3D%22none%22%20stroke%3D%22%238b7cf6%22%20stroke-width%3D%222%22%20opacity%3D%22.28%22/%3E%3Ccircle%20cx%3D%22700%22%20cy%3D%22500%22%20r%3D%226%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.7%22/%3E%3Ccircle%20cx%3D%22700%22%20cy%3D%22500%22%20r%3D%2215%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.15%22/%3E%3Cpath%20d%3D%22M200%20100%20H-100%20V300%20H100%20V100%22%20fill%3D%22none%22%20stroke%3D%22%238b7cf6%22%20stroke-width%3D%222%22%20opacity%3D%22.28%22/%3E%3Ccircle%20cx%3D%22100%22%20cy%3D%22100%22%20r%3D%226%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.7%22/%3E%3Ccircle%20cx%3D%22100%22%20cy%3D%22100%22%20r%3D%2215%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.15%22/%3E%3Cpath%20d%3D%22M700%20800%20H900%20V900%20H700%20V700%22%20fill%3D%22none%22%20stroke%3D%22%238b7cf6%22%20stroke-width%3D%222%22%20opacity%3D%22.28%22/%3E%3Ccircle%20cx%3D%22700%22%20cy%3D%22700%22%20r%3D%226%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.7%22/%3E%3Ccircle%20cx%3D%22700%22%20cy%3D%22700%22%20r%3D%2215%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.15%22/%3E%3Cpath%20d%3D%22M800%20300%20H500%20V400%20H700%20V300%22%20fill%3D%22none%22%20stroke%3D%22%238b7cf6%22%20stroke-width%3D%222%22%20opacity%3D%22.28%22/%3E%3Ccircle%20cx%3D%22700%22%20cy%3D%22300%22%20r%3D%226%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.7%22/%3E%3Ccircle%20cx%3D%22700%22%20cy%3D%22300%22%20r%3D%2215%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.15%22/%3E%3Cpath%20d%3D%22M500%20400%20H700%20V500%20H400%20V600%22%20fill%3D%22none%22%20stroke%3D%22%238b7cf6%22%20stroke-width%3D%222%22%20opacity%3D%22.28%22/%3E%3Ccircle%20cx%3D%22400%22%20cy%3D%22600%22%20r%3D%226%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.7%22/%3E%3Ccircle%20cx%3D%22400%22%20cy%3D%22600%22%20r%3D%2215%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.15%22/%3E%3Cpath%20d%3D%22M1200%20800%20H1000%20V700%20H800%20V900%22%20fill%3D%22none%22%20stroke%3D%22%238b7cf6%22%20stroke-width%3D%222%22%20opacity%3D%22.28%22/%3E%3Ccircle%20cx%3D%22800%22%20cy%3D%22900%22%20r%3D%226%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.7%22/%3E%3Ccircle%20cx%3D%22800%22%20cy%3D%22900%22%20r%3D%2215%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.15%22/%3E%3Cpath%20d%3D%22M800%20100%20H1000%20V-100%20H1200%20V0%22%20fill%3D%22none%22%20stroke%3D%22%238b7cf6%22%20stroke-width%3D%222%22%20opacity%3D%22.28%22/%3E%3Ccircle%20cx%3D%221200%22%20cy%3D%220%22%20r%3D%226%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.7%22/%3E%3Ccircle%20cx%3D%221200%22%20cy%3D%220%22%20r%3D%2215%22%20fill%3D%22%238b7cf6%22%20opacity%3D%22.15%22/%3E%3Cpath%20d%3D%22M600%20600%20H900%20V700%20H1200%20V900%22%20fill%3D%22none%22%20stroke%3D%22%232dd4bf%22%20stroke-width%3D%222%22%20opacity%3D%22.28%22/%3E%3Ccircle%20cx%3D%221200%22%20cy%3D%22900%22%20r%3D%226%22%20fill%3D%22%232dd4bf%22%20opacity%3D%22.7%22/%3E%3Ccircle%20cx%3D%221200%22%20cy%3D%22900%22%20r%3D%2215%22%20fill%3D%22%232dd4bf%22%20opacity%3D%22.15%22/%3E%3Cpath%20d%3D%22M500%20300%20H700%20V400%20H400%20V200%22%20fill%3D%22none%22%20stroke%3D%22%232dd4bf%22%20stroke-width%3D%222%22%20opacity%3D%22.28%22/%3E%3Ccircle%20cx%3D%22400%22%20cy%3D%22200%22%20r%3D%226%22%20fill%3D%22%232dd4bf%22%20opacity%3D%22.7%22/%3E%3Ccircle%20cx%3D%22400%22%20cy%3D%22200%22%20r%3D%2215%22%20fill%3D%22%232dd4bf%22%20opacity%3D%22.15%22/%3E%3Cpath%20d%3D%22M100%20700%20H300%20V900%20H500%20V800%22%20fill%3D%22none%22%20stroke%3D%22%232dd4bf%22%20stroke-width%3D%222%22%20opacity%3D%22.28%22/%3E%3Ccircle%20cx%3D%22500%22%20cy%3D%22800%22%20r%3D%226%22%20fill%3D%22%232dd4bf%22%20opacity%3D%22.7%22/%3E%3Ccircle%20cx%3D%22500%22%20cy%3D%22800%22%20r%3D%2215%22%20fill%3D%22%232dd4bf%22%20opacity%3D%22.15%22/%3E%3Cpath%20d%3D%22M600%20100%20H900%20V0%20H1200%20V100%22%20fill%3D%22none%22%20stroke%3D%22%232dd4bf%22%20stroke-width%3D%222%22%20opacity%3D%22.28%22/%3E%3Ccircle%20cx%3D%221200%22%20cy%3D%22100%22%20r%3D%226%22%20fill%3D%22%232dd4bf%22%20opacity%3D%22.7%22/%3E%3Ccircle%20cx%3D%221200%22%20cy%3D%22100%22%20r%3D%2215%22%20fill%3D%22%232dd4bf%22%20opacity%3D%22.15%22/%3E%3Cpath%20d%3D%22M500%20500%20H800%20V600%20H600%20V700%22%20fill%3D%22none%22%20stroke%3D%22%232dd4bf%22%20stroke-width%3D%222%22%20opacity%3D%22.28%22/%3E%3Ccircle%20cx%3D%22600%22%20cy%3D%22700%22%20r%3D%226%22%20fill%3D%22%232dd4bf%22%20opacity%3D%22.7%22/%3E%3Ccircle%20cx%3D%22600%22%20cy%3D%22700%22%20r%3D%2215%22%20fill%3D%22%232dd4bf%22%20opacity%3D%22.15%22/%3E%3C/svg%3E") center/cover fixed,linear-gradient(135deg,#0a0e1f,#131c42 55%,#08262e)}
[data-testid='stSidebar'],[data-testid='stSidebarCollapsedControl']{display:none}
.block-container{max-width:1400px;padding-top:2.5rem}
.card{background:#171937e6;border:1px solid #3d3f7a;border-radius:14px;padding:14px 18px;margin-bottom:12px;box-shadow:0 6px 18px #0005}
.card small{opacity:.7}.card h2{margin:0;padding:0;font-size:1.6rem}</style>""",unsafe_allow_html=True)
if st.session_state.get('user') not in load(): background(); login_page(); st.stop()

@st.cache_data
def data():
    f=pd.read_csv('orders_clean_delivered.csv.gz',parse_dates=['ts'])
    f['band']=np.where(f.ts.dt.hour<4,'Night','Day'); f['hr']=f.ts.dt.hour
    f['week']=(f.ts.dt.normalize()-pd.Timestamp('2026-08-03')).dt.days//7+1
    e=pd.read_csv('experiment_assignment.csv')
    f['grp']=f.customer_id.map(e.set_index('customer_id').experiment_group)
    night=(f.band=='Night')&(f.ts>=LAUNCH)&f.night_store
    per=f.groupby([f.store_id,f.ts.dt.normalize(),night]).order_id.transform('size')
    f['store_cost']=np.where(night,2300/per,0)
    f['cm']=.22*(f.gmv-f.discount)+f.fee-f.rider-7-f.store_cost
    f['on_time']=f.delivered<=f.promised
    return f,e
full,exp=data(); since=full[full.ts>=LAUNCH]; night=since[since.band=='Night']

def simulate(stores,fee,lift=0.0,keep=0.5,mov=0):
    now=night.fee.mean(); demand=(1+.1485*(25-fee)/25)/(1+.1485*(25-now)/25)
    rows=[]
    for c in CITIES:
        o=night[(night.city==c)&(night.gmv>=mov)]; k=stores[c]
        n=len(o)*demand*(k/4+(1-k/4)*keep) if k else 0
        unit=(.22*(o.gmv*(1+lift)-o.discount)+fee-o.rider-7).mean() if len(o) else 0
        total=n*unit-k*56*2300
        rows.append((c,round(n),round(total),round(total/n,2) if n else 0.0))
    return pd.DataFrame(rows,columns=['City','Night orders','Total CM ₹','CM/order ₹'])
def by_city():
    g=night.groupby('city').cm.agg(['size','mean']).round(2)
    g['verdict']=['Keep (4-week test)' if m>-15 else 'Pause' for m in g['mean']]
    return g.sort_values('mean')
@st.cache_data
def weekly():
    size=exp.experiment_group.value_counts(); rows=[]
    for w,d in night.groupby('week'):
        m={}; v={}
        for k in size.index:
            c=d[d.grp==k].groupby('customer_id').size(); N=size[k]; m[k]=c.sum()/N; v[k]=((c**2).sum()/N-m[k]**2)/N
        base=m['control']; diff=m['free_delivery']-base; err=1.96*np.sqrt(sum(v.values()))
        rows.append((w,100*diff/base,100*(diff-err)/base,100*(diff+err)/base))
    return pd.DataFrame(rows,columns=['week','lift','lo','hi'])
def card(col,label,value,delta=None,good=True):
    d=f'<small style="color:{GREEN if good else RED};opacity:1">{delta}</small>' if delta else '<small>&nbsp;</small>'
    col.markdown(f'<div class="card"><small>{label}</small><h2>{value}</h2>{d}</div>',unsafe_allow_html=True)

head,quality,account=st.columns([6,1.6,1.4],vertical_alignment='center')
head.markdown("## :violet[:material/nightlight:] Zippto Night Owl\nNight delivery performance · Executive dashboard")
with quality.popover("Data quality",width='stretch'):
    st.markdown("1. 3,702 duplicate rows removed\n2. 917 test rows removed\n3. 102,224 UTC rows moved to IST\n4. City spellings mapped to 4 cities\n5. Refunds netted on the original order\n\n**AI catch:** the first refund check missed the `-R` suffix and reported 10,005 orphans. After stripping it: none.")
with account.popover(f"👤 {load()[st.session_state.user]['name']}",width='stretch'):
    st.caption(st.session_state.user)
    if st.button("My profile",width='stretch'): st.session_state.page='profile'; st.rerun()
    if st.button("Log out",width='stretch'): st.session_state.clear(); st.rerun()
if st.session_state.get('page')=='profile':
    if st.button("← Back to dashboard"): st.session_state.page='dash'; st.rerun()
    profile_page(st.session_state.user); st.stop()
with st.container(border=True):
    c1,c2=st.columns([3,2])
    cities=c1.pills("City",CITIES,selection_mode='multi',default=CITIES)
    w1,w2=c2.slider("Week number",1,16,(9,16))
    c3,c4,c5=st.columns([2,3,1.4],vertical_alignment='bottom')
    bands=c3.pills("Hour band",['Night','Day'],selection_mode='multi',default=['Night','Day'])
    grps=c4.pills("Experiment group",['free_delivery','control'],selection_mode='multi',default=['free_delivery','control'])
    f=full[full.city.isin(cities)&full.band.isin(bands)&full.week.between(w1,w2)&full.grp.isin(grps)]
    summary=f.groupby(['city','band']).agg(orders=('gmv','size'),gmv=('gmv','sum'),aov=('gmv','mean'),cm_per_order=('cm','mean'),on_time=('on_time','mean')).round(2)
    c5.download_button("⬇️ Export CSV",summary.to_csv(),"zippto_summary.csv","text/csv",width='stretch')
if f.empty: st.warning("No orders match these filters."); st.stop()
t0,t1,t2,t3,t4=st.tabs(["Report Builder","Executive Overview","Unit Economics & What-If","Experiment & Forecasts","Ask the Data"])

with t0:
    DIMS={'City':'city','Hour':'hr','Week':'week','Day/Night':'band','Experiment group':'grp','Store':'store_id'}
    METRICS=['Orders','GMV ₹','AOV ₹','Margin/order ₹','Total margin ₹','On-time %','Repeat %']
    TYPES=['Column','Bar','Line','Area','Pie','Donut','Treemap','Table']
    def measure(g,m):
        if m=='Orders': return g.size()
        if m=='GMV ₹': return g.gmv.sum()
        if m=='AOV ₹': return g.gmv.mean()
        if m=='Margin/order ₹': return g.cm.mean()
        if m=='Total margin ₹': return g.cm.sum()
        if m=='On-time %': return 100*g.on_time.mean()
        return g.customer_id.agg(lambda c:100*(c.value_counts()>=2).mean())
    defaults=[('Column','Margin/order ₹','City','Day/Night'),('Line','Orders','Week','Day/Night'),('Donut','GMV ₹','City','None'),('Area','On-time %','Hour','None'),('Bar','AOV ₹','City','None'),('Table','Total margin ₹','City','Day/Night')]
    count=st.slider("Number of visuals",1,6,4)
    for i in range(count):
        if i%2==0: cols=st.columns(2)
        with cols[i%2].container(border=True):
            kind0,m0,d0,c0=defaults[i]
            with st.popover("⚙️ Edit visual"):
                kind=st.selectbox("Visual type",TYPES,TYPES.index(kind0),key=f't{i}')
                m=st.selectbox("Value",METRICS,METRICS.index(m0),key=f'm{i}')
                d=st.selectbox("Axis",list(DIMS),list(DIMS).index(d0),key=f'd{i}')
                opts=['None']+[x for x in DIMS if x not in (d,'Store')]
                c=st.selectbox("Legend",opts,opts.index(c0) if c0 in opts else 0,key=f'c{i}')
            part=kind in ('Pie','Donut','Treemap')
            keys=[DIMS[d]]+([DIMS[c]] if c!='None' and kind not in ('Pie','Donut') else [])
            t=measure(f.groupby(keys),m).rename(m).reset_index()
            t[keys]=t[keys].astype(str)
            if d in ('Hour','Week'): t=t.sort_values(keys[0],key=lambda x:x.astype(int),kind='stable')
            title=f"{m} by {d}"
            if part and (m not in ('Orders','GMV ₹') or t[m].min()<0):
                st.caption("Pie, donut and treemap only suit totals (Orders or GMV), so this shows columns."); kind='Column'
            color=keys[1] if len(keys)>1 else None
            args=dict(x=keys[0],y=m,color=color,title=title)
            if kind=='Table':
                st.markdown(f"**{title}**"); st.dataframe(t,hide_index=True); continue
            if kind=='Column': fig=px.bar(t,barmode='group',**args)
            elif kind=='Bar': fig=px.bar(t,x=m,y=keys[0],color=color,orientation='h',barmode='group',title=title)
            elif kind=='Line': fig=px.line(t,markers=True,**args)
            elif kind=='Area': fig=px.area(t,**args)
            elif kind=='Treemap': fig=px.treemap(t,path=keys,values=m,title=title)
            else: fig=px.pie(t,names=keys[0],values=m,hole=.55 if kind=='Donut' else 0,title=title)
            if kind in ('Column','Line','Area'): fig.update_xaxes(type='category')
            fig.update_layout(height=340)
            st.plotly_chart(fig,key=f'v{i}')

with t1:
    main=f[f.band==('Night' if 'Night' in bands else 'Day')]; day=f[f.band=='Day']
    st.caption(f"Cards show {'night' if 'Night' in bands else 'day'} orders; arrows compare with day orders under the same filters.")
    if main.empty: st.warning("No orders for this band in the selection.")
    else:
        metrics=[("Orders",lambda d:len(d),'{:,.0f}'),("GMV ₹",lambda d:d.gmv.sum(),'{:,.0f}'),("AOV ₹",lambda d:d.gmv.mean(),'{:,.1f}'),
          ("Margin/order ₹",lambda d:d.cm.mean(),'{:,.2f}'),("Repeat %",lambda d:100*(d.customer_id.value_counts()>=2).mean(),'{:.1f}'),("On-time %",lambda d:100*d.on_time.mean(),'{:.1f}')]
        cols=st.columns(3)
        for i,(name,fn,fmt) in enumerate(metrics):
            v=fn(main); delta=None; diff=0
            if i>1 and 'Night' in bands and not day.empty:
                diff=v-fn(day); delta=f"{'▲' if diff>=0 else '▼'} {abs(diff):,.1f} vs day"
            card(cols[i%3],name,fmt.format(v),delta,diff>=0)
    for col,band in zip(st.columns(2),['Night','Day']):
        d=f[f.band==band]
        if d.empty: continue
        y=[.22*d.gmv.mean(),-.22*d.discount.mean(),d.fee.mean(),-d.rider.mean(),-7,-d.store_cost.mean()]
        fig=go.Figure(go.Waterfall(x=['22% of GMV','Discount','Fee','Rider','Packaging','Night store','CM'],y=y+[0],measure=['relative']*6+['total'],
            increasing={'marker':{'color':GREEN}},decreasing={'marker':{'color':RED}},totals={'marker':{'color':INDIGO}}))
        fig.update_layout(title=f"{band}: CM/order ₹{d.cm.mean():.2f}",height=360)
        col.plotly_chart(fig)
    st.subheader("City verdicts (night, since launch, all users)")
    for col,(c,r) in zip(st.columns(4),by_city().iterrows()):
        card(col,c,r.verdict,f"₹{r['mean']:.2f} per order",r['mean']>-15)
    st.caption("Rule of thumb, matching the CFO memo: keep on test above −₹15 per order, otherwise pause.")
    with st.expander("🔍 Drill down: city → store → orders"):
        st.dataframe(summary)
        c=st.selectbox("City ",sorted(f.city.unique())); d=f[f.city==c]
        s=st.selectbox("Store",sorted(d.store_id.unique())); d=d[d.store_id==s]
        st.dataframe(d[['order_id','ts','gmv','discount','fee','cm','on_time']].head(500))

with t2:
    heat=f.pivot_table(index='city',columns='hr',values='cm',aggfunc='mean')
    st.plotly_chart(px.imshow(heat.round(1),text_auto='.0f',color_continuous_scale='RdYlGn',color_continuous_midpoint=0,aspect='auto',title="CM/order ₹ by city and hour (IST)"))
    ids=night[night.night_store].store_id.unique()
    grid=pd.MultiIndex.from_product([ids,pd.date_range(LAUNCH,periods=56)])
    counts=night[night.night_store].groupby(['store_id',night.ts.dt.normalize()]).size().reindex(grid,fill_value=0)
    bins=pd.cut(counts,[-1,10,20,30,40,47,9999],labels=['0–10','11–20','21–30','31–40','41–47','48+']).value_counts(sort=False)
    st.plotly_chart(px.bar(x=bins.index.astype(str),y=bins.values,title="Store-nights by orders handled (break-even is about 47)",labels={'x':'Orders','y':'Store-nights'}))
    st.subheader("What-if simulator (8 weeks of night orders)")
    a,b,c,d=st.columns(4)
    fee=a.slider("Night delivery fee ₹",0,50,int(round(night.fee.mean()))); lift=b.slider("AOV lift %",0,30,0)/100
    mov=c.slider("Minimum order value ₹",0,500,0,50); keep=d.slider("Orders kept from closed stores %",0,100,50)/100
    stores={city:col.slider(f"{city} stores",0,4,4) for city,col in zip(CITIES,st.columns(4))}
    sim=simulate(stores,fee,lift,keep,mov); n=sim['Night orders'].sum(); tot=sim['Total CM ₹'].sum()
    x,y=st.columns(2); card(x,"Simulated CM/order",f"₹{tot/n:.2f}" if n else "No night orders",("Profitable" if tot>0 else "Loss-making") if n else None,tot>0); card(y,"8-week total",f"₹{tot:,.0f}")
    st.dataframe(sim,hide_index=True)
    st.caption("Assumptions, not forecasts: fee response is a straight line from the experiment's 8-week average lift (which faded); orders below the minimum are lost; AOV lift has no effect on demand.")

with t3:
    st.caption("Uses all users and cities, so the experiment comparison stays randomised.")
    w=weekly()
    fig=go.Figure([go.Scatter(x=w.week,y=w.hi,line={'width':0},showlegend=False),go.Scatter(x=w.week,y=w.lo,fill='tonexty',line={'width':0},name='95% CI (approx.)'),go.Scatter(x=w.week,y=w.lift,name='Lift %',line={'color':INDIGO,'width':3})])
    for i in (0,len(w)-1): fig.add_annotation(x=w.week[i],y=w.lift[i],text=f"Week {w.week[i]}: {w.lift[i]:.0f}%")
    fig.update_layout(title="Free-delivery lift in night orders per assigned user")
    st.plotly_chart(fig)
    users=set(night.customer_id)
    d=full[full.band=='Day']; d=d.assign(user=np.where(d.customer_id.isin(users),'Night users','Others'),period=np.where(d.ts>=LAUNCH,'Since launch','Before'))
    n_users={'Night users':len(users),'Others':len(exp)-len(users)}
    halo=d.groupby(['user','period']).size().reset_index(name='n'); halo['per user per week']=halo.n/halo.user.map(n_users)/8
    st.plotly_chart(px.bar(halo,x='user',y='per user per week',color='period',barmode='group',category_orders={'period':['Before','Since launch']},title="Day orders: night users vs others"))
    st.caption("Night users are self-selected, so this is descriptive, not causal.")
    daily=night.groupby(night.ts.dt.normalize()).size(); last=daily.tail(28); g=last.groupby(last.index.dayofweek)
    days=pd.date_range(daily.index.max()+pd.Timedelta(days=1),periods=28); fc=g.mean().loc[days.dayofweek].values
    fig=go.Figure([go.Scatter(x=daily.index,y=daily.values,name='Actual'),go.Scatter(x=days,y=fc,name='Forecast',line={'dash':'dash'})])
    fig.update_layout(title=f"4-week night demand forecast: about {fc.sum():,.0f} orders"); st.plotly_chart(fig)
    st.caption("Weekday average of the last 4 weeks. Not backtested.")

def context():
    two=simulate({**{c:4 for c in CITIES},'Hyderabad':2},int(round(night.fee.mean())))
    return (f"Night vs day since 28 Sep:\n{since.groupby('band')[['gmv','cm','on_time']].mean().round(2)}\nCity night CM/order and verdict:\n{by_city()}\n"
      f"City x hour band:\n{since.groupby(['city','band']).cm.agg(['size','mean']).round(2)}\nWeekly lift % with 95% CI:\n{weekly().round(1).to_string(index=False)}\n"
      f"Scenario, 2 Hyderabad stores closed, 50% of their orders kept (assumption):\n{two.to_string(index=False)}")
def secret(k,default=None):
    try: return st.secrets[k]
    except Exception: return os.getenv(k,default)
def fallback(q):
    q=q.lower()
    if 'close' in q:
        s=simulate({**{c:4 for c in CITIES},'Hyderabad':2},int(round(night.fee.mean()))).set_index('City').loc['Hyderabad']
        return f"Closing 2 Hyderabad stores, keeping half their orders (assumption): CM/order becomes ₹{s['CM/order ₹']:.2f}."
    if 'novelty' in q or 'free' in q:
        w=weekly(); return f"Yes, it looks like novelty: lift went from {w.lift.iloc[0]:.0f}% in week 9 to {w.lift.iloc[-1]:.0f}% in week 16."
    if 'city' in q or 'loses' in q:
        g=by_city(); return f"{g.index[0]} loses the most per night order: ₹{g['mean'].iloc[0]:.2f}."
    m=since.groupby('band').cm.mean(); return f"Contribution per order: night ₹{m['Night']:.2f}, day ₹{m['Day']:.2f}. Basic mode answers only a few topics."
def reply(q):
    key=secret('GEMINI_API_KEY')
    if not key: return fallback(q)
    try:
        from google import genai
        r=genai.Client(api_key=key).models.generate_content(model=secret('GEMINI_MODEL','gemini-3.1-flash-lite'),contents=q,
            config={'system_instruction':"Answer briefly using only this data (rupees). If it is not here, say so.\n"+context()})
        return r.text
    except Exception as e: return f"AI unavailable ({type(e).__name__}). Basic answer: {fallback(q)}"
with t4:
    st.caption("AI mode (Gemini). Check important numbers against the tabs." if secret('GEMINI_API_KEY') else "Basic mode: add GEMINI_API_KEY for AI answers.")
    starters=["Which city loses the most money at night?","What if we close 2 stores in Hyderabad?","Did free delivery have a novelty effect?","Are night orders profitable?"]
    asked=None
    for col,s in zip(st.columns(2)+st.columns(2),starters):
        if col.button(s): asked=s
    asked=st.chat_input("Ask about the data") or asked
    hist=st.session_state.setdefault('chat',[])
    if asked and len(hist)<40: hist+= [('user',asked),('assistant',reply(asked))]
    for role,msg in hist: st.chat_message(role).write(msg)
