"""MET-LAB Knowledge Hub: redesigned public demonstration, fictional data only."""
import html
import streamlit as st

st.set_page_config(page_title='MET-LAB | Knowledge Hub Demo',page_icon='⚗️',layout='wide',initial_sidebar_state='expanded')

PROJECTS=[
 {'id':'DEMO-001','title':'Gold Dissolution Demonstration','category':'Hydrometallurgy','status':'Ongoing','owner':'Demo Researcher','objective':'Illustrate how dissolution investigations are recorded, classified and retrieved.','techniques':'XRF, ICP','year':'2026'},
 {'id':'DEMO-002','title':'Coin Blank Surface Investigation','category':'Quality Investigation','status':'Completed','owner':'Demo Analyst','objective':'Illustrate a structured surface-defect investigation workflow.','techniques':'Optical microscopy, SEM-EDS','year':'2026'},
 {'id':'DEMO-003','title':'Process Water Monitoring Example','category':'Water Analysis','status':'Ongoing','owner':'Demo Technician','objective':'Illustrate how routine monitoring records can be organised.','techniques':'pH, conductivity, ICP','year':'2026'},
]
DOCS=[
 {'title':'Dissolution Study Outline','type':'Report','project':'DEMO-001','keywords':'dissolution aqua regia','summary':'Fictional report outline with sections for objectives, methods and findings.'},
 {'title':'Hydrometallurgy Reading List','type':'Article','project':'DEMO-001','keywords':'gold hydrometallurgy','summary':'Placeholder references only. No copyrighted papers included.'},
 {'title':'Surface Inspection Procedure Example','type':'Procedure','project':'DEMO-002','keywords':'microscopy SEM-EDS','summary':'Illustrative procedure structure, not an approved laboratory SOP.'},
 {'title':'Coin Blank Investigation Summary','type':'Report','project':'DEMO-002','keywords':'coin blank surface','summary':'Fictional investigation summary. No actual findings are represented.'},
 {'title':'Water Test Results Template','type':'Result','project':'DEMO-003','keywords':'pH conductivity water','summary':'Example results template without real measurements.'},
]

st.markdown('''<style>
:root {--navy:#10243d;--teal:#087f82;--mint:#e7f7f4;--line:#e1e8ef}
.stApp{background:#f4f7fb;color:#14283d}
.block-container{padding-top:1.6rem;padding-bottom:3rem;max-width:1280px}
[data-testid="stSidebar"]{background:#10243d}
[data-testid="stSidebar"] *{color:#e9f2f8 !important}
[data-testid="stSidebar"] [role="radiogroup"] label{border-radius:9px;padding:7px 10px;margin:3px 0}
[data-testid="stSidebar"] [role="radiogroup"] label:hover{background:#1e4058}
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] *{color:#a9c7d4 !important}
[data-testid="stMetric"]{background:#fff;border:1px solid var(--line);border-radius:16px;padding:18px;box-shadow:0 4px 16px rgba(21,48,78,.04)}
[data-testid="stMetricValue"]{color:#087f82;font-weight:750}
[data-testid="stVerticalBlockBorderWrapper"]{border-color:var(--line)}
h1,h2,h3{color:#10243d;letter-spacing:-.025em}
[data-testid="stExpander"]{background:#fff;border:1px solid var(--line);border-radius:12px;margin-bottom:10px}
.stButton button{border-radius:10px}
.hero{background:linear-gradient(115deg,#10243d,#145b70 72%,#087f82);color:#fff;border-radius:20px;padding:31px 35px;margin-bottom:22px;box-shadow:0 12px 32px rgba(16,36,61,.12)}
.hero h1{color:#fff;font-size:2.05rem;margin:8px 0 10px;line-height:1.2}
.hero p{color:#d7eff0;font-size:1rem;margin:0;max-width:780px}
.eyebrow{font-size:.76rem;letter-spacing:.15em;font-weight:800;text-transform:uppercase;color:#83e0d6}
.pill{display:inline-block;background:#e8f6f3;color:#087f82;border-radius:50px;padding:5px 11px;font-size:.76rem;font-weight:750}
.pill-dark{display:inline-block;background:rgba(255,255,255,.13);color:#e8fbf9;border:1px solid rgba(255,255,255,.24);border-radius:50px;padding:5px 12px;font-size:.77rem;font-weight:650}
.section-intro{color:#66798d;margin:-6px 0 18px}
.card{background:#fff;border:1px solid #e1e8ef;border-radius:15px;padding:18px 20px;margin-bottom:12px;box-shadow:0 3px 13px rgba(16,36,61,.035)}
.card h4{color:#10243d;margin:8px 0 7px;font-size:1.06rem}
.card p{color:#617489;margin:0 0 10px;font-size:.91rem}
.meta{color:#718398;font-size:.79rem}
.footer{border-top:1px solid #dce6ed;padding-top:18px;margin-top:35px;color:#788a9d;font-size:.8rem}
@media(max-width:640px){.hero{padding:23px}.hero h1{font-size:1.55rem}.block-container{padding-top:.8rem}}
</style>''',unsafe_allow_html=True)

def esc(v):return html.escape(str(v),quote=True)
def hero(kicker,title,subtitle):
 st.markdown(f'<div class="hero"><span class="eyebrow">{esc(kicker)}</span><h1>{esc(title)}</h1><p>{esc(subtitle)}</p><div style="margin-top:18px"><span class="pill-dark">PUBLIC DEMO · FICTIONAL DATA</span></div></div>',unsafe_allow_html=True)
def card(title,desc,tag,meta=''):
 st.markdown(f'<div class="card"><span class="pill">{esc(tag)}</span><h4>{esc(title)}</h4><p>{esc(desc)}</p><span class="meta">{esc(meta)}</span></div>',unsafe_allow_html=True)

st.sidebar.markdown('### ⚗️ MET-LAB')
st.sidebar.caption('METALLURGICAL KNOWLEDGE HUB')
st.sidebar.divider()
page=st.sidebar.radio('Explore',['Dashboard','Project Collections','Document Library','About the Demo'])
st.sidebar.divider()
st.sidebar.caption('Read-only demonstration')
st.sidebar.caption('No confidential documents or company data')

if page=='Dashboard':
 hero('Laboratory intelligence','Knowledge that moves work forward','A central place to discover metallurgical projects, procedures, research and experimental records.')
 a,b,c,d=st.columns(4)
 a.metric('Example projects',len(PROJECTS));b.metric('Example documents',len(DOCS))
 c.metric('Ongoing projects',sum(p['status']=='Ongoing' for p in PROJECTS))
 d.metric('Completed projects',sum(p['status']=='Completed' for p in PROJECTS))
 st.markdown('### Project portfolio')
 st.markdown('<p class="section-intro">Explore the fictional investigations included in this demonstration.</p>',unsafe_allow_html=True)
 for p in PROJECTS:
  card(p['title'],p['objective'],p['status'],f"{p['id']} · {p['category']} · {p['techniques']}")
 left,right=st.columns([1.1,1])
 with left:
  st.markdown('### Projects by category')
  st.bar_chart({'Projects':{p['category']:sum(x['category']==p['category'] for x in PROJECTS) for p in PROJECTS}})
 with right:
  st.markdown('### Library at a glance')
  for kind in ['Report','Article','Procedure','Result']:
   st.metric(kind+' records',sum(d['type']==kind for d in DOCS))

elif page=='Project Collections':
 hero('Project workspace','Project Collections','Keep reports, references, procedures and results linked to the investigation they support.')
 labels={f"{p['id']} · {p['title']}":p for p in PROJECTS}
 choice=st.selectbox('Select a project',list(labels))
 p=labels[choice]
 a,b,c=st.columns(3)
 a.metric('Project status',p['status']);b.metric('Related records',sum(d['project']==p['id'] for d in DOCS));c.metric('Project year',p['year'])
 st.markdown('### Project overview')
 card(p['title'],p['objective'],p['category'],f"Responsible: {p['owner']} · Techniques: {p['techniques']}")
 st.markdown('### Linked documents')
 linked=[d for d in DOCS if d['project']==p['id']]
 for kind in ['Report','Article','Procedure','Result']:
  group=[d for d in linked if d['type']==kind]
  with st.expander(f'{kind} · {len(group)} record(s)',expanded=bool(group)):
   if not group:st.caption('No example records in this category.')
   for d in group:card(d['title'],d['summary'],d['type'],d['keywords'])

elif page=='Document Library':
 hero('Find technical knowledge','Document Library','Search across example project reports, research references, procedures and analytical results.')
 q=st.text_input('Search documents',placeholder='Try: dissolution, SEM-EDS, water...')
 a,b=st.columns(2)
 with a:kind=st.selectbox('Document type',['All','Report','Article','Procedure','Result'])
 with b:project=st.selectbox('Project',['All projects']+[p['id'] for p in PROJECTS])
 found=[d for d in DOCS if (kind=='All' or d['type']==kind) and (project=='All projects' or d['project']==project) and q.casefold() in ' '.join([d['title'],d['keywords'],d['summary']]).casefold()]
 st.caption(f'{len(found)} example record(s) found')
 for d in found:card(d['title'],d['summary'],d['type'],f"{d['project']} · {d['keywords']}")
 if not found:st.info('No matching documents. Try another keyword or filter.')

else:
 hero('About the prototype','From scattered files to shared knowledge','A demonstration of how a metallurgical department could organise and retrieve technical information.')
 st.markdown('### What this version demonstrates')
 for title,desc in [('Structured projects','Investigations grouped by category, status and analytical technique.'),('Linked knowledge','Reports, articles, procedures and results associated with each project.'),('Searchable library','Find example records using keywords and filters.'),('Management overview','A dashboard with project and document indicators.')]:card(title,desc,'Demo feature')
 st.warning('This website is public and read-only. All entries are fictional. Real laboratory files require an IT-approved private deployment with authentication, access controls and durable storage.')

st.markdown('<div class="footer">MET-LAB Knowledge Hub · Demonstration environment · Fictional content only</div>',unsafe_allow_html=True)
