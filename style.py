"""Shared page styling (dark theme, motion ideas adapted from React Bits)."""

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter+Tight:wght@500;600;700;800&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap');

:root { --bg:#06080B; --ink:#EEF2F6; --soft:#A3AFBD; --mute:#64707F; --line:rgba(255,255,255,.08);
        --accent:#5EEAD4; --accent2:#38BDF8; --violet:#818CF8; }
html, body, .stApp, .stMarkdown, input, button, textarea, select { font-family:'Inter',sans-serif !important; }
.stApp { background:var(--bg); isolation:isolate; }

/* Aurora background */
.stApp::before { content:''; position:fixed; inset:-25% -15% auto -15%; height:85vh; z-index:-1; pointer-events:none;
  background: radial-gradient(38% 48% at 18% 32%, rgba(45,212,191,.20), transparent 70%),
              radial-gradient(34% 44% at 72% 18%, rgba(56,189,248,.16), transparent 70%),
              radial-gradient(28% 38% at 48% 62%, rgba(129,140,248,.12), transparent 70%);
  filter: blur(48px); animation: aurora 22s ease-in-out infinite alternate; }
@keyframes aurora { 0%{transform:translate3d(0,0,0) scale(1)} 50%{transform:translate3d(5%,3%,0) scale(1.1)} 100%{transform:translate3d(-4%,1%,0) scale(1.03)} }
/* Film grain */
.stApp::after { content:''; position:fixed; inset:0; z-index:9999; pointer-events:none; opacity:.05; mix-blend-mode:overlay;
  background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>"); }

header[data-testid="stHeader"] { background:transparent; height:0; }
[data-testid="stToolbar"], #MainMenu, footer, [data-testid="stSidebarCollapsedControl"] { display:none !important; }
.block-container { padding-top:1.4rem; padding-bottom:3rem; max-width:1240px; }

/* Reveal animation */
@keyframes rise { from{opacity:0; transform:translateY(14px); filter:blur(6px)} to{opacity:1; transform:none; filter:none} }
.rise { animation: rise .8s cubic-bezier(.16,1,.3,1) both; }

/* Nav */
.nav { display:flex; justify-content:space-between; align-items:center; padding:6px 0 26px 0; }
.brand { display:flex; align-items:center; gap:10px; font-family:'Inter Tight',sans-serif; font-weight:700; color:var(--ink); font-size:15px; letter-spacing:-.01em; }
.mark { width:22px; height:22px; border-radius:7px; background:conic-gradient(from 210deg, var(--accent), var(--accent2), var(--violet), var(--accent)); box-shadow:0 0 18px rgba(94,234,212,.45); }
.pills { display:flex; gap:8px; align-items:center; flex-wrap:wrap; }
.pill { font-family:'JetBrains Mono',monospace; font-size:11px; color:var(--soft); letter-spacing:.04em; padding:6px 11px; border-radius:999px;
        border:1px solid var(--line); background:rgba(255,255,255,.02); text-decoration:none !important; }
.pill b { color:var(--ink); font-weight:500; }
.pill.mock { color:#FBBF24; border-color:rgba(251,191,36,.35); }
a.pill:hover { border-color:rgba(94,234,212,.5); color:var(--ink); }
.live { display:inline-block; width:7px; height:7px; border-radius:50%; background:#34D399; margin-right:7px; box-shadow:0 0 0 0 rgba(52,211,153,.6); animation:pulse 2s infinite; }
@keyframes pulse { 0%{box-shadow:0 0 0 0 rgba(52,211,153,.55)} 70%{box-shadow:0 0 0 8px rgba(52,211,153,0)} 100%{box-shadow:0 0 0 0 rgba(52,211,153,0)} }

/* Hero */
.hero { position:relative; padding:34px 0 8px 0; }
.hero::before { content:''; position:absolute; inset:-30px -40px -10px -40px; z-index:-1; pointer-events:none;
  background-image: linear-gradient(rgba(255,255,255,.035) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,.035) 1px, transparent 1px);
  background-size:56px 56px; -webkit-mask-image:radial-gradient(70% 80% at 30% 40%, #000 30%, transparent 75%); mask-image:radial-gradient(70% 80% at 30% 40%, #000 30%, transparent 75%); }
.eyebrow { font-family:'JetBrains Mono',monospace; font-size:12px; letter-spacing:.14em; color:var(--soft); text-transform:uppercase; }
.headline { font-family:'Inter Tight',sans-serif; font-weight:700; font-size:clamp(44px,6.4vw,84px); line-height:.98; letter-spacing:-.045em; color:var(--ink); margin:18px 0 18px 0; }
.headline .w { display:inline-block; animation: blurin .9s cubic-bezier(.16,1,.3,1) both; }
@keyframes blurin { from{opacity:0; filter:blur(14px); transform:translateY(22px)} to{opacity:1; filter:none; transform:none} }
.shiny { background:linear-gradient(110deg, var(--accent) 30%, #E0FBFF 48%, var(--accent2) 66%); background-size:220% 100%;
         -webkit-background-clip:text; background-clip:text; color:transparent !important; animation: blurin .9s cubic-bezier(.16,1,.3,1) both, shine 5s linear infinite; }
@keyframes shine { from{background-position:120% 0} to{background-position:-120% 0} }
.sub { color:var(--soft); font-size:17px; max-width:620px; line-height:1.55; animation: rise .9s .45s cubic-bezier(.16,1,.3,1) both; }

/* Marquee (stack) */
.marquee { margin:30px 0 26px 0; overflow:hidden; border-top:1px solid var(--line); border-bottom:1px solid var(--line); padding:12px 0;
  -webkit-mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent); mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent); }
.track { display:flex; width:max-content; gap:34px; animation: scroll 38s linear infinite; }
.track span { font-family:'JetBrains Mono',monospace; font-size:12px; letter-spacing:.18em; color:var(--mute); white-space:nowrap; }
.track span.hl { color:var(--soft); }
.track i { color:var(--accent); font-style:normal; }
@keyframes scroll { to{transform:translateX(-50%)} }

/* Glass / spotlight cards */
.glass { position:relative; overflow:hidden; border-radius:20px; border:1px solid var(--line);
  background:linear-gradient(180deg, rgba(255,255,255,.045), rgba(255,255,255,.012)); backdrop-filter:blur(14px); -webkit-backdrop-filter:blur(14px);
  transition: border-color .4s ease, transform .4s cubic-bezier(.16,1,.3,1); }
.glass::before { content:''; position:absolute; inset:0; pointer-events:none; opacity:0; transition:opacity .5s ease;
  background:radial-gradient(60% 90% at 50% 0%, rgba(94,234,212,.14), transparent 70%); }
.glass:hover { border-color:rgba(94,234,212,.32); transform:translateY(-2px); }
.glass:hover::before { opacity:1; }
.glass::after { content:''; position:absolute; top:0; left:-60%; width:40%; height:100%; pointer-events:none;
  background:linear-gradient(105deg, transparent, rgba(255,255,255,.07), transparent); transform:skewX(-12deg); transition:left .9s ease; }
.glass:hover::after { left:120%; }

.kpi { padding:20px 22px 22px 22px; height:100%; }
.label { font-family:'JetBrains Mono',monospace; font-size:11px; letter-spacing:.12em; text-transform:uppercase; color:var(--mute); }
.kval { font-family:'Inter Tight',sans-serif; font-weight:700; font-size:34px; letter-spacing:-.03em; color:var(--ink); margin-top:10px; line-height:1; }
.ksub { color:var(--mute); font-size:12.5px; margin-top:8px; }

/* CountUp (CSS registered properties) */
@property --v { syntax:'<integer>'; initial-value:0; inherits:false; }
@counter-style pad3 { system:extends decimal; pad:3 "0"; }
.cu { --v: var(--t); counter-reset: v var(--v); animation: cu 1.9s cubic-bezier(.16,1,.3,1) both; }
.cu::after { content: counter(v); }
.cu.p3::after { content: counter(v, pad3); }
@keyframes cu { from{--v:0} to{--v:var(--t)} }

/* Section titles */
.sec { display:flex; align-items:baseline; gap:14px; margin:34px 0 14px 0; }
.sec .n { font-family:'JetBrains Mono',monospace; font-size:12px; color:var(--accent); letter-spacing:.1em; }
.sec .t { font-family:'Inter Tight',sans-serif; font-size:22px; font-weight:600; color:var(--ink); letter-spacing:-.02em; }
.sec .d { color:var(--mute); font-size:13px; }

/* Tabs as segmented control (works with both Streamlit tab implementations) */
.stTabs [role="tablist"] { gap:6px !important; background:rgba(255,255,255,.03); border:1px solid var(--line) !important; padding:5px !important; border-radius:999px; width:fit-content; box-shadow:none !important; }
.stTabs [role="tab"] { height:38px; padding:0 18px !important; border-radius:999px; color:var(--soft) !important; background:transparent; border:none !important; display:flex; align-items:center; transition:background .3s ease, color .3s ease; }
.stTabs [role="tab"] p { font-weight:500; font-size:14px; margin:0; }
.stTabs [role="tab"]:hover { color:var(--ink) !important; background:rgba(255,255,255,.04); }
.stTabs [role="tab"][aria-selected="true"] { background:linear-gradient(180deg, rgba(94,234,212,.20), rgba(94,234,212,.06)); color:var(--ink) !important; box-shadow:inset 0 0 0 1px rgba(94,234,212,.38); }
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"], .stTabs .react-aria-SelectionIndicator { display:none !important; }
.stTabs [role="tabpanel"] { padding-top:22px; }

/* Inputs */
.stTextInput label p, .stSelectbox label p, .stSlider label p, .stMultiSelect label p, .stRadio > label p { font-family:'JetBrains Mono',monospace !important; font-size:11px !important; letter-spacing:.12em; text-transform:uppercase; color:var(--mute) !important; }
.stTextInput input { background:rgba(255,255,255,.035) !important; border-radius:14px !important; height:48px; font-size:16px !important; color:var(--ink) !important; }
.stTextInput [data-baseweb="input"] { border-radius:14px !important; border:1px solid var(--line) !important; background:transparent !important; }
.stTextInput [data-baseweb="input"]:focus-within { border-color:rgba(94,234,212,.6) !important; box-shadow:0 0 0 4px rgba(94,234,212,.12); }
[data-baseweb="select"] > div, .stMultiSelect [data-baseweb="select"] > div { background:rgba(255,255,255,.035) !important; border-radius:14px !important; border:1px solid var(--line) !important; min-height:48px; }

/* Artist hero */
.artist { padding:30px 32px; animation: rise .8s cubic-bezier(.16,1,.3,1) both; }
.aname { font-family:'Inter Tight',sans-serif; font-weight:700; font-size:clamp(40px,5vw,64px); line-height:1; letter-spacing:-.045em; color:var(--ink); }
.ameta { font-family:'JetBrains Mono',monospace; font-size:12px; letter-spacing:.08em; color:var(--soft); text-transform:uppercase; margin:12px 0 22px 0; }
.chip { display:inline-block; padding:6px 12px; margin:0 6px 8px 0; border-radius:999px; font-size:13px; color:#CCFBF1;
        background:rgba(94,234,212,.07); border:1px solid rgba(94,234,212,.25); }
.chip.tag { color:#CBD5E1; background:rgba(148,163,184,.06); border-color:rgba(148,163,184,.2); }
.empty { color:var(--mute); font-size:13px; font-style:italic; }
.src { font-family:'JetBrains Mono',monospace; font-size:10.5px; letter-spacing:.12em; color:#4B5563; text-transform:uppercase; margin-top:14px; }

/* Score ring */
@property --s { syntax:'<number>'; initial-value:0; inherits:false; }
.ring { --s: var(--score); width:190px; height:190px; border-radius:50%; margin-left:auto; position:relative; animation: ringfill 1.8s cubic-bezier(.16,1,.3,1) both;
  background: conic-gradient(from 200deg, var(--accent) 0%, var(--accent2) calc(var(--s) * 1%), rgba(255,255,255,.07) calc(var(--s) * 1%));
  -webkit-mask: radial-gradient(farthest-side, transparent calc(100% - 12px), #000 calc(100% - 11px)); mask: radial-gradient(farthest-side, transparent calc(100% - 12px), #000 calc(100% - 11px));
  filter: drop-shadow(0 0 18px rgba(94,234,212,.35)); }
@keyframes ringfill { from{--s:0} to{--s:var(--score)} }
.ringwrap { position:relative; width:190px; height:190px; margin-left:auto; }
.ringtxt { position:absolute; inset:0; display:flex; flex-direction:column; align-items:center; justify-content:center; }
.ringtxt .num { font-family:'Inter Tight',sans-serif; font-weight:700; font-size:46px; letter-spacing:-.04em; color:var(--ink); line-height:1; }
.ringtxt .of { font-family:'JetBrains Mono',monospace; font-size:11px; color:var(--mute); letter-spacing:.1em; margin-top:6px; }
.rank { display:inline-block; font-family:'JetBrains Mono',monospace; font-size:11.5px; letter-spacing:.1em; font-weight:500; color:#04211D;
        background:linear-gradient(90deg, var(--accent), var(--accent2)); border-radius:999px; padding:6px 12px; }
.rank.off { background:rgba(255,255,255,.06); color:var(--soft); }

/* Rules checklist */
.rule { display:flex; justify-content:space-between; gap:16px; padding:11px 0; border-bottom:1px solid var(--line); font-size:14px; color:var(--ink); }
.rule:last-child { border-bottom:none; }
.rule .v { font-family:'JetBrains Mono',monospace; font-size:12.5px; color:var(--soft); white-space:nowrap; }
.ok { color:#34D399; margin-right:10px; } .no { color:var(--accent); margin-right:10px; } .no.bad { color:#FB7185; }

/* Podium */
.pod { padding:22px 24px; animation: rise .8s cubic-bezier(.16,1,.3,1) both; }
.pod .big { font-family:'Inter Tight',sans-serif; font-weight:800; font-size:64px; line-height:.9; letter-spacing:-.05em; color:transparent; -webkit-text-stroke:1px rgba(94,234,212,.55); }
.pod .nm { font-family:'Inter Tight',sans-serif; font-weight:600; font-size:22px; letter-spacing:-.02em; color:var(--ink); margin-top:16px; }
.pod .mt { font-family:'JetBrains Mono',monospace; font-size:11.5px; color:var(--mute); letter-spacing:.06em; margin-top:6px; text-transform:uppercase; }
.pod .sc { font-family:'Inter Tight',sans-serif; font-weight:700; font-size:30px; color:var(--ink); margin-top:14px; letter-spacing:-.03em; }
.pod .sc small { font-size:13px; color:var(--mute); font-weight:500; }

/* Flow */
.flow { display:grid; grid-template-columns:repeat(5,1fr); gap:12px; }
.step { padding:20px 18px 22px 18px; }
.step .k { font-family:'JetBrains Mono',monospace; font-size:11px; color:var(--accent); letter-spacing:.12em; }
.step .h { font-family:'Inter Tight',sans-serif; font-weight:600; font-size:17px; color:var(--ink); margin:12px 0 8px 0; letter-spacing:-.01em; }
.step .p { color:var(--soft); font-size:13px; line-height:1.5; }
.step.core { border-color:rgba(94,234,212,.35); }
.why { padding:24px 26px; } .why .h { font-family:'Inter Tight',sans-serif; font-weight:600; font-size:20px; color:var(--ink); margin:10px 0 8px 0; }
.why .p { color:var(--soft); font-size:14px; line-height:1.6; }

/* ---------- Motion pack ---------- */
/* Brand mark: mini equalizer */
.mark { display:flex; align-items:flex-end; gap:2px; width:22px; height:18px; background:none; box-shadow:none; border-radius:0; }
.mark i { flex:1; border-radius:2px; background:linear-gradient(to top, var(--accent), var(--accent2)); transform-origin:bottom; animation: eq .9s ease-in-out infinite alternate; }
.mark i:nth-child(1){height:60%; animation-duration:.8s} .mark i:nth-child(2){height:100%; animation-duration:1.1s; animation-delay:-.4s}
.mark i:nth-child(3){height:75%; animation-duration:.7s; animation-delay:-.2s} .mark i:nth-child(4){height:90%; animation-duration:1s; animation-delay:-.6s}

/* Hero layout + spectrum visualizer */
.hero-grid { display:flex; gap:48px; align-items:flex-end; justify-content:space-between; }
.hero-left { flex:1 1 640px; min-width:0; }
.viz { flex:0 1 340px; height:190px; display:flex; align-items:flex-end; gap:7px; margin-bottom:34px; animation: rise 1s .5s cubic-bezier(.16,1,.3,1) both; }
.viz i { flex:1; min-width:6px; border-radius:6px; height:calc(var(--h) * 1%); transform-origin:bottom;
         background:linear-gradient(to top, rgba(94,234,212,.12), var(--accent) 55%, var(--accent2));
         animation: eq var(--d) ease-in-out var(--l) infinite alternate; }
@keyframes eq { 0%{transform:scaleY(.12)} 100%{transform:scaleY(1)} }
@media (max-width: 1000px) { .viz { display:none; } }

/* Rotating headline words */
.rotator { display:inline-block; height:1.06em; overflow:hidden; vertical-align:bottom; animation: blurin .9s .3s cubic-bezier(.16,1,.3,1) both; }
.rot-track { display:flex; flex-direction:column; animation: rot 10s cubic-bezier(.75,0,.25,1) infinite; }
.rot-track span { display:block; height:1.06em; line-height:1.06em; white-space:nowrap;
  background:linear-gradient(110deg, var(--accent) 30%, #E0FBFF 48%, var(--accent2) 66%); background-size:220% 100%;
  -webkit-background-clip:text; background-clip:text; color:transparent; animation: shine 5s linear infinite; }
@keyframes rot { 0%,27%{transform:translateY(0)} 33%,60%{transform:translateY(-1.06em)} 66%,93%{transform:translateY(-2.12em)} 100%{transform:translateY(-3.18em)} }

/* Spinning gradient border (artist card) */
@property --a { syntax:'<angle>'; initial-value:0deg; inherits:false; }
.spin { position:relative; border-radius:21px; padding:1px; animation: spin 7s linear infinite, rise .8s cubic-bezier(.16,1,.3,1) both;
  background: conic-gradient(from var(--a), rgba(255,255,255,.07) 0deg, rgba(255,255,255,.07) 230deg, var(--accent) 300deg, var(--accent2) 335deg, rgba(255,255,255,.07) 360deg); }
.spin > .glass { border:none; background:linear-gradient(180deg, #0E141B, #090D12); animation:none; }
@keyframes spin { to { --a:360deg; } }

/* Staggered pop-ins */
.chip { animation: pop .55s cubic-bezier(.16,1,.3,1) both; }
@keyframes pop { from{opacity:0; transform:translateY(8px) scale(.94)} to{opacity:1; transform:none} }
.rule { animation: rise .6s cubic-bezier(.16,1,.3,1) both; }
.pod .big { transition: color .5s ease, -webkit-text-stroke-color .5s ease; }
.pod:hover .big { color:rgba(94,234,212,.16); -webkit-text-stroke-color:var(--accent); }
.step .k::before { content:''; display:inline-block; width:6px; height:6px; border-radius:50%; background:var(--accent); margin-right:8px; vertical-align:middle; animation: pulse 2.4s infinite; }

/* Respect reduced-motion settings */
@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation:none !important; transition:none !important; } }

/* Footer */
.foot { margin-top:56px; padding-top:22px; border-top:1px solid var(--line); display:flex; justify-content:space-between; gap:24px; flex-wrap:wrap; }
.foot p { color:var(--mute); font-size:12.5px; max-width:560px; line-height:1.6; margin:0; }
.foot .label { margin-bottom:6px; }
[data-testid="stExpander"] { border:1px solid var(--line) !important; border-radius:16px !important; background:rgba(255,255,255,.02); }
</style>
"""
