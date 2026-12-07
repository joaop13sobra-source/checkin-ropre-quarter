# Kit visual para decks livres no motor do check-in (1600x900, vermelho V4, Colli&Co no rodapé).
# Componentes validados em 27/11/2026 num deck de aprovação de estrutura de campanha: divisor com foto real,
# setas de jornada, celular (formulário do Meta, WhatsApp, reel), escada de valor, barras de peso, pirâmide de níveis,
# personas, organograma de campanhas, públicos com alcance, mockup de planilha, funil em trapézios, linha do tempo,
# palavras-chave, negativas, anúncio na busca do Google e duas trilhas lado a lado.
# Uso: ver references/playbook-visual.md e assets/exemplo/deck-visual-exemplo.py. Nada de cliente aqui dentro.

CSS = """
<style>
  .vs-k { font:700 11.5px/1 "IBM Plex Mono",monospace; letter-spacing:.07em; text-transform:uppercase; color:var(--v4-red); }
  .vs-k.m { color:var(--ink-soft); } .vs-k.g { color:var(--safe); }
  .vs-t { font-size:20px; font-weight:700; color:var(--ink); line-height:1.25; margin-top:6px; }
  .vs-d { font-size:15.5px; color:var(--ink-soft); line-height:1.45; margin-top:6px; }
  .vs-d b { color:var(--ink); }
  .card.vs { padding:16px 18px; border-radius:18px; }
  .card.vs.hi { border-color:rgba(229,9,20,.45); background:linear-gradient(160deg,#fff 0%,#fff3f2 100%); }
  .card.vs.ok { border-color:rgba(30,138,76,.35); background:linear-gradient(160deg,#fff 0%,#f1faf4 100%); }
  .vs-grid { display:grid; gap:14px; } .c2 { grid-template-columns:repeat(2,1fr); } .c3 { grid-template-columns:repeat(3,1fr); } .c4 { grid-template-columns:repeat(4,1fr); }
  .vs-ic { width:44px; height:44px; border-radius:13px; display:grid; place-items:center; background:rgba(229,9,20,.08); color:var(--v4-red); flex-shrink:0; }
  .vs-ic .icon { width:22px; height:22px; }
  .vs-fonte { position:absolute; left:290px; right:300px; bottom:47px; z-index:9; font:500 11px/1.35 "IBM Plex Mono",monospace; color:rgba(20,20,20,.45); white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
  .vs-tag { display:inline-flex; align-items:center; gap:6px; padding:5px 11px; border-radius:999px; font:700 10.5px/1 "IBM Plex Mono",monospace; letter-spacing:.05em; text-transform:uppercase; }
  .vs-tag.ok { color:var(--safe); background:rgba(30,138,76,.1); } .vs-tag.pa { color:var(--care); background:rgba(176,100,0,.1); } .vs-tag.no { color:var(--v4-red); background:rgba(229,9,20,.08); }
  .vs-tag::before { content:""; width:7px; height:7px; border-radius:50%; background:currentColor; }

  /* divisor com foto */
  .slide.div-foto { background:#f6f3f1; padding:0; }
  .div-foto .df-txt { position:absolute; left:110px; top:0; bottom:0; width:640px; display:flex; flex-direction:column; justify-content:center; z-index:2; }
  .div-foto .df-n { font:700 15px/1 "IBM Plex Mono",monospace; color:var(--v4-red); letter-spacing:.08em; }
  .div-foto h1 { margin:18px 0 0; font-size:78px; line-height:1.02; letter-spacing:-.04em; color:#7f1d1d; }
  .div-foto p { margin-top:22px; font-size:24px; line-height:1.4; color:var(--ink-soft); max-width:520px; }
  .div-foto .df-chips { display:flex; gap:10px; flex-wrap:wrap; margin-top:26px; }
  .div-foto .df-chips span { border:1px solid rgba(127,29,29,.25); color:#7f1d1d; border-radius:999px; padding:7px 14px; font-size:14px; background:#fff; }
  .div-foto .df-img { position:absolute; right:0; top:0; bottom:0; width:54%; }
  .div-foto .df-img img { width:100%; height:100%; object-fit:cover; }
  .div-foto .df-img::before { content:""; position:absolute; inset:0; background:linear-gradient(90deg,#f6f3f1 0%,rgba(246,243,241,0) 28%); z-index:1; }
  .div-foto .df-eyebrow { font:600 12px/1 "IBM Plex Mono",monospace; letter-spacing:.1em; text-transform:uppercase; color:rgba(20,20,20,.45); margin-bottom:40px; }

  /* setas de jornada (chevrons) */
  .chev { display:flex; gap:0; align-items:stretch; }
  .chev > div { flex:1; position:relative; padding:16px 26px 16px 34px; color:#fff; clip-path:polygon(0 0,calc(100% - 22px) 0,100% 50%,calc(100% - 22px) 100%,0 100%,22px 50%); margin-left:-14px; min-height:96px; display:flex; flex-direction:column; justify-content:center; }
  .chev > div:first-child { clip-path:polygon(0 0,calc(100% - 22px) 0,100% 50%,calc(100% - 22px) 100%,0 100%); margin-left:0; padding-left:22px; }
  .chev b { font-size:17px; line-height:1.15; } .chev small { display:block; font:600 10.5px/1.3 "IBM Plex Mono",monospace; letter-spacing:.04em; text-transform:uppercase; opacity:.82; margin-top:5px; }
  .chev .icon { width:22px; height:22px; margin-bottom:6px; }
  .chev-cap { display:flex; } .chev-cap > div { flex:1; padding:10px 12px 0 18px; font-size:13.5px; color:var(--ink-soft); line-height:1.4; }
  .lane-l { font:700 12px/1 "IBM Plex Mono",monospace; letter-spacing:.07em; text-transform:uppercase; margin-bottom:10px; display:flex; align-items:center; gap:10px; }

  /* celular */
  .phone { width:262px; height:530px; border-radius:44px; background:#141414; padding:11px; box-shadow:0 24px 50px rgba(20,20,20,.25); flex-shrink:0; position:relative; }
  .phone::before { content:""; position:absolute; top:20px; left:50%; transform:translateX(-50%); width:90px; height:22px; border-radius:20px; background:#141414; z-index:3; }
  .screen { width:100%; height:100%; border-radius:34px; overflow:hidden; background:#fff; position:relative; display:flex; flex-direction:column; }
  .ig-top { padding:40px 12px 8px; display:flex; align-items:center; gap:9px; border-bottom:1px solid #eee; }
  .ig-top img { width:32px; height:32px; border-radius:50%; border:1px solid #eee; background:#fff; object-fit:contain; }
  .ig-top b { font-size:13px; color:#111; display:block; } .ig-top span { font-size:11px; color:#888; }
  .if-card { margin:10px 12px; border:1px solid #e6e6e6; border-radius:16px; padding:14px; }
  .if-card h5 { margin:0; font-size:15px; color:#111; line-height:1.25; }
  .if-prog { height:4px; border-radius:4px; background:#eee; margin:12px 0 14px; overflow:hidden; } .if-prog i { display:block; height:100%; width:25%; background:var(--v4-red); }
  .if-q { font-size:14px; font-weight:700; color:#111; margin-bottom:10px; }
  .if-o { display:flex; align-items:center; gap:8px; border:1px solid #ddd; border-radius:10px; padding:7px 9px; font-size:11.5px; color:#222; margin-bottom:7px; line-height:1.25; }
  .if-o::before { content:""; width:14px; height:14px; border-radius:50%; border:2px solid #aaa; flex-shrink:0; }
  .if-o.on { border-color:var(--v4-red); background:#fff1f0; } .if-o.on::before { border-color:var(--v4-red); background:radial-gradient(var(--v4-red) 45%,transparent 50%); }
  .if-btn { margin:6px 14px 0; background:var(--v4-red); color:#fff; text-align:center; border-radius:10px; padding:11px; font-weight:700; font-size:14px; }
  .wa-scr { background:#efe7dd; flex:1; padding:12px 10px; display:flex; flex-direction:column; gap:8px; overflow:hidden; }
  .wa-top { background:#075e54; color:#fff; padding:40px 12px 10px; display:flex; align-items:center; gap:10px; }
  .wa-top img { width:34px; height:34px; border-radius:50%; background:#fff; object-fit:contain; } .wa-top b { font-size:14px; display:block; } .wa-top span { font-size:11px; opacity:.8; }
  .wb { max-width:90%; padding:7px 9px; border-radius:10px; font-size:11.5px; line-height:1.4; color:#111; box-shadow:0 1px 1px rgba(0,0,0,.08); white-space:pre-line; }
  .wb.out { align-self:flex-end; background:#d9fdd3; border-top-right-radius:3px; } .wb.in { align-self:flex-start; background:#fff; border-top-left-radius:3px; }
  .wb.auto { align-self:flex-end; background:#e9f3e6; color:#666; font-style:italic; font-size:11.5px; }
  .wb .robo { display:block; font:700 9.5px/1 "IBM Plex Mono",monospace; color:#999; margin-bottom:4px; font-style:normal; letter-spacing:.05em; }
  .wave { display:flex; gap:2px; align-items:center; height:20px; margin:2px 0 4px; } .wave i { width:3px; border-radius:2px; background:#5b8f84; }
  .reel { position:relative; flex:1; background:#000; } .reel img { width:100%; height:100%; object-fit:cover; opacity:.92; }
  .reel-cta { position:absolute; left:12px; right:12px; bottom:16px; background:#fff; border-radius:10px; padding:10px 12px; display:flex; justify-content:space-between; align-items:center; font-size:12.5px; color:#111; }
  .reel-cta b { background:var(--v4-red); color:#fff; padding:7px 12px; border-radius:8px; font-size:12px; }
  .reel-cap { position:absolute; left:12px; right:12px; bottom:70px; color:#fff; font-size:12.5px; line-height:1.4; text-shadow:0 1px 3px rgba(0,0,0,.6); }
  .reel-tag { position:absolute; top:46px; left:12px; color:#fff; font-size:12px; font-weight:700; display:flex; align-items:center; gap:7px; text-shadow:0 1px 3px rgba(0,0,0,.6); }
  .reel-tag img { width:26px; height:26px; border-radius:50%; background:#fff; object-fit:contain; }

  /* mini-telas das perguntas */
  .qscr { background:#fff; border:1px solid var(--line); border-radius:18px; padding:14px 16px; }
  .qscr .n { width:30px; height:30px; border-radius:50%; background:var(--v4-red); color:#fff; display:grid; place-items:center; font-weight:700; font-size:15px; }
  .qscr h4 { margin:0; font-size:17px; color:var(--ink); line-height:1.25; }
  .qscr .ops { display:flex; flex-wrap:wrap; gap:6px; margin-top:10px; }
  .qscr .ops span { font-size:12.5px; padding:6px 10px; border-radius:999px; background:#f3f3f3; color:var(--ink); }
  .qscr .ops span.x { background:rgba(229,9,20,.08); color:var(--v4-red); font-weight:600; }
  .qscr .ops span.up { background:rgba(30,138,76,.1); color:#13633a; font-weight:600; }

  /* escada de valor (cascata) */
  .wf { display:flex; align-items:flex-end; gap:26px; height:400px; padding:0 10px; border-bottom:2px solid var(--ink); }
  .wf .col { flex:1; display:flex; flex-direction:column; align-items:center; justify-content:flex-end; height:100%; }
  .wf .bar { width:100%; border-radius:14px 14px 0 0; background:linear-gradient(180deg,var(--v4-red),#7f1d1d); position:relative; }
  .wf .bar.ref { background:linear-gradient(180deg,#b9b4b4,#8f8a8a); }
  .wf .bar.fin { background:linear-gradient(180deg,#2fae63,#13633a); }
  .wf .v { font:700 26px/1 "IBM Plex Sans",sans-serif; letter-spacing:-.02em; color:var(--ink); margin-bottom:8px; white-space:nowrap; }
  .wf .t { position:absolute; top:10px; left:0; right:0; text-align:center; } .wf .t span { display:inline-block; width:36px; height:36px; line-height:36px; border-radius:10px; background:#fff; font-weight:700; font-size:18px; }
  .wf-l { display:flex; gap:26px; padding:12px 10px 0; } .wf-l > div { flex:1; text-align:center; font-size:15px; font-weight:700; color:var(--ink); line-height:1.3; }
  .wf-l small { display:block; font-size:12.5px; font-weight:500; color:var(--ink-soft); margin-top:3px; }

  /* barras de peso */
  .vs-w { display:grid; grid-template-columns:240px 1fr 58px 58px; gap:10px; align-items:center; margin:6px 0; }
  .vs-w .l { font-size:15px; color:var(--ink); line-height:1.2; }
  .vs-w .t { position:relative; height:18px; background:rgba(20,20,20,.05); border-radius:6px; }
  .vs-w .t::before { content:""; position:absolute; left:50%; top:-3px; bottom:-3px; width:2px; background:rgba(20,20,20,.35); }
  .vs-w .t i { position:absolute; top:0; bottom:0; border-radius:6px; }
  .vs-w .v { font:700 13.5px/1 "IBM Plex Mono",monospace; text-align:right; color:var(--ink); } .vs-w .v.m { color:var(--ink-soft); font-weight:500; }
  .vs-dimh { display:flex; align-items:center; gap:10px; font-size:17px; font-weight:700; color:var(--ink); margin:14px 0 4px; }
  .vs-dimh span { font-size:22px; }

  /* pirâmide de tiers */
  .pyr { display:flex; flex-direction:column; align-items:center; gap:8px; }
  .pyr > div { height:74px; display:grid; grid-template-columns:64px 1fr auto; align-items:center; gap:16px; padding:0 34px; color:#fff; clip-path:polygon(28px 0,calc(100% - 28px) 0,100% 100%,0 100%); }
  .pyr .L { font-size:34px; font-weight:700; } .pyr b { font-size:19px; display:block; } .pyr small { font-size:13.5px; opacity:.88; display:block; margin-top:2px; }
  .pyr .q { font:700 13px/1.2 "IBM Plex Mono",monospace; text-align:right; opacity:.9; }
  .b-S { background:#13633a; } .b-A { background:#2f9a5c; } .b-B { background:#d9971a; } .b-C { background:#e06b2c; } .b-E { background:#8f8a8a; }
  .vs-badge { width:46px; height:46px; border-radius:13px; display:grid; place-items:center; font-size:23px; font-weight:700; color:#fff; flex-shrink:0; }

  /* personas */
  .pers { background:#fff; border:1px solid var(--line); border-radius:20px; padding:16px 18px; display:flex; flex-direction:column; gap:10px; }
  .pers .em { width:52px; height:52px; border-radius:16px; background:#f6f1ef; display:grid; place-items:center; font-size:28px; }
  .pers .vb { height:12px; border-radius:6px; background:rgba(20,20,20,.06); overflow:hidden; } .pers .vb i { display:block; height:100%; border-radius:6px; }
  .pers .val { font-size:28px; font-weight:700; letter-spacing:-.03em; color:var(--ink); }

  /* árvore de campanhas */
  .tree { display:flex; flex-direction:column; align-items:center; }
  .tnode { background:#fff; border:1px solid var(--line); border-radius:16px; padding:12px 18px; text-align:center; position:relative; }
  .tnode.root { background:linear-gradient(145deg,#280001,#4a0004); color:#fff; border:none; }
  .tnode.camp { background:var(--hero); color:#fff; border:none; min-width:600px; }
  .tnode b { font-size:18px; display:block; line-height:1.25; } .tnode small { font-size:13px; opacity:.85; display:block; margin-top:3px; }
  .tline { width:2px; height:30px; background:rgba(20,20,20,.25); }
  .tbranch { display:flex; gap:60px; position:relative; }
  .tsets { display:grid; grid-template-columns:repeat(2,1fr); gap:8px; margin-top:0; }
  .tsets div { background:#fff; border:1px solid var(--line); border-radius:12px; padding:12px 13px; font-size:15px; color:var(--ink); text-align:left; line-height:1.3; }
  .tsets div b { font:700 11px/1 "IBM Plex Mono",monospace; color:var(--v4-red); display:block; margin-bottom:3px; }

  /* públicos */
  .aud { background:#fff; border:1px solid var(--line); border-radius:20px; padding:18px 20px; display:flex; flex-direction:column; gap:10px; }
  .aud.hi { border-color:rgba(229,9,20,.45); background:linear-gradient(160deg,#fff 0%,#fff3f2 100%); }
  .aud .em { font-size:34px; } .aud h4 { margin:0; font-size:19px; color:var(--ink); line-height:1.25; }
  .aud p { margin:0; font-size:13.5px; color:var(--ink-soft); line-height:1.4; }
  .rb { display:grid; grid-template-columns:96px 1fr 92px; gap:8px; align-items:center; font-size:12.5px; color:var(--ink-soft); }
  .rb .tr { height:12px; border-radius:6px; background:rgba(20,20,20,.06); overflow:hidden; } .rb .tr i { display:block; height:100%; border-radius:6px; background:linear-gradient(90deg,#7f1d1d,var(--v4-red)); }
  .rb b { font:700 12.5px IBM Plex Mono,monospace; color:var(--ink); text-align:right; }

  /* planilha */
  .sheet { background:#fff; border:1px solid #dadce0; border-radius:14px; overflow:hidden; box-shadow:0 18px 40px rgba(20,20,20,.08); }
  .sheet-bar { background:#f1f3f4; padding:9px 14px; display:flex; align-items:center; gap:10px; font-size:13px; color:#3c4043; border-bottom:1px solid #dadce0; }
  .sheet-bar i { width:18px; height:22px; background:#0f9d58; border-radius:3px; display:inline-block; }
  .sheet table { width:100%; border-collapse:collapse; font-size:12.5px; }
  .sheet th { padding:8px 9px; text-align:left; font-weight:700; color:#fff; font-size:11.5px; line-height:1.2; border-right:1px solid rgba(255,255,255,.25); }
  .sheet th.r { background:#c8102e; } .sheet th.g { background:#34452d; } .sheet th.m { background:#5f5f5f; }
  .sheet td { padding:8px 9px; border-bottom:1px solid #e8eaed; border-right:1px solid #f1f1f1; color:#202124; vertical-align:top; line-height:1.35; }
  .sheet .grp td { font:700 10.5px/1 "IBM Plex Mono",monospace; letter-spacing:.05em; text-transform:uppercase; padding:6px 9px; }
  .sheet .t-S { background:#d4eddc; color:#13633a; font-weight:700; text-align:center; } .sheet .t-A { background:#e3f2df; color:#2f7a3f; font-weight:700; text-align:center; }
  .sheet .t-C { background:#fbe1d0; color:#b4501f; font-weight:700; text-align:center; } .sheet .t-B { background:#fff1c9; color:#8a5f00; font-weight:700; text-align:center; }
  .sheet .et { display:inline-block; padding:3px 8px; border-radius:999px; font-size:11.5px; font-weight:600; background:#e8f5ec; color:#13633a; white-space:nowrap; }
  .sheet .et.l { background:#eee; color:#555; } .sheet .et.q { background:#fff1c9; color:#8a5f00; }

  /* funil de etapas */
  .fun9 { display:flex; flex-direction:column; align-items:center; gap:5px; }
  .fun9 > div { height:52px; display:flex; flex-direction:column; align-items:center; justify-content:center; color:#fff; font-weight:700; font-size:16px; clip-path:polygon(0 0,100% 0,calc(100% - 18px) 100%,18px 100%); text-align:center; line-height:1.15; }
  .fun9 small { display:block; font:600 10px/1.2 "IBM Plex Mono",monospace; letter-spacing:.05em; text-transform:uppercase; opacity:.85; margin-top:2px; }
  .exits { display:flex; gap:10px; margin-top:12px; justify-content:center; }
  .exits div { padding:10px 18px; border-radius:12px; color:#fff; font-weight:700; font-size:15px; text-align:center; } .exits small { display:block; font-size:11px; font-weight:500; opacity:.85; }

  /* linha do tempo */
  .tl { position:relative; display:grid; grid-template-columns:repeat(6,1fr); gap:14px; padding-top:34px; }
  .tl::before { content:""; position:absolute; top:48px; left:4%; right:4%; height:3px; background:linear-gradient(90deg,var(--v4-red),#13633a); border-radius:3px; }
  .tl > div { position:relative; text-align:center; }
  .tl .dot { width:32px; height:32px; border-radius:50%; background:#fff; border:4px solid var(--v4-red); margin:0 auto; position:relative; z-index:2; }
  .tl .dot.on { background:var(--v4-red); } .tl .dot.g { border-color:#13633a; } .tl .dot.st { border-color:#8f8a8a; background:#e6e6e6; }
  .tl .d { font:700 13.5px/1 "IBM Plex Mono",monospace; color:var(--v4-red); margin-top:12px; letter-spacing:.04em; } .tl .d.g { color:#13633a; } .tl .d.st { color:#666; }
  .tl b { display:block; font-size:20px; color:var(--ink); margin-top:8px; line-height:1.25; }
  .tl p { font-size:15.5px; color:var(--ink-soft); line-height:1.4; margin:6px 0 0; }

  /* decisões */
  .dec { background:#fff; border:1px solid var(--line); border-radius:18px; padding:13px 16px 12px; min-height:0; display:flex; flex-direction:column; gap:8px; }
  .dec .top { display:flex; align-items:center; gap:10px; } .dec .num { font:700 13px/1 "IBM Plex Mono",monospace; color:var(--v4-red); }
  .dec b { font-size:18px; color:var(--ink); line-height:1.25; } .dec p { margin:0; font-size:14.5px; color:var(--ink-soft); line-height:1.4; flex:1; }
  .dec .who { align-self:flex-start; font-size:13.5px; padding:5px 10px; border-radius:999px; background:#f4f1ef; color:var(--ink); }
  .ia-arrow { display:flex; flex-direction:column; align-items:center; justify-content:center; gap:8px; color:var(--v4-red); font-weight:700; }
  .ia-arrow .bot { width:64px; height:64px; border-radius:20px; background:var(--hero); color:#fff; display:grid; place-items:center; font-size:30px; box-shadow:0 12px 28px rgba(229,9,20,.3); }
  .ia-arrow small { font:700 11px/1.3 "IBM Plex Mono",monospace; letter-spacing:.05em; text-transform:uppercase; color:var(--ink-soft); text-align:center; }

  /* Google */
  .g-kw { display:flex; flex-wrap:wrap; gap:6px; margin-top:8px; }
  .g-kw span { font:500 12.5px/1.2 "IBM Plex Mono",monospace; padding:6px 9px; border-radius:8px; background:#f4ece6; color:#7f1d1d; }
  .g-kw span.p { background:#f1f1f1; color:#888; text-decoration:line-through; } .g-kw span.c { background:#fff4dc; color:#8a5f00; }
  .g-col { background:#fff; border:1px solid var(--line); border-radius:18px; padding:16px; display:flex; flex-direction:column; gap:12px; }
  .g-col h4 { margin:0; display:flex; align-items:center; gap:10px; font-size:18px; color:var(--ink); }
  .g-col h4 i { font-style:normal; font:700 12px/1 "IBM Plex Mono",monospace; color:#fff; background:var(--v4-red); border-radius:8px; padding:6px 8px; }
  .g-grp b { font-size:14px; color:var(--ink); display:block; }
  .g-pct { font:700 12px/1 "IBM Plex Mono",monospace; color:var(--ink-soft); }
  .serp { background:#fff; border:1px solid #dadce0; border-radius:18px; padding:20px 22px; box-shadow:0 18px 40px rgba(20,20,20,.08); font-family:Arial,Helvetica,sans-serif; }
  .serp-q { display:flex; align-items:center; gap:10px; border:1px solid #dfe1e5; border-radius:24px; padding:10px 18px; font-size:15px; color:#202124; margin-bottom:16px; }
  .serp-q::before { content:"🔍"; }
  .serp-sp { font-size:12px; font-weight:700; color:#202124; } .serp-url { font-size:13px; color:#202124; margin-top:2px; }
  .serp-h { font-size:20px; color:#1a0dab; margin-top:6px; line-height:1.3; } .serp-d { font-size:14px; color:#4d5156; line-height:1.5; margin-top:4px; }
  .serp-sl { display:grid; grid-template-columns:1fr 1fr; gap:6px 24px; margin-top:12px; } .serp-sl span { font-size:14px; color:#1a0dab; }
  .serp-call { font-size:13px; color:#4d5156; margin-top:10px; }
  .neg { display:flex; flex-wrap:wrap; gap:6px; margin-top:8px; } .neg span { font-size:12.5px; padding:5px 9px; border-radius:8px; background:rgba(229,9,20,.07); color:#a3131c; }
  .duo { display:grid; grid-template-columns:1fr 1fr; gap:22px; }
  .duo .lane { border-radius:22px; padding:20px; display:flex; flex-direction:column; gap:14px; }
  .duo .lane.m { background:linear-gradient(160deg,#fff 0%,#fff1f0 100%); border:1px solid rgba(229,9,20,.25); }
  .duo .lane.g { background:linear-gradient(160deg,#fff 0%,#fff6e5 100%); border:1px solid rgba(217,151,26,.35); }
  .duo h3 { margin:0; font-size:24px; color:var(--ink); display:flex; align-items:center; gap:12px; }
  .duo h3 span { font-size:30px; }
  .mini-chev { display:flex; gap:0; } .mini-chev div { flex:1; color:#fff; font-size:13.5px; font-weight:700; padding:12px 18px 12px 24px; clip-path:polygon(0 0,calc(100% - 14px) 0,100% 50%,calc(100% - 14px) 100%,0 100%,14px 50%); margin-left:-8px; line-height:1.2; }
  .mini-chev div:first-child { clip-path:polygon(0 0,calc(100% - 14px) 0,100% 50%,calc(100% - 14px) 100%,0 100%); margin-left:0; padding-left:14px; }
</style>
"""

# ------------------------------------------------------------------ montagem
SL = []
def reset():
    SL.clear()

def icon(n): return '<svg class="icon"><use href="#i-%s"></use></svg>' % n
def brl(x, d=0): return "R$ " + f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")

def slide(title, body, cls="vfill", fonte=""):
    """Slide claro. title vira o data-title (usado pelo shot.js). fonte = rodapé curto, só quando indispensável."""
    fz = '<div class="vs-fonte">%s</div>' % fonte if fonte else ""
    SL.append('<section class="slide %s" data-title="%s"><div class="topline"></div>%s%s</section>' % (cls, title, body, fz))

def head(eyebrow, h2, size=40, sub=""):
    """Eyebrow (bloco · tema) + título-conclusão. sub é opcional e curto."""
    s = '<p style="margin:10px 0 0;font-size:18px;color:var(--ink-soft);max-width:1300px;line-height:1.4">%s</p>' % sub if sub else ""
    return '<span class="eyebrow">%s</span><h2 style="margin-top:14px;max-width:1380px;font-size:%dpx">%s</h2>%s' % (eyebrow, size, h2, s)

def card(k, t="", d="", cls="", extra=""):
    """Card padrão. cls: '' | 'hi' (destaque vermelho) | 'ok' (verde)."""
    return ('<div class="card vs %s">' % cls + ('<div class="vs-k">%s</div>' % k if k else "") + ('<div class="vs-t">%s</div>' % t if t else "")
            + ('<div class="vs-d">%s</div>' % d if d else "") + extra + "</div>")

def fill(inner, gap=18): return '<div class="fill" style="gap:%dpx">%s</div>' % (gap, inner)
def row(inner, gap=30, align="center"):
    return '<div class="fill" style="flex-direction:row;gap:%dpx;align-items:%s;justify-content:center">%s</div>' % (gap, align, inner)
def grid(inner, cols=3, gap=14): return '<div class="vs-grid c%d" style="gap:%dpx;align-items:stretch">%s</div>' % (cols, gap, inner)
def callout(t): return '<div class="callout">%s</div>' % t
def tag(t, kind="ok"): return '<span class="vs-tag %s">%s</span>' % (kind, t)   # ok | pa (pausado) | no (falta)

def capa(cliente, titulo, subtitulo, logo="assets/cliente-logo.png"):
    SL.append('<section class="slide red active" data-title="%s, %s">'
              '<div class="sphere" style="width:430px;height:430px;right:-80px;top:-115px;opacity:.55"></div>'
              '<div class="sphere" style="width:245px;height:245px;right:285px;top:115px;opacity:.32"></div>'
              '<div class="cover-content"><div class="brand-lockup"><img src="assets/colli-white.png" alt="V4 Company Colli&amp;Co"></div>'
              '<div><span class="eyebrow-logo" style="background:#fff"><img src="%s" alt="%s"></span>'
              '<h1 class="cover-title">%s</h1><p class="cover-subtitle">%s</p></div></div></section>' % (cliente, titulo, logo, cliente, titulo, subtitulo))

def sumario(eyebrow, titulo, blocos):
    """blocos = [(nome, [subtópicos])]. Menu escuro com todos os blocos abertos."""
    rows = "".join('<div class="menu-row"><div class="menu-num">%02d</div><div class="menu-card"><h3>%s</h3><div class="subs">%s</div></div></div>'
                   % (i, b, "".join("<div>%s</div>" % s for s in subs)) for i, (b, subs) in enumerate(blocos, 1))
    SL.append('<section class="slide dark" data-title="Sumário"><div class="topline"></div><div style="display:flex;height:100%%;align-items:flex-end;justify-content:space-between;gap:60px;padding-bottom:60px">'
              '<div><span class="menu-hero-eyebrow">%s</span><h1 class="menu-hero-title">%s</h1></div>'
              '<div style="flex:0 0 660px;display:flex;flex-direction:column;gap:10px">%s</div></div></section>' % (eyebrow, titulo, rows))

def divisor(n, titulo, sub, chips, foto=None, pos="center", eyebrow=""):
    """Divisor de bloco: texto à esquerda e foto real à direita (do Instagram/Drive do cliente).
    Sem foto, cai num bloco com gradiente vermelho. Evitar foto com texto por cima; ajustar pos (object-position)."""
    img = ('<div class="df-img"><img src="assets/%s" style="object-position:%s" alt=""></div>' % (foto, pos) if foto else
           '<div class="df-img" style="background:var(--hero)"></div>')
    SL.append('<section class="slide div-foto" data-title="%s"><div class="topline"></div><div class="df-txt"><div class="df-eyebrow">%s</div>'
              '<div class="df-n">%02d</div><h1>%s</h1><p>%s</p><div class="df-chips">%s</div></div>%s</section>'
              % (titulo.replace("<br>", " "), eyebrow, n, titulo, sub, "".join("<span>%s</span>" % c for c in chips), img))

def chev(items, cores, alto=96):
    """Setas de jornada. items = [(ícone|None, título, legenda)], cores = uma por seta (vermelho → verde = do problema ao resultado)."""
    return ('<div class="chev">' + "".join('<div style="background:%s;min-height:%dpx">%s<b>%s</b><small>%s</small></div>' % (c, alto, icon(i) if i else "", t, s)
                                         for (i, t, s), c in zip(items, cores)) + "</div>")
def chev_legendas(textos): return '<div class="chev-cap">' + "".join("<div>%s</div>" % t for t in textos) + "</div>"
def trilha(rotulo, cor, ic, setas, legendas):
    """Uma trilha 'hoje' ou 'com a solução': rótulo + setas + legendas embaixo."""
    return '<div><div class="lane-l" style="color:%s">%s %s</div>%s%s</div>' % (cor, icon(ic), rotulo, setas, chev_legendas(legendas))

def phone(inner): return '<div class="phone"><div class="screen">%s</div></div>' % inner
def ig_form(logo, pagina, titulo, pergunta, opcoes, marcada=0, botao="Continuar"):
    """Tela de formulário instantâneo do Meta dentro do celular (cores V4, não o azul do Facebook)."""
    return ('<div class="ig-top"><img src="%s" alt=""><div><b>%s</b><span>Patrocinado</span></div></div><div class="if-card"><h5>%s</h5><div class="if-prog"><i></i></div>'
            '<div class="if-q">%s</div>%s</div><div class="if-btn">%s</div>') % (
        logo, pagina, titulo, pergunta, "".join('<div class="if-o%s">%s</div>' % (" on" if i == marcada else "", o) for i, o in enumerate(opcoes)), botao)
def wave(n=26, seed=3):
    import random; r = random.Random(seed)
    return '<div class="wave">%s</div>' % "".join('<i style="height:%dpx"></i>' % r.randint(4, 20) for _ in range(n))
def whatsapp(logo, nome, status, bolhas):
    """Conversa de WhatsApp. bolhas = [(tipo, texto)], tipo: 'out' (empresa), 'in' (cliente), 'auto' (robô), 'audio' (cliente, texto = transcrição)."""
    h = '<div class="wa-top"><img src="%s" alt=""><div><b>%s</b><span>%s</span></div></div><div class="wa-scr">' % (logo, nome, status)
    for i, (t, x) in enumerate(bolhas):
        if t == "auto": h += '<div class="wb auto"><span class="robo">ROBÔ</span>%s</div>' % x
        elif t == "audio": h += '<div class="wb in">%s<i style="font-size:11px;color:#555">%s</i></div>' % (wave(28, i), x)
        else: h += '<div class="wb %s">%s</div>' % (t, x)
    return h + "</div>"
def reel(img, logo, perfil, legenda, cta_texto, cta="Cadastre-se"):
    """Anúncio em vídeo/reel do Instagram dentro do celular (usar a capa real do post)."""
    return ('<div class="reel"><img src="%s" alt=""><div class="reel-tag"><img src="%s" alt="">%s · Patrocinado</div><div class="reel-cap">%s</div>'
            '<div class="reel-cta"><span>%s</span><b>%s</b></div></div>') % (img, logo, perfil, legenda, cta_texto, cta)

def qscr(n, titulo, opcoes, marcas=None):
    """Mini-tela de pergunta com as opções em pílulas. marcas = {opção: 'up' (verde, aumenta) | 'x' (vermelho, diminui/descarta)}."""
    marcas = marcas or {}
    return ('<div class="qscr"><div style="display:flex;gap:10px;align-items:center"><div class="n">%d</div><h4>%s</h4></div><div class="ops">%s</div></div>'
            % (n, titulo, "".join('<span class="%s">%s</span>' % (marcas.get(o, ""), o) for o in opcoes)))

def escada_valor(passos):
    """Cascata de barras que crescem: passos = [(rótulo, legenda, valor, selo)]. 1ª = referência (cinza), última = resultado (verde)."""
    mx = max(p[2] for p in passos)
    bars = "".join('<div class="col"><div class="v">%s</div><div class="bar %s" style="height:%.0f%%"><div class="t"><span>%s</span></div></div></div>'
                   % (brl(v), "ref" if i == 0 else ("fin" if i == len(passos) - 1 else ""), max(8, v / mx * 86), selo) for i, (_, _, v, selo) in enumerate(passos))
    labs = "".join('<div>%s<small>%s</small></div>' % (r, l) for r, l, _, _ in passos)
    return '<div class="wf">%s</div><div class="wf-l">%s</div>' % (bars, labs)

def barras_peso(grupos):
    """Barras divergentes (centro = referência). grupos = [(emoji, nome, [(rótulo, fator_chance, fator_ticket)])]. Fator None = descarte (E)."""
    import math
    out = ""
    for em, nome, linhas in grupos:
        h = '<div class="vs-dimh"><span>%s</span>%s</div>' % (em, nome)
        for lab, oc, tk in linhas:
            if oc is None:
                h += '<div class="vs-w"><div class="l">%s</div><div class="t"></div><div class="v" style="color:var(--v4-red)">E</div><div class="v m">—</div></div>' % lab; continue
            s = min(50, abs(math.log(oc)) / math.log(3.4) * 50)
            left, w = (50, s) if oc >= 1 else (50 - s, s)
            cor = "#2f9a5c" if oc > 1 else ("#e50914" if oc < 1 else "#bbb")
            h += ('<div class="vs-w"><div class="l">%s</div><div class="t"><i style="left:%.1f%%;width:%.1f%%;background:%s"></i></div><div class="v">%s×</div><div class="v m">%s×</div></div>'
                  % (lab, left, max(w, .8), cor, ("%.1f" % oc).replace(".", ","), ("%.2f" % tk).replace(".", ",").rstrip("0").rstrip(",")))
        out += "<div>" + h + "</div>"
    return '<div class="vs-grid c2" style="gap:0 50px">%s</div>' % out

def piramide(degraus, base_extra=""):
    """Escada/pirâmide de níveis, do mais valioso (topo, estreito) ao mais largo. degraus = [(letra, título, legenda, etiqueta_direita)].
    Cores prontas para S, A, B, C, E (classes b-S... b-E)."""
    ws = [58, 70, 82, 94, 100]
    h = '<div class="pyr">' + "".join('<div class="b-%s" style="width:%d%%"><div class="L">%s</div><div><b>%s</b><small>%s</small></div><div class="q">%s</div></div>'
                                      % (l, ws[i], l, t, s, q) for i, (l, t, s, q) in enumerate(degraus)) + "</div>"
    return h + base_extra

def persona(emoji, nome, desc, valor, detalhe, selo, pct, cor):
    """Card de personagem com valor, barra e selo (tier)."""
    return ('<div class="pers"><div style="display:flex;gap:12px;align-items:center"><div class="em">%s</div><div style="flex:1"><b style="font-size:17px;color:var(--ink)">%s</b>'
            '<div style="font-size:13px;color:var(--ink-soft);line-height:1.35;margin-top:2px">%s</div></div><span class="vs-badge b-%s">%s</span></div>'
            '<div style="display:flex;align-items:baseline;gap:10px"><span class="val">%s</span><span style="font-size:13px;color:var(--ink-soft)">%s</span></div>'
            '<div class="vb"><i style="width:%.1f%%;background:%s"></i></div></div>') % (emoji, nome, desc, selo, selo, valor, detalhe, pct, cor)

def arvore(raiz_t, raiz_s, ramos):
    """Organograma de conta → campanhas → conjuntos → anúncio. ramos = [(título, legenda, [(código, conjunto)], rodapé_t, rodapé_s, estilo_cor)]."""
    def ramo(t, s, sets, rt, rs, bg):
        cols = 3 if len(sets) == 3 else 2
        return ('<div style="display:flex;flex-direction:column;align-items:center"><div class="tnode camp" style="%s"><b>%s</b><small>%s</small></div><div class="tline"></div>'
                '<div class="tsets" style="width:600px;grid-template-columns:repeat(%d,1fr)">%s</div><div class="tline"></div><div class="tnode"><b style="font-size:14.5px">%s</b>'
                '<small style="color:var(--ink-soft)">%s</small></div></div>') % (("background:%s" % bg) if bg else "", t, s, cols, "".join('<div><b>%s</b>%s</div>' % x for x in sets), rt, rs)
    return ('<div class="tree"><div class="tnode root"><b>%s</b><small>%s</small></div><div class="tline"></div><div class="tbranch">%s</div></div>'
            % (raiz_t, raiz_s, "".join(ramo(*r) for r in ramos)))

def publico(emoji, n, titulo, desc, barras=None, mx=44, cls=""):
    """Card de público com barras de alcance. barras = [(rótulo, milhões)] ou None (ainda enchendo)."""
    rb = "".join('<div class="rb"><span>%s</span><div class="tr"><i style="width:%.0f%%"></i></div><b>%s mi</b></div>' % (l, v / mx * 100, ("%.1f" % v).replace(".", ",")) for l, v in (barras or []))
    rb = rb or '<div class="rb"><span>Alcance</span><div class="tr"></div><b>enchendo</b></div>'
    return ('<div class="aud %s"><div class="em">%s</div><div class="vs-k">%02d</div><h4>%s</h4><p>%s</p><div style="margin-top:auto;display:flex;flex-direction:column;gap:6px">%s</div></div>'
            % (cls, emoji, n, titulo, desc, rb))

def planilha(titulo, aba, grupos, colunas, linhas):
    """Mockup de planilha. grupos = [(rótulo, nº colunas, 'r'|'g'|'m')]; colunas = [(nome, 'r'|'g'|'m')]; linhas = listas de células (html).
    Sempre marcar como ilustrativo no rodapé."""
    bg = {"r": ("#fbe3e6", "#c8102e"), "g": ("#e6ece3", "#34452d"), "m": ("#eee", "#555")}
    gr = "".join('<td colspan="%d" style="background:%s;color:%s">%s</td>' % (n, bg[c][0], bg[c][1], r) for r, n, c in grupos)
    th = "".join('<th class="%s">%s</th>' % (c, h) for h, c in colunas)
    trs = "".join("<tr>" + "".join("<td>%s</td>" % x for x in l) + "</tr>" for l in linhas)
    return ('<div class="sheet"><div class="sheet-bar"><i></i><b>%s</b><span style="margin-left:auto;font-size:12px">%s</span></div>'
            '<table><tr class="grp">%s</tr><tr>%s</tr>%s</table></div>') % (titulo, aba, gr, th, trs)

def funil_trapezios(etapas, saidas=(), largura=620):
    """Funil em trapézios. etapas = [(nome, legenda, cor)], do topo ao fundo; saidas = [(nome, legenda, cor)] em pílulas embaixo."""
    n = len(etapas)
    h = '<div class="fun9">' + "".join('<div style="width:%dpx;background:%s">%s<small>%s</small></div>' % (largura * (1 - i * .48 / max(1, n - 1)), c, t, s)
                                       for i, (t, s, c) in enumerate(etapas)) + "</div>"
    if saidas: h += '<div class="exits">' + "".join('<div style="background:%s">%s<small>%s</small></div>' % (c, t, s) for t, s, c in saidas) + "</div>"
    return h

def linha_do_tempo(marcos):
    """Linha do tempo com bolinhas. marcos = [(estado, data, título, texto)], estado: 'on' (agora) | '' (próximo) | 'g' (futuro/verde) | 'st' (parada)."""
    cols = len(marcos)
    return ('<div class="tl" style="grid-template-columns:repeat(%d,1fr)">' % cols
            + "".join('<div><div class="dot %s"></div><div class="d %s">%s</div><b>%s</b><p>%s</p></div>' % (e, e if e in ("g", "st") else "", d, t, p) for e, d, t, p in marcos) + "</div>")

def palavras(temas):
    """Colunas de palavras-chave. temas = [(código, nome, peso, [(grupo, [palavras], 'p' pausada | 'c' condicional | '')])]."""
    cols = ""
    for k, t, pct, grs in temas:
        gg = "".join('<div class="g-grp"><b>%s</b><div class="g-kw">%s</div></div>' % (n, "".join('<span class="%s">%s</span>' % (c, w) for w in ws)) for n, ws, c in grs)
        cols += '<div class="g-col"><h4><i>%s</i>%s <span class="g-pct" style="margin-left:auto">%s</span></h4>%s</div>' % (k, t, pct, gg)
    return '<div class="vs-grid c%d" style="align-items:stretch">%s</div>' % (len(temas), cols)

def negativas(grupos): return "".join('<div style="margin-bottom:10px"><div class="vs-k m">%s</div><div class="neg">%s</div></div>' % (t, "".join("<span>%s</span>" % w for w in ws)) for t, ws in grupos)

def serp(busca, url, titulo, descricao, sitelinks, destaques):
    """Mockup de anúncio na busca do Google. Única exceção à regra sem azul: fica com as cores do Google."""
    return ('<div class="serp"><div class="serp-q">%s</div><div class="serp-sp">Patrocinado</div><div class="serp-url">%s</div><div class="serp-h">%s</div><div class="serp-d">%s</div>'
            '<div class="serp-sl">%s</div><div class="serp-call">%s</div></div>') % (busca, url, titulo, descricao, "".join("<span>%s</span>" % s for s in sitelinks), " · ".join(destaques))

def duas_trilhas(a, b):
    """Duas colunas lado a lado (ex.: Meta x Google). a/b = (emoji, título, [(texto da seta, cor)], html_dos_cards, 'm'|'g')."""
    def lane(em, t, setas, cards, cls):
        return '<div class="lane %s"><h3><span>%s</span>%s</h3><div class="mini-chev">%s</div>%s</div>' % (cls, em, t, "".join('<div style="background:%s">%s</div>' % (c, x) for x, c in setas), cards)
    return '<div class="duo">%s%s</div>' % (lane(*a), lane(*b))

def ia_seta(emoji="🤖", texto="ouve os áudios<br>ignora o robô<br>escolhe a etapa"):
    return '<div class="ia-arrow"><div class="bot">%s</div><small>%s</small><div style="font-size:30px">→</div></div>' % (emoji, texto)

def montar(out_dir, titulo_aba, skill_dir=None):
    """Escreve index.html no motor do check-in (head/tail da skill) com o CSS do kit e os slides de SL."""
    import os, shutil
    skill_dir = skill_dir or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    tpl, fix = os.path.join(skill_dir, "assets", "template"), os.path.join(skill_dir, "assets", "fixos")
    os.makedirs(os.path.join(out_dir, "assets"), exist_ok=True)
    for n in ("colli-red.png", "colli-white.png"): shutil.copy(os.path.join(fix, n), os.path.join(out_dir, "assets", n))
    head_html = open(os.path.join(tpl, "head.html"), encoding="utf-8").read().replace("{{TITLE}}", titulo_aba).replace("</head>", CSS + "</head>")
    tail = open(os.path.join(tpl, "tail.html"), encoding="utf-8").read().replace('id="slideCounter">01 / 33<', 'id="slideCounter">01 / %02d<' % len(SL))
    open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8").write(head_html + "\n".join(SL) + tail)
    open(os.path.join(out_dir, "vercel.json"), "w").write('{"public": true, "headers":[{"source":"/(.*)","headers":[{"key":"X-Robots-Tag","value":"noindex"}]}]}\n')
    return len(SL)
