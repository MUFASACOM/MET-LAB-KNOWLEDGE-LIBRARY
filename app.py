"""MET-LAB fictional hybrid prototype. Session-only; no authentication or durable storage."""
import html, json, uuid
from datetime import datetime, timezone
import streamlit as st

st.set_page_config(page_title='MET-LAB | Knowledge Hub Prototype',page_icon='⚗️',layout='wide')

def esc(x): return html.escape(str(x),quote=True)
def now(): return datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
def ident(prefix): return f'{prefix}-{uuid.uuid4().hex[:6].upper()}'

def seed():
 return {
 'projects':[
  {'id':'PRJ-001','title':'Illustrative Gold Dissolution Study','category':'Hydrometallurgy','owner':'Demo Editor','status':'Active','description':'Fictional experiment design and reporting workflow.'},
  {'id':'PRJ-002','title':'Coin Blank Surface Review','category':'Quality','owner':'Demo Admin','status':'Review','description':'Example surface inspection investigation.'},
  {'id':'PRJ-003','title':'Process Water Monitoring','category':'Water Analysis','owner':'Demo Editor','status':'Completed','description':'Fictional water-quality reporting collection.'}],
 'docs':[
  {'id':'DOC-001','project':'PRJ-001','title':'Dissolution Investigation Report','type':'Report','status':'Draft','owner':'Demo Editor','deleted':False,'versions':[{'v':1,'body':'Fictional report: objectives, method, observations and interpretation. No actual results.','date':'2026-12-01 09:00 UTC','by':'Demo Editor'}]},
  {'id':'DOC-002','project':'PRJ-002','title':'Surface Inspection Example Procedure','type':'Procedure','status':'In Review','owner':'Demo Admin','deleted':False,'versions':[{'v':1,'body':'Illustrative procedure headings only. Not an approved laboratory SOP.','date':'2026-12-02 10:00 UTC','by':'Demo Admin'}]},
  {'id':'DOC-003','project':'PRJ-003','title':'Water Test Summary Template','type':'Result','status':'Approved (Demo)','owner':'Demo Editor','deleted':False,'versions':[{'v':1,'body':'Example table headings: date, pH, conductivity, analyst, comments. No measurements.','date':'2026-12-03 11:00 UTC','by':'Demo Editor'}]}],
 'users':[{'name':'Demo Admin','role':'Admin'},{'name':'Demo Editor','role':'Editor'},{'name':'Demo Viewer','role':'Viewer'}],
 'audit':[{'date':'2026-12-03 11:00 UTC','actor':'System','action':'Seeded fictional demonstration records','item':'DEMO'}]
 }
if 'demo_db' not in st.session_state:st.session_state.demo_db=seed()
if 'persona' not in st.session_state:st.session_state.persona='Demo Admin'
db=st.session_state.demo_db

def log(action,item):db['audit'].insert(0,{'date':now(),'actor':st.session_state.persona,'action':action,'item':item})
def role():return next((u['role'] for u in db['users'] if u['name']==st.session_state.persona),'Viewer')
def can_edit():return role() in ('Admin','Editor')
def can_admin():return role()=='Admin'
def project_name(pid):return next((p['title'] for p in db['projects'] if p['id']==pid),pid)
def header(label,title,subtitle):st.markdown(f'<div class="hero"><small>{esc(label)}</small><h1>{esc(title)}</h1><p>{esc(subtitle)}</p></div>',unsafe_allow_html=True)
def tile(title,body,tag='DEMO'):
 st.markdown(f'<div class="tile"><span class="pill">{esc(tag)}</span><h4>{esc(title)}</h4><p>{esc(body)}</p></div>',unsafe_allow_html=True)
def latest(d):return d['versions'][-1]

st.markdown('''<style>
.stApp{background:#f3f7fa}.block-container{max-width:1250px;padding-top:1.4rem}
[data-testid="stSidebar"]{background:#12243e}[data-testid="stSidebar"] *{color:#e9f5f7!important}
.hero{background:linear-gradient(110deg,#12243e,#166478);color:white;border-radius:17px;padding:27px;margin:0 0 20px}
.hero h1{color:white;margin:6px 0;font-size:2rem}.hero p{color:#d5edf1;margin:0}.hero small{color:#94e9e0;letter-spacing:.15em;font-weight:800}
.tile{background:white;border:1px solid #dde7ed;border-radius:13px;padding:17px;margin:8px 0}.tile h4{color:#142d43;margin:9px 0}.tile p{color:#566c7c;margin:0;white-space:pre-wrap}
.pill{background:#e3f5f1;color:#087f82;border-radius:40px;padding:4px 10px;font-size:.75rem;font-weight:700}
[data-testid="stMetric"]{background:white;padding:14px;border-radius:12px;border:1px solid #dde7ed}
@media(max-width:640px){.hero h1{font-size:1.5rem}}
</style>''',unsafe_allow_html=True)
st.sidebar.markdown('### ⚗️ MET-LAB')
st.sidebar.caption('KNOWLEDGE HUB · FICTIONAL PROTOTYPE')
page=st.sidebar.radio('Navigate',['Home','Public Projects','Public Documents','Department Access','About'])
st.sidebar.divider()
st.sidebar.warning('DEMO ONLY. Role selection is not secure login. Do not enter real workplace information or upload confidential documents. File uploads are session-only.')

if page=='Home':
 header('PUBLIC PORTAL','Metallurgical Knowledge Hub','Public learning resources plus a simulated private departmental workspace.')
 a,b,c=st.columns(3)
 a.metric('Fictional projects',3);b.metric('Public sample records',3);c.metric('Real departmental records',0)
 tile('Public knowledge','Browse fictional projects and examples without entering the departmental workspace.','OPEN')
 tile('Department workspace','Try project editing, fictional file attachments, revision history, recycle bin and role-based screens. All changes remain in this browser session.','SIMULATED')
elif page=='Public Projects':
 header('PUBLIC LIBRARY','Public Projects','Read-only fictional project examples.')
 for p in seed()['projects']:tile(p['title'],p['description'],p['category'])
elif page=='Public Documents':
 header('PUBLIC LIBRARY','Public Documents','Read-only fictional summaries, not real files or approved procedures.')
 q=st.text_input('Search public examples')
 for d in seed()['docs']:
  if q.casefold() in (d['title']+' '+latest(d)['body']).casefold():tile(d['title'],latest(d)['body'],d['type'])
elif page=='About':
 header('ABOUT','Hybrid by Design','The public library and departmental prototype are separate.')
 tile('Prototype data lifecycle','The departmental data lives only in Streamlit session state. It is not saved in a database, shared across users or backed up. Refreshes, restarts or session expiry may reset it.','SESSION ONLY')
 tile('Production requirements','Microsoft Entra ID authentication, server-side role enforcement, IT-approved private file storage, database, auditing and backups are required before any real use.','NOT PRODUCTION')
else:
 header('DEPARTMENT ACCESS','Private Library Simulator','Explore departmental workflows using fictional records. This is NOT an authenticated private area.')
 st.error('SIMULATION: Anyone visiting this public demo can select any demo role. Do not treat this page as confidential.')
 personas=[u['name'] for u in db['users']]
 if st.session_state.persona not in personas:st.session_state.persona=personas[0]
 st.selectbox('Simulated employee (no password or authentication)',personas,key='persona')
 st.info(f'Current demonstration role: {role()}. Data and permissions are simulated, not security controls.')
 tabs=['Dashboard','Projects','Documents','Recycle Bin','Activity']
 if can_admin():tabs.append('Users & Roles')
 tab=st.radio('Workspace module',tabs,horizontal=True)
 if tab=='Dashboard':
  active=[d for d in db['docs'] if not d['deleted']]
  a,b,c,d=st.columns(4)
  a.metric('Projects',len(db['projects']));b.metric('Active documents',len(active));c.metric('In recycle bin',sum(x['deleted'] for x in db['docs']));d.metric('Demo users',len(db['users']))
  st.subheader('Recent activity')
  st.dataframe(db['audit'][:10],hide_index=True,width='stretch')
 elif tab=='Projects':
  st.subheader('Project collections')
  for p in db['projects']:
   with st.expander(f"{p['id']} · {p['title']} · {p['status']}"):
    st.write(p['description']);st.caption(f"Category: {p['category']} | Owner: {p['owner']}")
    st.write(f"Linked active records: {sum(d['project']==p['id'] and not d['deleted'] for d in db['docs'])}")
    if can_edit():
     with st.form('project_edit_'+p['id']):
      newtitle=st.text_input('Edit project name',value=p['title'])
      newdesc=st.text_area('Edit description',value=p['description'])
      categories=['Hydrometallurgy','Quality','Water Analysis','Materials','Other']
      newcat=st.selectbox('Edit category',categories,index=categories.index(p['category']) if p['category'] in categories else 4)
      statuses=['Active','Review','Completed','On Hold']
      newstatus=st.selectbox('Project status',statuses,index=statuses.index(p['status']))
      if st.form_submit_button('Save project changes'):
       if not newtitle.strip():st.error('Project title is required.')
       else:
        p.update(title=newtitle.strip()[:120],description=newdesc[:2000],category=newcat,status=newstatus)
        log('Edited project',p['id']);st.rerun()
  if can_edit():
   st.subheader('Register fictional project')
   with st.form('new_project',clear_on_submit=True):
    title=st.text_input('Project title');cat=st.selectbox('Category',['Hydrometallurgy','Quality','Water Analysis','Materials','Other'])
    description=st.text_area('Description (fictional only)')
    if st.form_submit_button('Create project'):
     if not title.strip():st.error('Enter a project title.')
     else:
      pid=ident('PRJ');db['projects'].append({'id':pid,'title':title.strip()[:120],'category':cat,'owner':st.session_state.persona,'status':'Active','description':description[:2000]});log('Created project',pid);st.rerun()
  else:st.caption('Viewer role can read projects but cannot modify them.')
 elif tab=='Documents':
  st.subheader('Document register')
  search=st.text_input('Search title, content or project')
  typ=st.selectbox('Filter type',['All','Report','Procedure','Article','Result','Other'])
  active=[d for d in db['docs'] if not d['deleted'] and (typ=='All' or d['type']==typ) and search.casefold() in (d['title']+' '+latest(d)['body']+' '+project_name(d['project'])).casefold()]
  st.caption(f'{len(active)} matching fictional document records')
  for d in active:
   with st.expander(f"{d['id']} · {d['title']} · v{latest(d)['v']} · {d['status']}"):
    st.caption(f"{project_name(d['project'])} | {d['type']} | Owner: {d['owner']}")
    st.write(latest(d)['body'])
    if d.get('attachment'):
     st.download_button('Download demo attachment',d['attachment']['data'],file_name=d['attachment']['name'],mime=d['attachment']['mime'],key='file'+d['id'])
    st.download_button('Download fictional text',latest(d)['body'],file_name=d['id']+'.txt',mime='text/plain',key='dl'+d['id'])
    with st.expander('Version history'):
     for v in reversed(d['versions']):st.write(f"Version {v['v']} | {v['date']} | {v['by']}");st.caption(v['body'])
    if can_edit():
     with st.form('metadata'+d['id']):
      newtitle=st.text_input('Edit document title',value=d['title'])
      choices=[p['id'] for p in db['projects']]
      newproject=st.selectbox('Linked project',choices,index=choices.index(d['project']),format_func=project_name)
      types=['Report','Procedure','Article','Result','Other']
      newtype=st.selectbox('Document type',types,index=types.index(d['type']))
      if st.form_submit_button('Save document details'):
       if not newtitle.strip():st.error('Document title required.')
       else:
        d.update(title=newtitle.strip()[:120],project=newproject,type=newtype)
        log('Edited document details',d['id']);st.rerun()
     with st.form('rev'+d['id']):
      body=st.text_area('New revision text (fictional only)',value=latest(d)['body'],height=110)
      status=st.selectbox('Document status',['Draft','In Review','Approved (Demo)'],index=['Draft','In Review','Approved (Demo)'].index(d['status']))
      submit=st.form_submit_button('Save new version')
      if submit:
       if not body.strip():st.error('Revision text cannot be empty.')
       else:
        d['versions'].append({'v':latest(d)['v']+1,'body':body[:10000],'date':now(),'by':st.session_state.persona});d['status']=status;log('Added document revision',d['id']);st.rerun()
     if st.button('Move to recycle bin',key='delete'+d['id']):d['deleted']=True;log('Moved document to recycle bin',d['id']);st.rerun()
  if can_edit():
   st.subheader('Add document from the website')
   st.caption('Demo files only. Attach a small fictional PDF, DOCX, XLSX or TXT file (maximum 1 MB). It stays in this temporary session, not permanent storage.')
   with st.form('create_doc',clear_on_submit=True):
    title=st.text_input('Document title')
    pid=st.selectbox('Project',[p['id'] for p in db['projects']],format_func=project_name)
    kind=st.selectbox('Type',['Report','Procedure','Article','Result','Other'])
    body=st.text_area('Fictional content / summary')
    attachment=st.file_uploader('Optional fictional file',type=['pdf','docx','xlsx','txt'],help='Only fictional demonstration files. Never upload company reports.')
    if st.form_submit_button('Save document'):
     if not title.strip() or not body.strip():st.error('Title and summary are required.')
     elif attachment is not None and attachment.size>1_000_000:st.error('The demo file must be smaller than 1 MB.')
     else:
      did=ident('DOC')
      d={'id':did,'project':pid,'title':title.strip()[:120],'type':kind,'status':'Draft','owner':st.session_state.persona,'deleted':False,'versions':[{'v':1,'body':body[:10000],'date':now(),'by':st.session_state.persona}]}
      if attachment is not None:
       d['attachment']={'name':attachment.name.split('/')[-1].split('\\')[-1][:120],'mime':attachment.type or 'application/octet-stream','data':attachment.getvalue()}
      db['docs'].append(d);log('Created document record',did);st.rerun()
 elif tab=='Recycle Bin':
  deleted=[d for d in db['docs'] if d['deleted']]
  st.caption(f'{len(deleted)} deleted demonstration records')
  for d in deleted:
   with st.container(border=True):
    st.write(f"{d['id']} · {d['title']}")
    if can_edit() and st.button('Restore',key='restore'+d['id']):d['deleted']=False;log('Restored document',d['id']);st.rerun()
    if can_admin() and st.button('Permanently remove (demo)',key='purge'+d['id']):db['docs'].remove(d);log('Permanently removed demo document',d['id']);st.rerun()
  if not can_edit():st.caption('Viewer cannot restore or remove records.')
 elif tab=='Activity':
  st.subheader('Session activity history')
  st.dataframe(db['audit'],hide_index=True,width='stretch')
  st.download_button('Export demo audit JSON',json.dumps(db['audit'],indent=2),file_name='fictional_audit.json',mime='application/json')
 else:
  st.subheader('Simulated users and roles')
  st.dataframe(db['users'],hide_index=True,width='stretch')
  with st.form('adduser',clear_on_submit=True):
   name=st.text_input('Fictional display name');newrole=st.selectbox('Role',['Viewer','Editor','Admin'])
   if st.form_submit_button('Add demo user'):
    if not name.strip():st.error('Enter a name.')
    elif any(u['name'].casefold()==name.strip().casefold() for u in db['users']):st.error('That demo name already exists.')
    else:db['users'].append({'name':name.strip()[:80],'role':newrole});log('Added demo user',name.strip()[:80]);st.rerun()
  st.subheader('Edit a demo employee role')
  user_name=st.selectbox('Select demo employee',[u['name'] for u in db['users']],key='edit_user_name')
  selected_user=next(u for u in db['users'] if u['name']==user_name)
  with st.form('edit_role'):
   newrole=st.selectbox('Change role to',['Viewer','Editor','Admin'],index=['Viewer','Editor','Admin'].index(selected_user['role']))
   if st.form_submit_button('Save role'):
    if user_name==st.session_state.persona and newrole!='Admin':st.error('Switch to another demo admin before removing your own demo admin role.')
    else:selected_user['role']=newrole;log('Updated demo role',user_name);st.rerun()
  st.caption('No emails, passwords, invitations or real identity checks are used.')
  st.divider()
  if st.button('Reset all fictional workspace data'):
   st.session_state.demo_db=seed();st.session_state.persona='Demo Admin';st.rerun()
st.caption('MET-LAB | Fictional prototype only | No private storage or secure authentication')
