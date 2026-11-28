import random
def onFrameStart(frame):
    p='/project1/INTERNET_NEVER_DIES/DESKTOP_UI'
    inp=op(p+'/in_input')
    cc=op(p+'/const_ui')
    if not cc: return
    mspeed=0.0
    if inp and inp.numChans:
        names={c.name:i for i,c in enumerate(inp.chans())}
        if 'mouse_speed' in names: mspeed=float(inp[names['mouse_speed']])
    st=me.fetch('ui',None)
    if st is None:
        st={'slots':[{'a':0.0,'x':-0.3,'y':0.2,'life':0.0},{'a':0.0,'x':0.2,'y':-0.1,'life':0.0},{'a':0.0,'x':0.0,'y':0.3,'life':0.0}],'last':0.0,'i':0}
        me.store('ui',st)
    dt=absTime.stepSeconds if absTime.stepSeconds>0 else 1/60.0
    burst = 1.0 if mspeed > 0.45 else 0.0
    st['cool']=max(0.0, st.get('cool',0.0)-dt)
    if burst>0.5 and st.get('cool',0.0)<=0.0:
        i=st['i']%3
        st['slots'][i]={'a':1.0,'x':random.uniform(-0.55,0.55),'y':random.uniform(-0.3,0.35),'life':2.8}
        st['i']+=1
        st['cool']=2.5

    for s in st['slots']:
        s['life']=max(0.0,s['life']-dt)
        if s['life']<=0: s['a']=max(0.0,s['a']-dt*0.7)
        else: s['a']=min(1.0,s['a']+dt*2.0)
    vals=[]
    for k in range(3):
        s=st['slots'][k]; vals += [float(s['a']),float(s['x']),float(s['y'])]
    for i,v in enumerate(vals):
        setattr(cc.par, f'const{i}value', v)
