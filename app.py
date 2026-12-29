"""MET-LAB hybrid public/private interface demonstration. Fictional data only."""
import html
import streamlit as st

st.set_page_config(page_title='MET-LAB | Hybrid Knowledge Hub',page_icon='⚗️',layout='wide')
P=[
 ('DEMO-001','Gold Dissolution Demonstration','Hydrometallurgy','Ongoing','XRF, ICP','Illustrative dissolution investigation record.'),
 ('DEMO-002','Coin Blank Surface Investigation','Quality Investigation','Completed','Microscopy, SEM-EDS','Illustrative quality investigation workflow.'),
 ('DEMO-003','Process Water Monitoring Example','Water Analysis','Ongoing','pH, conductivity, ICP','Illustrative water monitoring records.'),
]
D=[
 ('Dissolution Study Outline','Report','DEMO-001','dissolution aqua regia','Fictional report outline.'),
 ('Hydrometallurgy Reading List','Article','DEMO-001','gold refining','Placeholder reading list.'),
 ('Surface Inspection Procedure Example','Procedure','DEMO-002','microscopy SEM-EDS','Fictional procedure structure, not an approved SOP.'),
 ('Coin Blank Investigation Summary','Report','DEMO-002','surface defects','Fictional investigation summary.'),
 ('Water Test Results Template','Result','DEMO-003','pH conductivity','Fictional results template without measurements.'),
]
st.markdown('''<style>
.stApp{background:#f4f7fb;color:#14283d}.block-container{padding-top:1.6rem;max-width:1220px}
[data-testid="stSidebar"]{background:#12243e}[data-testid="stSidebar"] *{color:#eaf3f8!important}
[data-testid="stSidebar"] [role="radiogroup"] label{padding:7px;border-radius:8px}
[data-testid="stMetric"]{background:#fff;border:1px solid #e0e8ee;border-radius:14px;padding:17px}
[data-testid="stMetricValue"]{color:#087f82}
.hero{background:linear-gradient(110deg,#10243d,#145b70 72%,#087f82);color:white;border-radius:19px;padding:32px;margin-bottom:23px}
.hero h1{color:#fff;font-size:2rem;margin:8px 0}.hero p{color:#d7f0f0;margin:0}
.tag{color:#86e5d9;font-size:.75rem;letter-spacing:.15em;font-weight:800}
.badge{display:inline-block;background:#e4f5f1;color:#087f82;border-radius:50px;padding:5px 11px;font-size:.77rem;font-weight:700}
.card{background:white;border:1px solid #e0e8ee;border-radius:14px;padding:19px;margin:10px 0}
.card h4{color:#12243e;margin:9px 0}.card p{color:#617489;margin:0 0 9px}.meta{font-size:.78rem;color:#75899b}
@media(max-width:640px){.hero{padding:22px}.hero h1{font-size:1.55rem}}
</style>''',unsafe_allow_html=True)
def e(v):return html.escape(str(v),quote=True)
def hero(label,title,subtitle):
 st.markdown(f'<div class="hero"><span class="tag">{e(label)}</span><h1>{e(title)}</h1><p>{e(subtitle)}</p></div>',unsafe_allow_html=True)
def card(title,desc,tag,meta=''):
 st.markdown(f'<div class="card"><span class="badge">{e(tag)}</span><h4>{e(title)}</h4><p>{e(desc)}</p><span class="meta">{e(meta)}</span></div>',unsafe_allow_html=True)
st.sidebar.markdown('### ⚗️ MET-LAB')
st.sidebar.caption('HYBRID KNOWLEDGE HUB')
st.sidebar.divider()
page=st.sidebar.radio('PUBLIC LIBRARY',['Home','Public Projects','Public Documents','About','Department Access'])
st.sidebar.divider()
st.sidebar.caption('Public pages contain fictional demonstration records only.')

if page=='Home':
 hero('METALLURGICAL KNOWLEDGE','One hub. Two access levels.','Public technical knowledge and a future secure departmental workspace, clearly separated.')
 a,b,c=st.columns(3)
 a.metric('Example public projects',len(P));b.metric('Example public records',len(D));c.metric('Private records exposed',0)
 st.subheader('Explore the hub')
 left,right=st.columns(2)
 with left:
  card('Public Knowledge Library','Browse educational metallurgical examples, references and public demonstrations.','Open access','No sign-in required')
 with right:
  card('Private Department Workspace','Designed for internal investigations, controlled procedures and authorised employees.','Restricted access','Microsoft Entra ID required')
 st.subheader('Featured demonstration projects')
 for pid,title,cat,status,tech,desc in P:card(title,desc,status,f'{pid} · {cat} · {tech}')
elif page=='Public Projects':
 hero('PUBLIC PROJECTS','Explore Demonstrations','Illustrative project collections, with no real laboratory records.')
 selected=st.selectbox('Choose a project',[p[0]+' | '+p[1] for p in P])
 p=next(p for p in P if selected.startswith(p[0]))
 card(p[1],p[5],p[3],f'{p[0]} · {p[2]} · {p[4]}')
 st.subheader('Linked example records')
 for title,kind,pid,keys,desc in D:
  if pid==p[0]:card(title,desc,kind,keys)
elif page=='Public Documents':
 hero('PUBLIC DOCUMENTS','Knowledge Library','Search fictional report summaries, article references and procedure examples.')
 q=st.text_input('Search',placeholder='Try: dissolution, SEM-EDS, water')
 a,b=st.columns(2)
 with a:kind=st.selectbox('Document type',['All','Report','Article','Procedure','Result'])
 with b:project=st.selectbox('Project',['All']+[p[0] for p in P])
 found=[d for d in D if (kind=='All' or d[1]==kind) and (project=='All' or d[2]==project) and q.casefold() in ' '.join(d).casefold()]
 st.caption(f'{len(found)} example records found')
 for title,typ,pid,keys,desc in found:card(title,desc,typ,f'{pid} · {keys}')
 if not found:st.info('No matches. Try a different search.')
elif page=='About':
 hero('ABOUT THE PLATFORM','Public and Private by Design','The public website is for demonstration; confidential information belongs in a separately secured system.')
 for title,desc in [('Public access','Educational resources and approved publications can be viewed without a login.'),('Department access','Internal project registration, document uploads and reports require verified employee permissions.'),('Future infrastructure','IT-approved Azure hosting, shared database, secure document storage and backups are required for production.')]:card(title,desc,'Platform design')
else:
 hero('RESTRICTED WORKSPACE','Department Access','A proposed secure home for laboratory employees and internal technical records.')
 left,right=st.columns(2)
 with left:
  card('Department Dashboard','Internal projects, assignments, status and recent uploads.','Private module','Viewer / Editor / Admin')
  card('Project & Document Management','Register investigations, upload documents and track revisions.','Private module','Editor / Admin')
 with right:
  card('Controlled Procedures & Results','Approved SOPs, equipment records and analytical results.','Private module','Viewer / Editor / Admin')
  card('Administration & Audit','Manage permissions, backups and audit records.','Private module','Admin')
 try:
  auth=st.secrets['auth']; access=st.secrets['access']
  ready=all(auth.get(k) for k in ('client_id','client_secret','server_metadata_url','cookie_secret','redirect_uri'))
 except Exception:
  ready=False
 if not ready:
  st.warning('Department login is not active. Microsoft Entra ID configuration and IT-approved private storage are required. No private records are present on this public site.')
  st.button('Department login (not configured)',disabled=True)
 elif not st.user.is_logged_in:
  st.info('Sign in using an approved organisational Microsoft account.')
  st.button('Sign in with Microsoft',on_click=st.login)
 else:
  email=str(st.user.get('email') or st.user.get('preferred_username') or '').strip().casefold()
  role=next((r for r in ('admins','editors','viewers') if email in {str(v).strip().casefold() for v in access.get(r,[])}),None)
  if role:
   st.success(f'Authenticated: {email} ({role[:-1]})')
   st.info('Private workspace is a placeholder until an IT-approved data service is connected.')
  else:st.error('Account authenticated but not authorised for the department.')
  st.button('Sign out',on_click=st.logout)
st.caption('MET-LAB Knowledge Hub | Hybrid interface demonstration | Fictional public records only')
