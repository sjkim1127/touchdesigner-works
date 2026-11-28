import numpy as np
import math, random

# INTERNET NEVER DIES - 4-phase simulation
# 0 Memory, 1 Overload, 2 Collapse, 3 Rebirth

def _getp(name, default):
    try:
        return parent.InternetNeverDies.par[name].eval()
    except Exception:
        return default

def _init_state(n):
    rng = np.random.default_rng(42)
    s = {}
    s['n'] = n
    # Spacious, peaceful initial layout
    s['x'] = rng.uniform(-1.35, 1.35, n).astype(np.float32)
    s['y'] = rng.uniform(-0.75, 0.75, n).astype(np.float32)
    s['vx'] = rng.uniform(-0.0015, 0.0015, n).astype(np.float32)
    s['vy'] = rng.uniform(-0.0015, 0.0015, n).astype(np.float32)
    s['depth'] = rng.uniform(0.0, 1.0, n).astype(np.float32)
    s['rot'] = rng.uniform(-25, 25, n).astype(np.float32)
    s['rotv'] = rng.uniform(-0.15, 0.15, n).astype(np.float32)
    s['base_scale'] = rng.uniform(0.55, 1.15, n).astype(np.float32)
    big = rng.choice(n, size=max(3, n//24), replace=False)
    s['base_scale'][big] *= 1.8
    s['depth'][big] = rng.uniform(0.75, 1.0, len(big)).astype(np.float32)
    s['icon'] = rng.integers(0, 32, n).astype(np.float32)
    s['phase'] = rng.uniform(0, math.pi*2, n).astype(np.float32)
    s['home_x'] = s['x'].copy()
    s['home_y'] = s['y'].copy()
    s['glitch'] = np.zeros(n, dtype=np.float32)
    s['t'] = 0.0
    s['last_click'] = 0.0
    return s

def onCook(scriptOp):
    scriptOp.isTimeSlice = False
    scriptOp.clear()

    Ntarget = max(20, min(300, int(_getp('Iconcount', 180))))
    speed = float(_getp('Movementspeed', 1.0))
    radius = float(_getp('Interactionradius', 0.25))
    attract = float(_getp('Attractionstrength', 0.6))
    repel = float(_getp('Repulsionstrength', 1.2))
    parallax = float(_getp('Parallaxstrength', 0.5))
    reduced = bool(_getp('Reducedmotion', False))
    audio_react = float(_getp('Audioreactivity', 0.5))

    reset_pulse = False
    try:
        reset_pulse = (parent.InternetNeverDies.par.Resetsimulation.lastPulseFrame == absTime.frame)
    except Exception:
        pass

    # inputs
    mx, my, lsel, mspeed, click = 0.5, 0.5, 0.0, 0.0, 0.0
    inp = scriptOp.inputs[0] if len(scriptOp.inputs) > 0 else None
    if inp and inp.numChans > 0:
        names = {c.name:i for i,c in enumerate(inp.chans())}
        def g(nm,d=0.0):
            i = names.get(nm)
            return float(inp[i]) if i is not None else d
        mx, my = g('mouse_u',0.5), g('mouse_v',0.5)
        lsel = g('lselect',0.0)
        mspeed = g('mouse_speed',0.0)
        click = g('click',0.0)

    state_id, state_intensity, idle = 0.0, 0.0, 1.0
    stin = scriptOp.inputs[2] if len(scriptOp.inputs) > 2 else None
    if stin and stin.numChans > 0:
        sn = {c.name:i for i,c in enumerate(stin.chans())}
        def gs(nm,d=0.0):
            i = sn.get(nm); return float(stin[i]) if i is not None else d
        state_id = gs('state_id',0.0)
        state_intensity = gs('state_intensity',0.0)
        idle = gs('idle',1.0)

    bass=mid=high=transient=0.0
    au = scriptOp.inputs[1] if len(scriptOp.inputs) > 1 else None
    if au and au.numChans > 0:
        an = {c.name:i for i,c in enumerate(au.chans())}
        def ga(nm,d=0.0):
            i=an.get(nm); return float(au[i]) if i is not None else d
        bass,mid,high,transient = ga('bass'),ga('mid'),ga('high'),ga('transient')

    S = scriptOp.fetch('sim2', None, storeDefault=None)
    if S is None or S['n'] != Ntarget or reset_pulse:
        S = _init_state(Ntarget)
        scriptOp.store('sim2', S)

    n = S['n']
    dt = absTime.stepSeconds if absTime.stepSeconds > 0 else 1.0/60.0
    sidf = float(max(0.0, min(3.0, state_id)))
    sint = float(max(0.0, min(1.0, state_intensity)))

    # phase weights
    wMemory = max(0.0, 1.0 - abs(sidf - 0.0))
    wOver = max(0.0, 1.0 - abs(sidf - 1.0))
    wCollapse = max(0.0, 1.0 - abs(sidf - 2.0))
    wRebirth = max(0.0, 1.0 - abs(sidf - 3.0))
    # normalize softly
    sw = wMemory+wOver+wCollapse+wRebirth + 1e-6
    wMemory,wOver,wCollapse,wRebirth = wMemory/sw,wOver/sw,wCollapse/sw,wRebirth/sw

    speed_mul = 0.38*wMemory + 0.85*wOver + 1.25*wCollapse + 0.55*wRebirth
    chaos = 0.02*wMemory + 0.28*wOver + 1.0*wCollapse + 0.08*wRebirth
    settle = 0.75*wMemory + 0.15*wOver + 0.0*wCollapse + 0.65*wRebirth

    if reduced:
        chaos *= 0.2
        speed_mul *= 0.6
        mspeed_eff = mspeed * 0.25
    else:
        mspeed_eff = mspeed

    t = S['t'] + dt * speed * speed_mul
    S['t'] = t

    x,y,vx,vy = S['x'],S['y'],S['vx'],S['vy']
    depth = S['depth']
    rot,rotv = S['rot'],S['rotv']
    base_scale = S['base_scale']
    phase = S['phase']
    home_x,home_y = S['home_x'],S['home_y']
    glitch = S['glitch']

    aspect = 16.0/9.0
    mxx = (mx - 0.5) * 2.0 * aspect
    myy = (my - 0.5) * 2.0

    bass_f,mid_f,high_f,trans_f = bass*audio_react, mid*audio_react, high*audio_react, transient*audio_react

    # Base drift - gentle in Memory, intense in Collapse
    ang = t * (0.08 + 0.22*depth) + phase
    drift_amp = 0.0008*wMemory + 0.0025*wOver + 0.006*wCollapse + 0.0015*wRebirth
    vx += np.cos(ang) * drift_amp * (0.6 + 0.8*depth) * (1.0 + chaos)
    vy += np.sin(ang*0.9 + phase*0.3) * drift_amp * 0.8 * (0.6 + 0.8*depth) * (1.0 + chaos)

    # Idle settle / rebirth return
    if idle > 0.5 or wRebirth > 0.3:
        pull = settle * (0.0007 + 0.0015*wRebirth)
        vx += (home_x - x) * pull
        vy += (home_y - y) * pull

    # Mouse interaction
    dxm = x - mxx
    dym = y - myy
    distm = np.sqrt(dxm*dxm + dym*dym) + 1e-5
    near = (distm < radius).astype(np.float32)

    # Attraction (gentle in Memory)
    if mspeed_eff < 0.9:
        strength = attract * (1.0 - np.clip(distm / max(radius,1e-4), 0, 1)) * near
        k = 0.0018*wMemory + 0.003*wOver + 0.002*wCollapse + 0.0025*wRebirth
        vx -= (dxm / distm) * strength * k
        vy -= (dym / distm) * strength * k

    # Rapid movement repels/scatters
    if mspeed_eff > 0.25:
        rep = repel * mspeed_eff * (1.0 - np.clip(distm / (radius*1.6), 0, 1))
        k = 0.002*wMemory + 0.004*wOver + 0.006*wCollapse + 0.003*wRebirth
        vx += (dxm / distm) * rep * k
        vy += (dym / distm) * rep * k

    # Click impulse - stronger in Overload/Collapse
    if click > 0.5 and S.get('last_click',0.0) <= 0.5:
        imp = (1.0 - np.clip(distm / (radius*1.3), 0, 1))
        k = 0.015*wMemory + 0.03*wOver + 0.045*wCollapse + 0.02*wRebirth
        vx += (dxm / distm) * imp * k
        vy += (dym / distm) * imp * k
        glitch = np.clip(glitch + imp * (0.15*wOver + 0.7*wCollapse), 0, 1)
    S['last_click'] = click

    # Audio reactivity
    vx += np.cos(phase + t*2.0) * bass_f * 0.001
    vy += np.sin(phase*1.3 + t*2.0) * mid_f * 0.001
    rng_audio = np.random.default_rng(int(t*100) % 10000)
    glitch = np.clip(glitch + high_f*0.004 + trans_f*0.08*wCollapse*rng_audio.random(n).astype(np.float32), 0, 1)

    # Phase-specific behavior
    # Overload: density/duplication feel through clustering and agitation
    if wOver > 0.01:
        vx += (mxx - x) * 0.00035 * wOver * (0.4 + 0.6*sint)
        vy += (myy - y) * 0.00035 * wOver * (0.4 + 0.6*sint)
        vx += np.sin(t*2.2 + phase*4.0) * 0.0018 * wOver
        vy += np.cos(t*2.0 + phase*3.5) * 0.0018 * wOver
    # Collapse: climax chaos
    if wCollapse > 0.01:
        vx += np.sin(t*5.0 + phase*8.0) * 0.005 * wCollapse
        vy += np.cos(t*4.2 + phase*7.0) * 0.005 * wCollapse
        glitch = np.clip(glitch + 0.015*wCollapse, 0, 1)
    # Rebirth: reconstruct
    if wRebirth > 0.01:
        vx += (home_x - x) * 0.0018 * wRebirth
        vy += (home_y - y) * 0.0018 * wRebirth
        glitch *= (1.0 - 0.06*wRebirth)

    # Gentle collisions
    rng = np.random.default_rng(int(t*60) % 2**31)
    for _ in range(min(n, 140)):
        i = int(rng.integers(0, n)); j = int(rng.integers(0, n))
        if i == j: continue
        ddx = x[i]-x[j]; ddy = y[i]-y[j]
        d2 = ddx*ddx + ddy*ddy
        min_d = 0.085 * (base_scale[i]+base_scale[j]) * 0.5
        if 1e-8 < d2 < min_d*min_d:
            d = math.sqrt(d2)
            push = (min_d - d) * 0.018
            nxp, nyp = ddx/d, ddy/d
            vx[i] += nxp*push; vy[i] += nyp*push
            vx[j] -= nxp*push; vy[j] -= nyp*push

    # Damping / clamp
    damp = 0.988*wMemory + 0.984*wOver + 0.975*wCollapse + 0.985*wRebirth
    if reduced: damp = min(damp, 0.965)
    vx *= damp; vy *= damp
    vmax = 0.018*wMemory + 0.038*wOver + 0.075*wCollapse + 0.025*wRebirth
    vmax *= (0.5 if reduced else 1.0)
    spd = np.sqrt(vx*vx+vy*vy) + 1e-6
    mask = spd > vmax
    vx[mask] *= vmax/spd[mask]; vy[mask] *= vmax/spd[mask]

    x += vx * (1.0 + bass_f*0.25)
    y += vy * (1.0 + bass_f*0.25)

    # Wrap
    limx = aspect + 0.22
    limy = 1.18
    x = (x + limx) % (2*limx) - limx
    y = (y + limy) % (2*limy) - limy

    # Rotation - calm in Memory
    rot_noise = 0.002*wMemory + 0.008*wOver + 0.03*wCollapse + 0.004*wRebirth
    rotv += np.sin(phase + t*0.5) * rot_noise * chaos
    rotv *= 0.985
    rot += rotv * speed * (0.3 if reduced else 1.0)

    # Glitch decay
    glitch *= (0.97*wMemory + 0.95*wOver + 0.93*wCollapse + 0.90*wRebirth)
    alpha = np.clip(1.0 - glitch*0.25*wCollapse - glitch*0.1*wOver, 0.35, 1.0)

    # Scale/depth/parallax
    parallax_f = parallax
    scale = base_scale * (0.6 + 0.75*depth) * (1.0 + bass_f*0.12)
    # in Memory, slightly larger breathing; in Collapse, jittery
    scale *= (1.0 + 0.02*np.sin(t*0.7 + phase)*wMemory)
    scale *= (1.0 + (np.random.default_rng(int(t*30)%10000).random(n).astype(np.float32)-0.5)*0.08*wCollapse)

    S['x'],S['y'],S['vx'],S['vy'] = x,y,vx,vy
    S['rot'],S['rotv'] = rot,rotv
    S['glitch'] = glitch

    scriptOp.numSamples = n
    def out(name, arr):
        c = scriptOp.appendChan(name)
        c.vals = arr.astype(np.float32).tolist()

    out('tx', x)
    out('ty', y)
    out('tz', depth * 0.5 * (0.7 + parallax_f*0.6))
    out('scale', scale)
    out('rotz', rot)
    out('icon', S['icon'])
    out('alpha', alpha)
    out('glitch', glitch)
    out('depth', depth)
    out('phase', phase)
    out('state_id', np.full(n, sidf, dtype=np.float32))
    out('state_intensity', np.full(n, sint, dtype=np.float32))
