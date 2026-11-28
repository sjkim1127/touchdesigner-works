// INTERNET NEVER DIES - icon instancing material
uniform sampler2D sAtlas;
uniform sampler2D sData1; // tx,ty,scale,rotz
uniform sampler2D sData2; // icon,alpha,glitch,depth
uniform float uCols;
uniform float uRows;
uniform float uGlitch;

#ifdef TD_VERTEX_SHADER
out vec2 vUV;
out float vAlpha;
out float vGlitch;
out float vIcon;
flat out int vID;
void main() {
    vUV = uv[0].st;
    vID = TDInstanceID();
    // fetch per-instance data
    ivec2 texSize = textureSize(sData2, 0);
    int w = max(texSize.x, 1);
    ivec2 coord = ivec2(vID % w, vID / w);
    vec4 d2 = texelFetch(sData2, coord, 0);
    vIcon = d2.r;
    vAlpha = d2.g;
    vGlitch = d2.b;
    vec4 worldSpacePos = TDDeform(P);
    gl_Position = TDWorldToProj(worldSpacePos);
}
#endif

#ifdef TD_PIXEL_SHADER
in vec2 vUV;
in float vAlpha;
in float vGlitch;
in float vIcon;
flat in int vID;
out vec4 fragColor;
void main() {
    float cols = max(uCols, 1.0);
    float rows = max(uRows, 1.0);
    float idx = clamp(floor(vIcon + 0.5), 0.0, cols*rows - 1.0);
    float col = mod(idx, cols);
    float row = floor(idx / cols);
    // atlas UV: row 0 at top
    vec2 uv = vUV;
    uv.y = 1.0 - uv.y; // flip for TD
    vec2 cell = vec2(1.0/cols, 1.0/rows);
    vec2 base = vec2(col, row) * cell;
    // small inset to avoid bleeding
    vec2 local = clamp(uv, 0.01, 0.99);
    vec2 atluv = base + local * cell;

    // glitch UV jitter
    float g = vGlitch * uGlitch;
    atluv.x += sin(vUV.y * 40.0 + float(vID)*0.3) * 0.01 * g;
    vec4 tex = texture(sAtlas, atluv);
    if (tex.a < 0.05) discard;

    // glitch color shift
    float shift = g * 0.015;
    vec3 colrgb = tex.rgb;
    colrgb.r = texture(sAtlas, atluv + vec2(shift,0.0)).r;
    colrgb.b = texture(sAtlas, atluv - vec2(shift,0.0)).b;

    // slight digital corruption
    float scan = step(0.97, fract(vUV.y * 20.0 + float(vID)*0.1)) * g;
    colrgb = mix(colrgb, vec3(1.0-colrgb.r, colrgb.g*0.5, 1.0), scan*0.5);

    float a = tex.a * vAlpha;
    fragColor = TDOutputSwizzle(vec4(colrgb * a, a)); // premult for blending
}
#endif
