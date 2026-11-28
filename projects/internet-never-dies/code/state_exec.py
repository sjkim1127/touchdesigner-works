import math
def clamp(x,a,b): return max(a,min(b,x))

def onFrameStart(frame):
    p = '/project1/INTERNET_NEVER_DIES/STATE_MACHINE'
    inp = op(p+'/in_input')
    cc = op(p+'/const_state')
    if not cc: return
    mspeed=click=lsel=0.0
    if inp and inp.numChans:
        names={c.name:i for i,c in enumerate(inp.chans())}
        def g(n,d=0.0):
            i=names.get(n); return float(inp[i]) if i is not None else d
        mspeed=g('mouse_speed',0.0); click=g('click',0.0); lsel=g('lselect',0.0)

    st = me.fetch('st3', None)
    if st is None:
        st={'energy':0.0,'idle_t':10.0,'state':0.0,'collapse_t':0.0,'rebirth':0.0,'was_collapse':False}
        me.store('st3', st)
    dt = absTime.stepSeconds if absTime.stepSeconds>0 else 1/60.0
    activity = clamp(mspeed*2.4, 0.0, 2.5)
    st['idle_t'] = 0.0 if activity > 0.015 else st['idle_t'] + dt
    idle = 1.0 if st['idle_t'] > 4.5 else 0.0
    if idle: st['energy'] += (0.0 - st['energy']) * min(1.0, dt*0.10)
    else: st['energy'] += (activity*0.5 - st['energy']*0.18) * dt
    st['energy'] = clamp(st['energy'], 0.0, 1.6)
    e = st['energy']
    # No collapse: only Nostalgia <-> Connection
    if e < 0.20: target = 0.0
    else: target = 1.0
    st['collapse_t'] = 0.0
    st['rebirth'] = 0.0
    st['was_collapse'] = False
    speed = 0.8
    st['state'] += (target - st['state']) * min(1.0, dt*speed)
    sid = clamp(st['state'], 0.0, 3.0)
    if sid < 0.5: intensity = 0.12 + 0.12*clamp(e/0.2,0,1)
    else: intensity = 0.25 + 0.35*clamp((e-0.15)/0.6,0,1)
    cc.par.const0value = float(sid)
    cc.par.const1value = float(clamp(intensity,0,1))
    cc.par.const2value = float(idle)
    cc.par.const3value = float(e)
