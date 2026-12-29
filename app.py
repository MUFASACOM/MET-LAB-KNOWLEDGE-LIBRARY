"""MET-LAB V3 public demo. Entirely fictional, session-only, no confidential data."""
import html, json, uuid
from datetime import datetime, timezone
import streamlit as st

st.set_page_config(page_title='MET-LAB | Knowledge Hub V3',page_icon='📚',layout='wide')
TYPES=['Report','Article','Procedure','Result','Equipment Manual','Lessons Learned']
CATS=['Hydrometallurgy','Pyrometallurgy','Quality Investigation','Material Characterisation','Water Analysis','Process Optimisation','Other']
STATUSES=['Not Started','Ongoing','Completed','On Hold']
APPROVALS=['Draft','Under Review','Approved (Demo)','Superseded']
PROJECTS=[
 ('MET-001','Illustrative Gold Dissolution Study','Hydrometallurgy','Completed','Sample preparation, dissolution and reporting demonstration.','XRF, ICP','Demo Analyst'),
 ('MET-002','Fictional Coin Blank Surface Review','Quality Investigation','Completed','Surface examination and defect classification example.','Optical microscopy, SEM-EDS','Demo Analyst'),
 ('MET-003','Example Process Water Review','Water Analysis','Completed','Demonstration of water-test reporting.','pH, conductivity','Demo Technician'),
 ('MET-004','Illustrative Furnace Optimisation','Process Optimisation','Completed','Process efficiency reporting example.','Temperature profiling','Demo Engineer'),
 ('MET-005','Fictional Alloy Characterisation','Material Characterisation','Ongoing','Sample identification and comparison demonstration.','XRF, XRD','Demo Analyst'),
]
REPORTS=[
 ('Sample Preparation Investigation','MET-001'),('Dissolution Test Plan','MET-001'),('Dissolution Observations','MET-001'),('Analytical Results Interpretation','MET-001'),('Dissolution Project Summary','MET-001'),
 ('Surface Inspection Findings','MET-002'),('Microscopy Observations','MET-002'),('SEM-EDS Example Review','MET-002'),('Coin Blank Quality Summary','MET-002'),
 ('Water Monitoring Overview','MET-003'),('Conductivity Trend Interpretation','MET-003'),('Water Sampling Review','MET-003'),
 ('Furnace Performance Overview','MET-004'),('Temperature Profile Review','MET-004'),('Process Efficiency Assessment','MET-004'),('Improvement Opportunities','MET-004'),
 ('Alloy Sample Identification','MET-005'),('XRF Screening Comparison','MET-005'),('Materials Characterisation Summary','MET-005')]
PROCEDURES=[('Illustrative Surface Examination Workflow','MET-002'),('Fictional Water Sampling Workflow','MET-003')]
RESULTS=[('Example Dissolution Results Template','MET-001'),('Example Alloy Analysis Results Template','MET-005')]

def seed():
 projects=[{'id':pid,'title':title,'category':cat,'status':status,'objective':objective,'technique':tech,'owner':owner,'findings':'No real laboratory findings.','recommendations':'Illustrative project only.'} for pid,title,cat,status,objective,tech,owner in PROJECTS]
 docs=[]
 for i,(title,pid,typ) in enumerate([(a,b,'Report') for a,b in REPORTS]+[(a,b,'Procedure') for a,b in PROCEDURES]+[(a,b,'Result') for a,b in RESULTS],1):
  docs.append({'id':f'DOC-{i:03d}','project':pid,'title':title,'type':typ,'description':f'Fictional {typ.lower()} record for a demonstration of the knowledge library. No real measurements, methods or departmental information.', 'keywords':'demo, metallurgy, example','author':'MET-LAB Demo','approval':'Approved (Demo)' if i%4==0 else 'Draft','revision':'1','deleted':False,'history':[{'version':1,'date':'2026-12-01','summary':'Fictional initial entry'}]})
 return {'projects':projects,'docs':docs,'activity':[{'time':'2026-12-01','action':'Loaded fictional demo dataset','record':'23 demonstration documents'}]}

if 'v3data' not in st.session_state:st.session_state.v3data=seed()
if 'v3role' not in st.session_state:st.session_state.v3role='Admin'
db=st.session_state.v3data

def esc(x):return html.escape(str(x),quote=True)
def timestamp():return datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
def new_id(prefix):return f'{prefix}-{uuid.uuid4().hex[:6].upper()}'
def log(action,item):db['activity'].insert(0,{'time':timestamp(),'action':action,'record':item})
def edit():return st.session_state.v3role in ('Admin','Editor')
def admin():return st.session_state.v3role=='Admin'
def project_name(pid):return next((p['title'] for p in db['projects'] if p['id']==pid),pid)
def hero(kicker,title,description):st.markdown(f'<div class="hero"><small>{esc(kicker)}</small><h1>{esc(title)}</h1><p>{esc(description)}</p></div>',unsafe_allow_html=True)
def card(title,desc,badge):st.markdown(f'<div class="card"><span class="badge">{esc(badge)}</span><h4>{esc(title)}</h4><p>{esc(desc)}</p></div>',unsafe_allow_html=True)
st.markdown('''<style>
.stApp{background:#f4f7fb}.block-container{max-width:1320px;padding-top:1.6rem}
[data-testid="stSidebar"]{background:#14253c}[data-testid="stSidebar"] *{color:#e7f3f8!important}
.hero{background:linear-gradient(110deg,#14253c,#14647b);border-radius:18px;padding:30px;color:#fff;margin-bottom:20px}
.hero h1{color:#fff;margin:7px 0;font-size:2rem}.hero p{color:#d7eaf0;margin:0}.hero small{color:#8ce7dc;letter-spacing:.12em;font-weight:800}
.card{background:#fff;border:1px solid #dde7ee;border-radius:13px;padding:18px;margin:10px 0}.card h4{color:#18324a;margin:10px 0}.card p{color:#5e7382;margin:0}
.badge{background:#e2f4f0;color:#087f82;border-radius:50px;padding:5px 10px;font-size:.76rem;font-weight:700}
[data-testid="stMetric"]{background:#fff;border:1px solid #dde7ee;border-radius:13px;padding:16px}
@media(max-width:640px){.hero{padding:20px}.hero h1{font-size:1.55rem}}
</style>''',unsafe_allow_html=True)
st.sidebar.markdown('### 📚 MET-LAB')
st.sidebar.caption('METALLURGICAL KNOWLEDGE HUB · V3')
page=st.sidebar.radio('Navigation',['Dashboard','Project Library','Document Library','Upload Documents','Research Articles','Laboratory Procedures','Experimental Results','Equipment Library','Lessons Learned','Search Library','Recycle Bin','Reports & Export','Administration','About'])
st.sidebar.divider()
st.sidebar.warning('PUBLIC FICTIONAL DEMO. Do not enter real workplace information or upload confidential files.')

if page=='Dashboard':
 hero('METALLURGICAL KNOWLEDGE','Knowledge Hub Dashboard','A realistic demonstration of the original local library, using 23 entirely fictional document records.')
 docs=[d for d in db['docs'] if not d['deleted']]
 cols=st.columns(4)
 for c,label,value in zip(cols,['Projects','Active Documents','Ongoing Projects','Completed Projects'],[len(db['projects']),len(docs),sum(p['status']=='Ongoing' for p in db['projects']),sum(p['status']=='Completed' for p in db['projects'])]):c.metric(label,value)
 cols=st.columns(4)
 for c,t in zip(cols,['Report','Article','Procedure','Result']):c.metric(t+'s',sum(d['type']==t for d in docs))
 a,b=st.columns(2)
 with a:
  st.subheader('Projects by status')
  st.bar_chart({s:sum(p['status']==s for p in db['projects']) for s in STATUSES},horizontal=False)
 with b:
  st.subheader('Projects by category')
  st.bar_chart({cat:sum(p['category']==cat for p in db['projects']) for cat in CATS})
 st.subheader('Recent demonstration records')
 st.dataframe([{'Document':d['title'],'Project':project_name(d['project']),'Type':d['type']} for d in reversed(docs[-5:])],hide_index=True,width='stretch')
elif page=='Project Library':
 hero('PROJECT COLLECTIONS','Project Library','Five fictional collections, with project editing and linked documents.')
 for p in db['projects']:
  with st.expander(f"{p['id']} · {p['title']} · {p['status']}"):
   st.write(p['objective']);st.caption(f"{p['category']} | {p['technique']} | {p['owner']}")
   st.write('Active linked documents:',sum(d['project']==p['id'] and not d['deleted'] for d in db['docs']))
   if edit():
    with st.form('project_'+p['id']):
     title=st.text_input('Project title',value=p['title']);objective=st.text_area('Objective',value=p['objective'])
     cat=st.selectbox('Category',CATS,index=CATS.index(p['category']))
     status=st.selectbox('Status',STATUSES,index=STATUSES.index(p['status']))
     technique=st.text_input('Analytical technique',value=p['technique']);owner=st.text_input('Responsible person (fictional)',value=p['owner'])
     findings=st.text_area('Findings',value=p['findings']);recommendations=st.text_area('Recommendations',value=p['recommendations'])
     if st.form_submit_button('Save project changes'):
      if not title.strip():st.error('Title required.')
      else:p.update(title=title.strip()[:120],objective=objective[:3000],category=cat,status=status,technique=technique[:200],owner=owner[:120],findings=findings[:3000],recommendations=recommendations[:3000]);log('Updated fictional project',p['id']);st.rerun()
 if edit():
  st.subheader('Register fictional project')
  with st.form('new_project',clear_on_submit=True):
   title=st.text_input('New project name');cat=st.selectbox('Project category',CATS);objective=st.text_area('Project objective')
   if st.form_submit_button('Register project'):
    if not title.strip():st.error('Title required.')
    else:
     pid=new_id('MET');db['projects'].append({'id':pid,'title':title.strip()[:120],'category':cat,'status':'Not Started','objective':objective[:3000],'technique':'','owner':'Demo Editor','findings':'','recommendations':''});log('Registered fictional project',pid);st.rerun()
elif page in ['Document Library','Research Articles','Laboratory Procedures','Experimental Results','Equipment Library','Lessons Learned','Search Library']:
 hero('DOCUMENT REGISTER',page,'Search, review and edit fictional records. No real company documents are connected.')
 presets={'Research Articles':'Article','Laboratory Procedures':'Procedure','Experimental Results':'Result','Equipment Library':'Equipment Manual','Lessons Learned':'Lessons Learned'}
 q=st.text_input('Search title, keywords, description or project')
 types=['All']+TYPES
 preset=presets.get(page)
 kind=st.selectbox('Document type',types,index=types.index(preset) if preset else 0)
 approval=st.selectbox('Approval status',['All']+APPROVALS)
 project=st.selectbox('Project',['All']+[p['id'] for p in db['projects']],format_func=lambda x:'All projects' if x=='All' else f'{x}: {project_name(x)}')
 docs=[d for d in db['docs'] if not d['deleted'] and (kind=='All' or d['type']==kind) and (approval=='All' or d['approval']==approval) and (project=='All' or d['project']==project) and q.casefold() in ' '.join([d['title'],d['description'],d['keywords'],project_name(d['project'])]).casefold()]
 st.caption(f'{len(docs)} fictional records match your filters')
 for d in docs:
  with st.expander(f"{d['title']} | {d['type']} | rev {d['revision']}"):
   st.write('Project:',project_name(d['project']));st.write('Description:',d['description']);st.caption(f"Keywords: {d['keywords']} | Author: {d['author']} | Approval: {d['approval']}")
   st.download_button('Download fictional summary',d['description'],file_name=d['id']+'.txt',mime='text/plain',key='dl'+d['id'])
   with st.expander('Revision history'):
    for h in reversed(d['history']):st.write(f"Revision {h['version']} | {h['date']} | {h['summary']}")
   if edit():
    with st.form('edit_'+d['id']):
     title=st.text_input('Document title',value=d['title'])
     typ=st.selectbox('Type',TYPES,index=TYPES.index(d['type']))
     pids=[p['id'] for p in db['projects']]
     pid=st.selectbox('Linked project',pids,index=pids.index(d['project']),format_func=project_name)
     desc=st.text_area('Fictional summary',value=d['description'])
     keywords=st.text_input('Keywords',value=d['keywords']);author=st.text_input('Author/source',value=d['author'])
     appr=st.selectbox('Approval status',APPROVALS,index=APPROVALS.index(d['approval']))
     if st.form_submit_button('Save document revision'):
      if not title.strip():st.error('Title required.')
      else:
       d.update(title=title.strip()[:120],type=typ,project=pid,description=desc[:10000],keywords=keywords[:500],author=author[:120],approval=appr)
       d['history'].append({'version':len(d['history'])+1,'date':timestamp(),'summary':'Fictional metadata and summary revision'});d['revision']=str(len(d['history']));log('Edited fictional document',d['id']);st.rerun()
    if st.button('Move to recycle bin',key='trash'+d['id']):d['deleted']=True;log('Recycled fictional document',d['id']);st.rerun()
elif page=='Upload Documents':
 hero('DOCUMENT ENTRY','Add Demonstration Document','Create fictional document records from the website without changing Python.')
 st.warning('Real file uploads are disabled on this public demo. Enter fictional text only.')
 if edit():
  with st.form('new_doc',clear_on_submit=True):
   title=st.text_input('Document title');pid=st.selectbox('Project',[p['id'] for p in db['projects']],format_func=project_name)
   kind=st.selectbox('Document type',TYPES);desc=st.text_area('Fictional document summary');keywords=st.text_input('Keywords')
   if st.form_submit_button('Save demonstration record'):
    if not title.strip() or not desc.strip():st.error('Title and summary required.')
    else:
     did=new_id('DOC');db['docs'].append({'id':did,'project':pid,'title':title.strip()[:120],'type':kind,'description':desc[:10000],'keywords':keywords[:500],'author':'Demo Editor','approval':'Draft','revision':'1','deleted':False,'history':[{'version':1,'date':timestamp(),'summary':'New fictional entry'}]});log('Added fictional document',did);st.rerun()
 else:st.info('Select Editor or Admin under Administration to try editing.')
elif page=='Recycle Bin':
 hero('DOCUMENT RECOVERY','Recycle Bin','Restore records removed during this demonstration.')
 deleted=[d for d in db['docs'] if d['deleted']]
 st.caption(f'{len(deleted)} fictional records in recycle bin')
 for d in deleted:
  with st.container(border=True):
   st.write(d['title'])
   if edit() and st.button('Restore',key='restore'+d['id']):d['deleted']=False;log('Restored fictional document',d['id']);st.rerun()
   if admin() and st.button('Permanently remove demo record',key='purge'+d['id']):db['docs'].remove(d);log('Purged fictional document',d['id']);st.rerun()
elif page=='Reports & Export':
 hero('REPORTING','Reports & Export','Export demonstration registers, without real laboratory data.')
 import csv,io
 def csv_data(records,fields):
  out=io.StringIO();w=csv.DictWriter(out,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(records);return out.getvalue().encode('utf-8-sig')
 a,b=st.columns(2)
 a.metric('Registered projects',len(db['projects']));b.metric('Active documents',sum(not d['deleted'] for d in db['docs']))
 st.download_button('Export fictional project register (CSV)',csv_data(db['projects'],['id','title','category','status','objective','technique','owner']),'demo_projects.csv','text/csv')
 st.download_button('Export fictional document register (CSV)',csv_data([d for d in db['docs'] if not d['deleted']],['id','project','title','type','approval','revision','author','keywords']),'demo_documents.csv','text/csv')
elif page=='Administration':
 hero('DEMO CONTROLS','Administration','Simulate employee permissions and inspect session activity.')
 st.error('Role selection is a demonstration, NOT real authentication. Any visitor can choose Admin.')
 st.selectbox('Simulated role',['Admin','Editor','Viewer'],key='v3role')
 st.dataframe(db['activity'][:30],hide_index=True,width='stretch')
 if admin() and st.button('Reset to original fictional dataset'):
  st.session_state.v3data=seed();st.rerun()
else:
 hero('ABOUT','Public Demo, Private Future','The online demo reproduces the structure and document counts of the original application, not its confidential content.')
 card('Public website','Five fictional projects and 23 fictional document records: 19 reports, 2 procedures and 2 results.','PUBLIC')
 card('Local original','Your original SQLite database and uploaded files remain on your PC and are not linked to this site.','SEPARATE')
 card('Production requirement','IT-approved private hosting, Microsoft Entra ID, shared database and protected file storage are required before departmental use.','FUTURE')
st.caption('MET-LAB V3 | Public demonstration | Fictional data only | Session changes are temporary')
