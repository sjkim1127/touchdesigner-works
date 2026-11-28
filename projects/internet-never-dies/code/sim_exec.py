import numpy as np
import math

# INTERNET NEVER DIES - physics simulation
# Icons fall to ground, can be grabbed and thrown with mouse.

def _getp(name, default):
    try:
        return parent.InternetNeverDies.par[name].eval()
    except Exception:
        return default

def _init_state(n):
    rng = np.random.default_rng(42)
    s = {}
    s['n'] = n
    aspect = 16.0 / 9.0
    s['x'] = rng.uniform(-aspect * 0.9, aspect * 0.9, n).astype(np.float32)
    s['y'] = rng.uniform(-0.2, 0.95, n).astype(np.float32)
    s['vx'] = rng.uniform(-0.01, 0.01, n).astype(np.float32)
    s['vy'] = rng.uniform(-0.01, 0.0, n).astype(np.float32)
    s['depth'] = rng.uniform(0.0, 1.0, n).astype(np.float32)
    s['rot'] = rng.uniform(-18, 18, n).astype(np.float32)
    s['rotv'] = rng.uniform(-20, 20, n).astype(np.float32)
    s['base_scale'] = rng.uniform(0.55, 1.15, n).astype(np.float32)
    big = rng.choice(n, size=max(3, n // 24), replace=False)
    s['base_scale'][big] *= 1.8
    s['depth'][big] = rng.uniform(0.75, 1.0, len(big)).astype(np.float32)
    s['icon'] = rng.integers(0, 32, n).astype(np.float32)
    s['phase'] = rng.uniform(0, math.pi * 2, n).astype(np.float32)
    s['glitch'] = np.zeros(n, dtype=np.float32)
    s['grab'] = -1
    s['grab_off'] = np.array([0.0, 0.0], dtype=np.float32)
    s['pmx'] = 0.0
    s['pmy'] = 0.0
    s['last_lsel'] = 0.0
    s['t'] = 0.0
    return s

def onFrameStart(frame):
    pth = '/project1/INTERNET_NEVER_DIES/SIMULATION'
    tab = op(pth + '/table_sim')
    if not tab:
        return

    Ntarget = max(20, min(300, int(_getp('Iconcount', 180))))
    speed = float(_getp('Movementspeed', 1.0))
    reduced = bool(_getp('Reducedmotion', False))
    reset_pulse = False
    try:
        reset_pulse = (parent.InternetNeverDies.par.Resetsimulation.lastPulseFrame == absTime.frame)
    except Exception:
        pass

    # inputs
    state_id, state_intensity = 0.0, 0.0
    stin = op(pth + '/in_state')
    if stin and stin.numChans > 0:
        sn = {c.name: i for i, c in enumerate(stin.chans())}
        def gs(nm, d=0.0):
            i = sn.get(nm)
            return float(stin[i]) if i is not None else d
        state_id = gs('state_id', 0.0)
        state_intensity = gs('state_intensity', 0.0)

    # Panel-local input (DISPLAY container). Fallback to in_input only if panel missing.
    panel = op('/project1/INTERNET_NEVER_DIES/INPUT/panel_display')
    mx, my, lsel, inside = 0.5, 0.5, 0.0, 0.0
    used_panel = False
    if panel and panel.numChans > 0:
        pn = {c.name: i for i, c in enumerate(panel.chans())}
        def gp(nm, d=0.0):
            i = pn.get(nm)
            return float(panel[i]) if i is not None else d
        inside = gp('inside', 0.0)
        # use insideu/insidev for letterbox-correct coords
        mx = gp('insideu', gp('u', 0.5))
        my = gp('insidev', gp('v', 0.5))
        lsel = gp('lselect', 0.0)
        used_panel = True
    else:
        inp = op(pth + '/in_input')
        if inp and inp.numChans > 0:
            names = {c.name: i for i, c in enumerate(inp.chans())}
            def g(nm, d=0.0):
                i = names.get(nm)
                return float(inp[i]) if i is not None else d
            mx, my = g('mouse_u', 0.5), g('mouse_v', 0.5)
            lsel = g('lselect', 0.0)
            inside = 1.0

    S = me.fetch('sim2', None)
    if S is None or S['n'] != Ntarget or reset_pulse:
        S = _init_state(Ntarget)
        me.store('sim2', S)

    n = S['n']
    dt = absTime.stepSeconds if absTime.stepSeconds > 0 else 1.0 / 60.0
    dt = min(dt, 1.0 / 30.0)
    if reduced:
        dt *= 0.5
    sim_dt = dt * max(0.2, speed)

    # Camera-accurate mapping (no conditional normalization)
    cam = op('/project1/INTERNET_NEVER_DIES/ICON_RENDER/cam_main')
    ren = op('/project1/INTERNET_NEVER_DIES/ICON_RENDER/render_icons')
    aspect = 16.0 / 9.0
    orthow = 3.6
    try:
        orthow = float(cam.par.orthowidth.eval())
        rw = float(ren.par.resolutionw.eval())
        rh = float(ren.par.resolutionh.eval())
        if rw > 0 and rh > 0:
            aspect = rw / rh
    except Exception:
        pass
    orthoh = orthow / aspect
    # clamp panel UVs to [0,1]
    mx = 0.0 if mx < 0.0 else (1.0 if mx > 1.0 else mx)
    my = 0.0 if my < 0.0 else (1.0 if my > 1.0 else my)
    mxx = (2.0 * mx - 1.0) * (orthow * 0.5)
    myy = (2.0 * my - 1.0) * (orthoh * 0.5)
    if used_panel and inside <= 0.5:
        lsel = 0.0
    pmx, pmy = float(S.get('pmx', mxx)), float(S.get('pmy', myy))
    mvx = (mxx - pmx) / max(dt, 1e-4)
    mvy = (myy - pmy) / max(dt, 1e-4)

    x, y = S['x'], S['y']
    vx, vy = S['vx'], S['vy']
    rot, rotv = S['rot'], S['rotv']
    base_scale = S['base_scale']
    depth = S['depth']
    phase = S['phase']
    glitch = S['glitch']
    grab = int(S.get('grab', -1))
    last_lsel = float(S.get('last_lsel', 0.0))

    # grab / release
    if lsel > 0.5 and last_lsel <= 0.5:
        # pick nearest icon to mouse
        dx = x - mxx
        dy = y - myy
        d2 = dx * dx + dy * dy
        i = int(np.argmin(d2))
        if d2[i] < (0.45 * 0.45):
            grab = i
            S['grab_off'] = np.array([x[i] - mxx, y[i] - myy], dtype=np.float32)
    if lsel <= 0.5 and last_lsel > 0.5:
        if 0 <= grab < n:
            # throw with mouse velocity
            vx[grab] = np.clip(mvx * 0.03, -1.2, 1.2)
            vy[grab] = np.clip(mvy * 0.03, -1.2, 1.2)
            rotv[grab] = np.clip(mvx * 30.0, -180.0, 180.0)
        grab = -1

    grabbed = np.zeros(n, dtype=bool)
    if 0 <= grab < n and lsel > 0.5:
        grabbed[grab] = True
        off = S.get('grab_off', np.array([0.0, 0.0], dtype=np.float32))
        x[grab] = mxx + float(off[0])
        y[grab] = myy + float(off[1])
        vx[grab] = np.clip(mvx * 0.02, -1.0, 1.0)
        vy[grab] = np.clip(mvy * 0.02, -1.0, 1.0)
        rotv[grab] = rotv[grab] * 0.8 + np.clip(mvx * 15.0, -120, 120) * 0.2
    else:
        grab = -1

    # physics
    g_acc = -2.4
    halfW = orthow * 0.5
    halfH = orthoh * 0.5
    floor_y = -halfH + 0.06
    ceil_y = halfH - 0.06
    wall = halfW - 0.04
    bounce = 0.28
    friction = 0.86
    air = 0.995

    # gravity
    vy[~grabbed] += g_acc * sim_dt
    # air drag
    vx[~grabbed] *= air
    vy[~grabbed] *= air

    # integrate
    x[~grabbed] += vx[~grabbed] * sim_dt
    y[~grabbed] += vy[~grabbed] * sim_dt
    rot[~grabbed] += rotv[~grabbed] * sim_dt

    # collisions with ground
    half_h = 0.055 * base_scale * (0.6 + 0.75 * depth)
    half_w = 0.055 * base_scale * (0.6 + 0.75 * depth)
    for i in range(n):
        if grabbed[i]:
            continue
        hh = float(half_h[i])
        hw = float(half_w[i])
        if y[i] - hh < floor_y:
            y[i] = floor_y + hh
            if vy[i] < 0:
                vy[i] = -vy[i] * bounce
            vx[i] *= friction
            rotv[i] *= 0.7
            if abs(vy[i]) < 0.02:
                vy[i] = 0.0
            if abs(vx[i]) < 0.002:
                vx[i] = 0.0
            # settle rotation toward nearest flat angle
            target_rot = round(rot[i] / 90.0) * 90.0
            rot[i] += (target_rot - rot[i]) * min(1.0, sim_dt * 3.0)
            rotv[i] += (0.0 - rotv[i]) * min(1.0, sim_dt * 4.0)
        if y[i] + hh > ceil_y:
            y[i] = ceil_y - hh
            if vy[i] > 0:
                vy[i] = -vy[i] * bounce
        if x[i] - hw < -wall:
            x[i] = -wall + hw
            if vx[i] < 0:
                vx[i] = -vx[i] * bounce
        if x[i] + hw > wall:
            x[i] = wall - hw
            if vx[i] > 0:
                vx[i] = -vx[i] * bounce

    # simple pair repulsion to avoid heavy overlap
    cell = 0.16
    # spatial hash
    gx = np.floor((x + wall) / cell).astype(np.int32)
    gy = np.floor((y - floor_y) / cell).astype(np.int32)
    buckets = {}
    for i in range(n):
        key = (int(gx[i]), int(gy[i]))
        buckets.setdefault(key, []).append(i)
    for i in range(n):
        if grabbed[i]:
            continue
        for ox in (-1, 0, 1):
            for oy in (-1, 0, 1):
                key = (int(gx[i]) + ox, int(gy[i]) + oy)
                for j in buckets.get(key, []):
                    if j <= i or grabbed[j]:
                        continue
                    dx = x[i] - x[j]
                    dy = y[i] - y[j]
                    min_d = (half_w[i] + half_w[j]) * 0.72
                    d2 = dx * dx + dy * dy
                    if 1e-8 < d2 < min_d * min_d:
                        d = math.sqrt(d2)
                        nxp, nyp = dx / d, dy / d
                        push = (min_d - d) * 0.5
                        x[i] += nxp * push
                        x[j] -= nxp * push
                        y[i] += nyp * push
                        y[j] -= nyp * push
                        rv = (vx[i] - vx[j]) * nxp + (vy[i] - vy[j]) * nyp
                        if rv < 0:
                            imp = -rv * 0.35
                            vx[i] += imp * nxp; vy[i] += imp * nyp
                            vx[j] -= imp * nxp; vy[j] -= imp * nyp

    glitch *= 0.9
    alpha = np.ones(n, dtype=np.float32)

    S['x'], S['y'], S['vx'], S['vy'] = x, y, vx, vy
    S['rot'], S['rotv'] = rot, rotv
    S['glitch'] = glitch
    S['grab'] = grab
    S['pmx'], S['pmy'] = float(mxx), float(myy)
    S['last_lsel'] = float(lsel)
    S['t'] = float(S.get('t', 0.0)) + dt

    sidf = float(max(0.0, min(3.0, state_id)))
    sint = float(max(0.0, min(1.0, state_intensity)))
    scale = base_scale * (0.6 + 0.75 * depth)

    cols = ['tx', 'ty', 'tz', 'scale', 'rotz', 'icon', 'alpha', 'glitch', 'depth', 'phase', 'state_id', 'state_intensity']
    data = [
        x, y, depth * 0.5, scale, rot, S['icon'], alpha, glitch, depth, phase,
        np.full(n, sidf, dtype=np.float32), np.full(n, sint, dtype=np.float32)
    ]
    if tab.numRows != n + 1 or tab.numCols != len(cols):
        tab.clear()
        tab.appendRow(cols)
        for _ in range(n):
            tab.appendRow([0] * len(cols))
    for i in range(n):
        row = [float(d[i]) for d in data]
        tab.replaceRow(i + 1, row)
