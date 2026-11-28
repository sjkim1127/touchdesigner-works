// INTERNET NEVER DIES - post fx (4-phase narrative)
uniform float uTime;
uniform float uGlitch;      // user control 0-1
uniform float uCRT;
uniform float uPixelation;
uniform float uFeedback;
uniform float uState;       // 0 Memory, 1 Overload, 2 Collapse, 3 Rebirth
uniform float uIntensity;   // 0-1
uniform float uResX;
uniform float uResY;
uniform float uMouseU;
uniform float uMouseV;
uniform float uMouseSpeed;
uniform float uClick;

float hash(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
vec3 sampleSrc(sampler2D s, vec2 uv){ return texture(s, clamp(uv,0.001,0.999)).rgb; }

out vec4 fragColor;
void main(){
    vec2 uv = vUV.st;
    vec2 res = vec2(max(uResX,1.0), max(uResY,1.0));
    float t = uTime;
    float gUser = clamp(uGlitch,0.0,1.0);
    float st = clamp(uState, 0.0, 3.0);
    float inten = clamp(uIntensity, 0.0, 1.0);

    // Phase weights
    float wMemory   = 1.0 - smoothstep(0.0, 1.0, st);
    float wOverload = 1.0 - abs(st - 1.0);
    wOverload = clamp(wOverload, 0.0, 1.0);
    float wCollapse = 1.0 - abs(st - 2.0);
    wCollapse = clamp(wCollapse, 0.0, 1.0);
    float wRebirth  = smoothstep(2.0, 3.0, st);

    // Glitch/chaos: strong only in Collapse
    float chaos = 0.0;
    float g = 0.0;

    // CRT curvature subtle in Memory, stronger in Collapse
    float crt = clamp(uCRT,0.0,1.0) * mix(0.35, 1.0, wCollapse + 0.5*wOverload);

    vec2 cuv = uv - 0.5;
    float k = 0.12 * crt;
    float r2 = dot(cuv,cuv);
    cuv = cuv * (1.0 + k*r2 + k*k*r2*r2);
    vec2 uv2 = cuv + 0.5;

    // Pixelation: gentle by default, more in Overload/Collapse
    float basePix = mix(1.0, 180.0, clamp(uPixelation,0.0,1.0));
    float pixAmt = mix(basePix, 90.0, wOverload*0.3 + wCollapse*0.6);
    vec2 puv = floor(uv2 * vec2(pixAmt * (res.x/res.y), pixAmt)) / vec2(pixAmt*(res.x/res.y), pixAmt) + 0.5/vec2(pixAmt*(res.x/res.y), pixAmt);
    float pixMix = clamp(uPixelation * 0.5 + wOverload*0.08 + wCollapse*0.35, 0.0, 1.0);
    vec2 suv = mix(uv2, puv, pixMix);

    // Frame tearing / displacement - mostly Collapse
    

    // RGB displacement / chromatic aberration - very subtle normally, strong in Collapse
    float ca = 0.0;
    float ang = t*0.25;
    vec2 dir = vec2(cos(ang), sin(ang));
    vec2 offR = dir * ca;
    vec2 offB = -dir * ca * 0.8;
    

    vec3 col;
    col.r = sampleSrc(sTD2DInputs[0], suv + offR).r;
    col.g = sampleSrc(sTD2DInputs[0], suv).g;
    col.b = sampleSrc(sTD2DInputs[0], suv + offB).b;

    // Cursor glow - gentle in Memory, more intense in Overload/Collapse
    vec2 m = vec2(uMouseU, 1.0-uMouseV);
    float md = length((uv - m) * vec2(res.x/res.y,1.0));
    float cursorGlow = exp(-md*md*0.0010) * (0.08 + uMouseSpeed*0.25);
    vec3 glowCol = mix(vec3(0.7,0.95,1.0), vec3(0.8,1.0,0.7), wOverload);
    glowCol = mix(glowCol, vec3(1.0,0.6,0.8), wCollapse);
    col += glowCol * cursorGlow * mix(0.18, 0.35, wOverload + wCollapse);

    // Mouse reactive glow (no click)
    col += glowCol * exp(-md*md*0.0015) * uMouseSpeed * 0.25;

    // Scanlines - subtle, stronger in Collapse
    float scan = sin(uv.y * res.y * 1.1) * 0.5 + 0.5;
    float scan2 = sin(uv.y * 240.0 + t*1.5) * 0.5 + 0.5;
    float scanAmt = crt * 0.015;
    col *= 1.0 - scan * scanAmt - scan2 * scanAmt * 0.4;

    // Digital noise - minimal in Memory, stronger in Collapse
    float n = hash(uv * res * 0.5 + t*50.0) - 0.5;
    col += 0.0; // noise off

    // Dithering
    float dither = (hash(floor(uv*res)) - 0.5) / 128.0;
    col += dither * 0.05;


    // Vignette
    float vig = 1.0 - smoothstep(0.45, 0.95, length(cuv)) * (0.04 + crt*0.08 + wCollapse*0.10);
    col *= vig;
    float edge = smoothstep(0.0, 0.02, uv2.x) * smoothstep(0.0,0.02,uv2.y) * smoothstep(0.0,0.02,1.0-uv2.x) * smoothstep(0.0,0.02,1.0-uv2.y);
    col *= mix(0.15, 1.0, edge);

    // Subtle bloom
    col = max(col, 0.0);
    float luma = dot(col, vec3(0.299,0.587,0.114));
    col += col * smoothstep(0.68,1.2,luma) * (0.04 + 0.08*wMemory);

    // Phase color grading
    vec3 gradeMemory = vec3(1.01, 1.00, 1.03);    // dreamy pastel blue-lilac
    vec3 gradeOver = vec3(0.99, 1.0, 1.03);       // cool, dense
    vec3 gradeCollapse = vec3(1.0, 1.0, 1.02);  // no collapse
    vec3 gradeRebirth = vec3(0.99, 1.02, 1.01);   // fresh dawn
    vec3 grade = gradeMemory*wMemory + gradeOver*wOverload + gradeCollapse*wCollapse + gradeRebirth*wRebirth;
    col *= grade;

    // Memory/Rebirth brightness lift; Collapse contrast
    col = col;
    col += (wMemory*0.04 + wRebirth*0.03 + 0.01);


    // dreamy pastel haze in Nostalgia/Rebirth
    vec3 haze = vec3(0.72, 0.86, 0.98); // sky blue
    col = mix(col, mix(col, haze, 0.08), wMemory*0.6 + wRebirth*0.3);

    col = clamp(col, 0.0, 1.0);
    fragColor = TDOutputSwizzle(vec4(col, 1.0));
}
