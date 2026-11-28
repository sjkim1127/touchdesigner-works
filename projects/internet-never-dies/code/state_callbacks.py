import math

# 0 Nostalgia, 1 Connection, 2 System Collapse, 3 Reconstruction

def clamp(x,a,b): return max(a,min(b,x))

def onCook(scriptOp):
    scriptOp.clear()
    mspeed=click=lsel=0.0
    inp = scriptOp.inputs[0] if len(scriptOp.inputs)>0 else None
    if inp and inp.numChans:
        names={c.name:i for i,c in enumerate(inp.chans())}
        def g(n,d=0.0):
            i=names.get(n); return float(inp[i]) if i is not None else d
        mspeed=g('mouse_speed',0.0); click=g('click',0.0); lsel=g('lselect',0.0)

    st = scriptOp.fetch('st3', None, storeDefault=None)
    if st is None:
        st={'energy':0.0,'idle_t':10.0,'state':0.0,'collapse_t':0.0,'rebirth':0.0,'was_collapse':False}
        scriptOp.store('st3', st)

    dt = absTime.stepSeconds if absTime.stepSeconds>0 else 1/60.0
    activity = clamp(mspeed*1.4 + click*1.6 + lsel*0.2, 0.0, 2.5)
    st['idle_t'] = 0.0 if activity > 0.015 else st['idle_t'] + dt
    idle = 1.0 if st['idle_t'] > 4.5 else 0.0

    if idle:
        st['energy'] += (0.0 - st['energy']) * min(1.0, dt*0.10)
    else:
        st['energy'] += (activity*0.5 - st['energy']*0.18) * dt
    st['energy'] = clamp(st['energy'], 0.0, 1.6)
    e = st['energy']

    # Narrative targets
    if e < 0.16: target = 0.0      # Nostalgia
    elif e < 0.62: target = 1.0    # Connection
    else: target = 2.0             # Collapse candidate

    if target >= 2.0: st['collapse_t'] += dt
    else: st['collapse_t'] = max(0.0, st['collapse_t'] - dt*0.8)

    if st['collapse_t'] > 2.4: target = 2.0
    elif st['collapse_t'] > 0.9 and target >= 1.0:
        target = 1.0 + clamp((st['collapse_t']-0.9)/1.5, 0.0, 1.0)

    if st['state'] > 1.8 or st['collapse_t'] > 2.1:
        st['was_collapse'] = True

    if st['was_collapse'] and e < 0.40:
        st['rebirth'] = min(1.0, st['rebirth'] + dt*0.16)
        target = 3.0
    else:
        st['rebirth'] = max(0.0, st['rebirth'] - dt*0.35)

    if st['was_collapse'] and st['rebirth'] >= 0.999 and e < 0.10:
        st['was_collapse']=False; st['collapse_t']=0.0; st['rebirth']=0.0; target=0.0

    speed = 1.8 if 1.5 < target < 2.5 else 0.9
    st['state'] += (target - st['state']) * min(1.0, dt*speed)
    sid = clamp(st['state'], 0.0, 3.0)

    if sid < 0.5: intensity = 0.12 + 0.12*clamp(e/0.2,0,1)
    elif sid < 1.5: intensity = 0.28 + 0.45*clamp((e-0.1)/0.7,0,1)
    elif sid < 2.5: intensity = 0.72 + 0.28*clamp((st['collapse_t']-1.0)/2.0,0,1)
    else: intensity = 1.0 - 0.75*st['rebirth']

    scriptOp.numSamples = 1
    for name,val in [('state_id',sid),('state_intensity',clamp(intensity,0,1)),('idle',idle),('energy',e)]:
        c = scriptOp.appendChan(name); c[0]=float(val)
