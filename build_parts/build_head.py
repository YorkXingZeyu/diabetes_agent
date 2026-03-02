# -*- coding: utf-8 -*-
"""Part 0: HTML head, CSS, nav, hero, TOC"""

HEAD = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>AI医疗管理 · MBA课程</title>
<style>
/* ═══ ROOT VARS ═══ */
:root{
  --navy:#1e3a5f;--blue:#2563eb;--blue-bg:#e3f2fd;--sky:#38bdf8;
  --orange:#f97316;--green:#22c55e;--red:#ef4444;--gray:#64748b;
  --lgray:#f8fafc;--border:#e2e8f0;--text:#1e293b;--purple:#7c3aed;
  --amber:#d97706;--teal:#0d9488
}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:"PingFang SC","Microsoft YaHei","Helvetica Neue",sans-serif;
  color:var(--text);background:#fff;line-height:1.75;font-size:15px}
a{color:inherit;text-decoration:none}
img{max-width:100%}

/* ═══ NAV ═══ */
nav{position:sticky;top:0;z-index:100;background:var(--navy);display:flex;
  align-items:center;padding:0 2rem;height:54px;box-shadow:0 2px 12px rgba(0,0,0,.3)}
nav .logo{color:#fff;font-weight:700;font-size:1rem;margin-right:auto;white-space:nowrap}
nav a{color:#93c5fd;font-size:.8rem;padding:.35rem .65rem;border-radius:4px;transition:all .2s}
nav a:hover{background:rgba(255,255,255,.15);color:#fff}

/* ═══ HERO ═══ */
.hero{background:linear-gradient(135deg,var(--navy) 0%,#1d4ed8 50%,#0ea5e9 100%);
  color:#fff;padding:5rem 2rem 4.5rem;text-align:center}
.hero-badge{display:inline-block;background:rgba(255,255,255,.15);border:1px solid rgba(255,255,255,.3);
  padding:.3rem 1.2rem;border-radius:20px;font-size:.82rem;margin-bottom:1.2rem;letter-spacing:.06em}
.hero h1{font-size:2.6rem;font-weight:800;line-height:1.25;margin-bottom:1rem}
.hero h1 span{color:var(--sky)}
.hero p{font-size:1.05rem;opacity:.85;max-width:720px;margin:0 auto 2rem}
.hero-meta{display:flex;justify-content:center;gap:2rem;flex-wrap:wrap;font-size:.85rem;opacity:.8}
.hero-meta span{display:flex;align-items:center;gap:.4rem}

/* ═══ SECTIONS ═══ */
section{padding:4rem 2rem;max-width:1100px;margin:0 auto}
.full-bg{max-width:100%;background:var(--lgray);padding:4rem 0}
.full-bg .inner{max-width:1100px;margin:0 auto;padding:0 2rem}
.ch-label{font-size:.72rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase;
  color:var(--blue);margin-bottom:.5rem}
.ch-title{font-size:1.85rem;font-weight:800;color:var(--navy);margin-bottom:.5rem;line-height:1.3}
.ch-sub{color:var(--gray);font-size:.93rem;margin-bottom:2rem;max-width:680px}
.divider{height:4px;width:60px;background:linear-gradient(90deg,var(--blue),var(--sky));
  border-radius:2px;margin:.8rem 0 2.5rem}
.section-title{font-size:1.2rem;font-weight:700;color:var(--navy);margin:2.5rem 0 1rem;
  display:flex;align-items:center;gap:.5rem}
.section-title::after{content:"";flex:1;height:2px;
  background:linear-gradient(to right,var(--blue),transparent)}

/* ═══ CARDS ═══ */
.card{background:#fff;border-radius:14px;box-shadow:0 2px 16px rgba(0,0,0,.06);
  padding:1.5rem 1.7rem;margin-bottom:1.2rem;border:1px solid var(--border)}
.card h3{font-size:1rem;font-weight:700;color:var(--navy);margin-bottom:.6rem;
  display:flex;align-items:center;gap:.5rem}
.card p{font-size:.9rem;color:#444;line-height:1.75;margin-bottom:.6rem}
.card p:last-child{margin-bottom:0}

/* ═══ GRIDS ═══ */
.grid-2{display:grid;grid-template-columns:repeat(auto-fit,minmax(340px,1fr));gap:1.3rem;margin:1.5rem 0}
.grid-3{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:1.3rem;margin:1.5rem 0}
.grid-4{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:1.1rem;margin:1.5rem 0}

/* ═══ STAT CARDS ═══ */
.stat-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:1.2rem;margin:1.5rem 0}
.stat-card{background:linear-gradient(135deg,var(--navy),#2563eb);color:#fff;border-radius:14px;
  padding:1.5rem;text-align:center}
.stat-card .num{font-size:2.2rem;font-weight:800;line-height:1}
.stat-card .unit{font-size:.82rem;opacity:.85;margin:.3rem 0}
.stat-card .desc{font-size:.75rem;opacity:.7}

/* ═══ TIMELINE ═══ */
.timeline{position:relative;padding-left:2.2rem;margin:1.5rem 0}
.timeline::before{content:"";position:absolute;left:.55rem;top:0;bottom:0;width:2px;
  background:linear-gradient(to bottom,var(--blue),#90caf9,#e0e8f4)}
.tl-item{position:relative;margin-bottom:1.8rem}
.tl-item::before{content:"";position:absolute;left:-1.85rem;top:.35rem;width:12px;height:12px;
  border-radius:50%;background:var(--blue);border:3px solid #fff;box-shadow:0 0 0 2px var(--blue)}
.tl-phase{font-size:.72rem;font-weight:700;letter-spacing:.5px;color:var(--blue);
  text-transform:uppercase;margin-bottom:.2rem}
.tl-item h3{font-size:.98rem;font-weight:700;color:var(--navy);margin-bottom:.4rem}
.tl-item p{font-size:.88rem;color:#555;line-height:1.65}
.tl-item ul{padding-left:1.2rem;margin-top:.4rem}
.tl-item ul li{font-size:.86rem;color:#555;margin:.2rem 0}

/* ═══ CITE ═══ */
.cite{font-size:.7rem;color:var(--gray);font-style:italic;margin-top:.4rem;display:block;line-height:1.5}

/* ═══ CASE BOX ═══ */
.case-box{background:#f0f9ff;border-left:4px solid var(--sky);border-radius:0 10px 10px 0;
  padding:1.2rem 1.4rem;margin:1.2rem 0}
.case-box .case-title{font-size:.88rem;font-weight:700;color:var(--blue);margin-bottom:.5rem}
.case-box p{font-size:.88rem;color:var(--text);line-height:1.7}

/* ═══ FEATURE GRID ═══ */
.feat-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:1rem;margin:1.5rem 0}
.feat-item{background:#fff;border-radius:10px;padding:1.1rem 1rem;box-shadow:0 2px 8px rgba(0,0,0,.05);
  display:flex;align-items:flex-start;gap:.8rem;border:1px solid var(--border)}
.feat-icon{font-size:1.6rem;flex-shrink:0;margin-top:.1rem}
.feat-text strong{display:block;font-size:.9rem;margin-bottom:.2rem;color:var(--navy)}
.feat-text span{font-size:.8rem;color:#666;line-height:1.5}

/* ═══ IMAGING CARDS ═══ */
.imaging-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:1.2rem;margin:1.5rem 0}
.img-card{background:#fff;border-radius:12px;padding:1.3rem;border:1px solid var(--border);
  border-top:4px solid var(--blue);box-shadow:0 2px 8px rgba(0,0,0,.04)}
.img-card.green{border-top-color:var(--green)}.img-card.orange{border-top-color:var(--orange)}
.img-card.red{border-top-color:var(--red)}.img-card.purple{border-top-color:var(--purple)}
.img-card.amber{border-top-color:var(--amber)}.img-card.teal{border-top-color:var(--teal)}
.img-card .img-icon{font-size:1.8rem;margin-bottom:.5rem}
.img-card h4{font-size:.92rem;font-weight:700;color:var(--navy);margin-bottom:.4rem}
.img-card p{font-size:.82rem;color:var(--gray);line-height:1.6}
.img-card .acc{font-size:.85rem;font-weight:700;color:var(--blue);margin:.5rem 0 .2rem}

/* ═══ TOOL CARDS ═══ */
.tool-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:1.2rem;margin:1.5rem 0}
.tool-card{background:#fff;border-radius:12px;padding:1.3rem;border:1px solid var(--border);
  border-left:5px solid var(--blue);box-shadow:0 2px 8px rgba(0,0,0,.04);transition:transform .2s}
.tool-card:hover{transform:translateY(-3px)}
.tool-card.green{border-left-color:var(--green)}.tool-card.orange{border-left-color:var(--orange)}
.tool-card.cyan{border-left-color:var(--sky)}.tool-card.purple{border-left-color:var(--purple)}
.tool-card.amber{border-left-color:var(--amber)}.tool-card.red{border-left-color:var(--red)}
.tc-badge{font-size:.68rem;font-weight:700;background:var(--lgray);color:var(--gray);
  padding:.15rem .55rem;border-radius:20px;display:inline-block;margin-bottom:.5rem}
.tool-card h4{font-size:.95rem;font-weight:800;color:var(--navy);margin-bottom:.3rem}
.tc-maker{font-size:.75rem;color:var(--blue);font-weight:600;margin-bottom:.4rem}
.tool-card p{font-size:.82rem;color:var(--gray);line-height:1.55}

/* ═══ MILESTONE ═══ */
.milestone-row{display:flex;gap:.8rem;margin:1.5rem 0;overflow-x:auto;padding-bottom:.5rem}
.ms-item{flex:0 0 155px;background:#fff;border-radius:10px;padding:1rem;border:1px solid var(--border);
  border-top:3px solid var(--purple);text-align:center}
.ms-year{font-size:1.1rem;font-weight:800;color:var(--purple)}
.ms-name{font-size:.82rem;font-weight:700;color:var(--navy);margin:.25rem 0}
.ms-desc{font-size:.72rem;color:var(--gray);line-height:1.4}

/* ═══ CONSULT CARDS ═══ */
.consult-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:1.2rem;margin:1.5rem 0}
.consult-card{background:#fff;border-radius:12px;padding:1.3rem;border:1px solid var(--border);
  border-top:4px solid var(--orange)}
.cc-source{font-size:.72rem;font-weight:700;color:var(--orange);text-transform:uppercase;
  letter-spacing:.06em;margin-bottom:.5rem}
.cc-num{font-size:2rem;font-weight:800;color:var(--navy);line-height:1}
.cc-unit{font-size:.78rem;color:var(--gray);margin:.2rem 0}
.consult-card p{font-size:.82rem;color:var(--gray);margin-top:.5rem;line-height:1.55}

/* ═══ CHALLENGE CARDS ═══ */
.challenge-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:1.2rem;margin:1.5rem 0}
.challenge-card{background:#fff;border-radius:12px;padding:1.3rem;border:1px solid var(--border);
  border-left:4px solid var(--red)}
.ch-num{font-size:.72rem;font-weight:700;color:var(--red);margin-bottom:.3rem}
.challenge-card h4{font-size:.92rem;font-weight:700;color:var(--navy);margin-bottom:.4rem}
.challenge-card p{font-size:.82rem;color:var(--gray);line-height:1.55}

/* ═══ WARN BOX ═══ */
.warn-box{background:#fff7ed;border:1px solid #fed7aa;border-radius:12px;padding:1.3rem 1.5rem;margin:1.5rem 0}
.wb-title{font-size:.92rem;font-weight:700;color:#c2410c;margin-bottom:.5rem}
.warn-box p{font-size:.88rem;color:#78350f;line-height:1.7}

/* ═══ CONCLUSION CARD ═══ */
.conclusion-card{background:var(--navy);border-radius:16px;padding:2rem 2.2rem;margin:2rem 0}
.c-title{font-size:1.15rem;font-weight:800;color:#93c5fd;margin-bottom:1.2rem}
.conclusion-card ul{list-style:none;padding:0;display:grid;
  grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:.7rem}
.conclusion-card ul li{color:#f1f5f9;font-size:.88rem;padding:.65rem .9rem;
  background:rgba(255,255,255,.08);border-radius:8px;display:flex;align-items:flex-start;gap:.5rem}
.conclusion-card ul li::before{content:"\2726";color:var(--sky);flex-shrink:0;margin-top:.05rem}

/* ═══ DISCUSSION ═══ */
.discussion{background:linear-gradient(135deg,#eff6ff,#f0fdf4);border-radius:16px;padding:2rem;
  margin:2.5rem 0;border:1px solid #bfdbfe}
.disc-label{font-size:.72rem;font-weight:700;color:var(--blue);text-transform:uppercase;
  letter-spacing:.1em;margin-bottom:.6rem}
.disc-q{font-size:1.05rem;font-weight:700;color:var(--navy);margin-bottom:.8rem;line-height:1.5}
.disc-sub{font-size:.88rem;color:#555;margin-bottom:.8rem;line-height:1.6}
.disc-points{display:flex;flex-wrap:wrap;gap:.5rem}
.disc-points span{background:#fff;border:1px solid #bfdbfe;border-radius:20px;
  padding:.3rem .8rem;font-size:.8rem;color:var(--blue)}

/* ═══ TABLE ═══ */
.table-wrap{overflow-x:auto;margin:1.5rem 0;border-radius:10px;border:1px solid var(--border)}
table{width:100%;border-collapse:collapse;font-size:.88rem}
th{background:var(--navy);color:#fff;padding:.7rem 1rem;text-align:left;font-weight:600}
td{padding:.6rem 1rem;border-bottom:1px solid var(--border)}
tr:nth-child(even) td{background:var(--lgray)}
tr:hover td{background:#eff6ff}

/* ═══ TWO-COL ═══ */
.two-col{display:grid;grid-template-columns:1fr 1fr;gap:1.5rem;margin:1.5rem 0}

/* ═══ TIP / NOTE ═══ */
.tip{border-left:4px solid var(--green);background:#f0fdf4;border-radius:0 10px 10px 0;
  padding:1rem 1.3rem;margin:1.2rem 0;font-size:.9rem}
.tip strong{color:#166534}
.note{border-left:4px solid var(--orange);background:#fff7ed;border-radius:0 10px 10px 0;
  padding:1rem 1.3rem;margin:1.2rem 0;font-size:.9rem}
.note strong{color:#9a3412}

/* ═══ BADGE ═══ */
.badge{display:inline-block;padding:.15rem .55rem;border-radius:10px;font-size:.72rem;
  font-weight:600;vertical-align:middle;margin-left:.4rem}
.badge-blue{background:#e3f2fd;color:#1565c0}
.badge-green{background:#e8f5e9;color:#2e7d32}
.badge-orange{background:#fff3e0;color:#e65100}
.badge-red{background:#fbe9e7;color:#c62828}

/* ═══ INSIGHT ═══ */
.insight{background:linear-gradient(135deg,#e3f2fd,#fff);border-left:5px solid var(--blue);
  border-radius:0 12px 12px 0;padding:1.1rem 1.4rem;margin:1.2rem 0}
.insight p{font-size:.92rem;color:#333;line-height:1.7}
.insight strong{color:var(--blue)}

/* ═══ QA ═══ */
.qa-item{border:1px solid var(--border);border-radius:10px;overflow:hidden;margin-bottom:1rem}
.qa-q{background:var(--blue-bg);padding:.8rem 1.1rem;font-weight:600;font-size:.9rem;color:#1565c0}
.qa-a{padding:.8rem 1.1rem;font-size:.88rem;color:#444;background:#fff;line-height:1.7}

/* ═══ LEARN GRID ═══ */
.learn-grid{display:grid;grid-template-columns:1fr 1fr;gap:1.2rem;margin:1.5rem 0}
.lg-card{border-radius:12px;padding:1.3rem;border:1px solid var(--border)}
.lg-card.know{background:#eff6ff;border-color:#bfdbfe}
.lg-card.skill{background:#f0fdf4;border-color:#bbf7d0}
.lg-card.think{background:#fdf4ff;border-color:#e9d5ff}
.lg-card.act{background:#fff7ed;border-color:#fed7aa}
.lg-card h4{font-size:.9rem;font-weight:700;color:var(--navy);margin-bottom:.5rem}
.lg-card ul{list-style:none;padding:0}
.lg-card ul li{font-size:.84rem;color:#555;padding:.25rem 0 .25rem .9rem;position:relative}
.lg-card ul li::before{content:"\00B7";position:absolute;left:0;color:var(--blue);font-weight:700}

/* ═══ MATURITY ═══ */
.maturity-row{display:flex;gap:1rem;margin:1.5rem 0;overflow-x:auto;padding-bottom:.5rem}
.mat-item{flex:0 0 160px;background:#fff;border-radius:10px;padding:1rem;
  border:1px solid var(--border);text-align:center}
.mat-phase{font-size:.72rem;font-weight:700;color:var(--purple);text-transform:uppercase;
  letter-spacing:.05em;margin-bottom:.2rem}
.mat-name{font-size:.85rem;font-weight:700;color:var(--navy);margin-bottom:.2rem}
.mat-desc{font-size:.72rem;color:var(--gray);line-height:1.4}

/* ═══ BCG ═══ */
.bcg-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:1.2rem;margin:1.5rem 0}
.bcg-card{background:#fff;border-radius:12px;padding:1.3rem;border:1px solid var(--border);
  border-top:4px solid var(--blue)}
.bcg-card:nth-child(2){border-top-color:var(--purple)}
.bcg-card:nth-child(3){border-top-color:var(--orange)}
.bcg-card h4{font-size:.92rem;font-weight:700;color:var(--navy);margin-bottom:.5rem}
.bcg-card p{font-size:.82rem;color:var(--gray);line-height:1.55}

/* ═══ TOPIC GRID ═══ */
.topic-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:1.2rem;margin:1.5rem 0}
.topic-card{background:#fff;border-radius:12px;padding:1.4rem;border:1px solid var(--border)}
.topic-card h4{font-size:.95rem;font-weight:700;color:var(--navy);margin-bottom:.5rem;
  display:flex;align-items:center;gap:.4rem}
.topic-card p{font-size:.86rem;color:#555;line-height:1.7}

/* ═══ STEPS ═══ */
.steps{list-style:none;padding:0;margin:1.5rem 0}
.steps li{display:flex;gap:1rem;padding:.8rem 0;border-bottom:1px solid var(--border);
  font-size:.92rem;align-items:flex-start}
.steps li:last-child{border-bottom:none}
.step-dot{background:var(--blue);color:#fff;border-radius:50%;width:26px;height:26px;
  font-size:.78rem;font-weight:700;display:flex;align-items:center;justify-content:center;
  flex-shrink:0;margin-top:.15rem}

/* ═══ COMPARISON BOX ═══ */
.compare-box{display:grid;grid-template-columns:1fr 1fr;gap:0;border-radius:14px;
  overflow:hidden;margin:1.5rem 0;border:1px solid var(--border)}
.compare-side{padding:1.5rem}
.compare-side.old{background:#fef2f2}
.compare-side.new{background:#f0fdf4}
.compare-side h4{font-size:.9rem;font-weight:700;margin-bottom:.8rem}
.compare-side.old h4{color:var(--red)}
.compare-side.new h4{color:var(--green)}
.compare-side ul{list-style:none;padding:0}
.compare-side ul li{font-size:.86rem;padding:.3rem 0;color:#555}

/* ═══ FOOTER ═══ */
footer{background:var(--navy);color:#93c5fd;text-align:center;padding:2.5rem;font-size:.82rem}
footer p{margin:.3rem 0;opacity:.8}

/* ═══ RESPONSIVE ═══ */
@media(max-width:640px){
  .hero h1{font-size:1.6rem}section{padding:2.5rem 1rem}
  nav{padding:0 .8rem}nav a{font-size:.72rem;padding:.3rem .4rem}
  .learn-grid,.two-col,.compare-box{grid-template-columns:1fr}
  .milestone-row,.maturity-row{flex-wrap:wrap}
  .grid-2,.grid-3{grid-template-columns:1fr}
}
@media print{
  nav{display:none}
  .hero{padding:2rem;break-after:page}
  section{padding:1.5rem 0;break-inside:avoid}
  .discussion{break-inside:avoid;break-before:auto}
  .card,.img-card,.tool-card,.challenge-card,.consult-card,.topic-card{break-inside:avoid}
}
</style>
</head>
<body>

<nav>
  <span class="logo">&#x1F3E5; AI&#x533B;&#x7597;&#x7BA1;&#x7406; &middot; MBA</span>
  <a href="#ch1">CH1 &#x5BFC;&#x8BBA;</a>
  <a href="#ch2">CH2 AI&#x8BA4;&#x77E5;</a>
  <a href="#ch3">CH3 &#x5E94;&#x7528;</a>
  <a href="#ch4">CH4 &#x7CD6;&#x5C0F;&#x667A;</a>
  <a href="#ch5">CH5 &#x672A;&#x6765;</a>
  <a href="#ch6">CH6 &#x6311;&#x6218;</a>
</nav>

<header class="hero">
  <div class="hero-badge">MBA&#x4E13;&#x4E1A;&#x8BFE; &middot; 2026&#x6625;&#x5B63;&#x5B66;&#x671F;</div>
  <h1>&#x7528;&#x4E00;&#x6BB5;&#x5BF9;&#x8BDD;&#xFF0C;&#x9020;&#x51FA;&#x4E00;&#x6B3E;<br><span>AI&#x533B;&#x7597;&#x52A9;&#x624B;</span></h1>
  <p>&#x7CD6;&#x5C0F;&#x667A; &times; Claude Code &times; &#x6570;&#x5B57;&#x5065;&#x5EB7;&#x7BA1;&#x7406;&#x5B9E;&#x8DF5;&#x2014;&#x2014;&#x5F53;&#x4EBA;&#x5DE5;&#x667A;&#x80FD;&#x91CD;&#x5851;&#x533B;&#x7597;&#x751F;&#x6001;&#xFF0C;&#x7BA1;&#x7406;&#x8005;&#x5982;&#x4F55;&#x8BC6;&#x522B;&#x673A;&#x9047;&#x3001;&#x9A7E;&#x9A6D;&#x98CE;&#x9669;&#x3001;&#x6784;&#x5EFA;&#x7ADE;&#x4E89;&#x529B;&#xFF1F;</p>
  <div class="hero-meta">
    <span>&#x1F4DA; 6&#x7AE0;&#x8282;</span>
    <span>&#x23F1; 18&#x5B66;&#x65F6;</span>
    <span>&#x1F3AF; MBA&#x7BA1;&#x7406;&#x7CBE;&#x82F1;</span>
    <span>&#x1F4CA; &#x6848;&#x4F8B;&#x9A71;&#x52A8;</span>
    <span>&#x1F4AC; 4&#x6B21;&#x8BA8;&#x8BBA;</span>
  </div>
</header>
"""

TOC = """
<section id="toc" style="max-width:1100px">
  <h2 style="font-size:1.2rem;color:var(--navy);margin-bottom:1.4rem;font-weight:700">&#x1F4CB; &#x8BFE;&#x7A0B;&#x5730;&#x56FE;</h2>
  <div class="grid-3">
    <a href="#ch1" class="card" style="cursor:pointer;border-left:4px solid var(--blue)">
      <h3>&#x1F4D6; &#x7B2C;&#x4E00;&#x7AE0;&#xFF1A;&#x5BFC;&#x8BBA;</h3>
      <p>&#x7BA1;&#x7406;&#x8005;&#x4E3A;&#x4EC0;&#x4E48;&#x5FC5;&#x987B;&#x7406;&#x89E3;AI&#xFF1F;&#x4E09;&#x91CD;&#x56F0;&#x5883;&#x3001;&#x5B66;&#x4E60;&#x8DEF;&#x5F84;&#x4E0E;AI&#x8FB9;&#x754C;&#x8BA4;&#x77E5;</p>
    </a>
    <a href="#ch2" class="card" style="cursor:pointer;border-left:4px solid var(--purple)">
      <h3>&#x1F9E0; &#x7B2C;&#x4E8C;&#x7AE0;&#xFF1A;AI&#x8BA4;&#x77E5;&#x57FA;&#x7840;</h3>
      <p>&#x4ECE;&#x5386;&#x53F2;&#x5230;&#x524D;&#x6CBF;&#xFF0C;&#x4E09;&#x6B21;&#x6D6A;&#x6F6E;&#x3001;&#x6838;&#x5FC3;&#x6982;&#x5FF5;&#x3001;Vibe Coding&#x3001;&#x5DE5;&#x5177;&#x6F14;&#x8FDB;&#x3001;&#x5B66;&#x672F;&#x91CC;&#x7A0B;&#x7891;</p>
    </a>
    <a href="#ch3" class="card" style="cursor:pointer;border-left:4px solid var(--green)">
      <h3>&#x1F3E5; &#x7B2C;&#x4E09;&#x7AE0;&#xFF1A;AI&#x533B;&#x7597;&#x5E94;&#x7528;&#x5168;&#x666F;</h3>
      <p>&#x516D;&#x5927;&#x573A;&#x666F;&#xFF1A;&#x5F71;&#x50CF;&#x3001;&#x4E34;&#x5E8A;&#x51B3;&#x7B56;&#x3001;&#x6162;&#x75C5;&#x3001;&#x8FD0;&#x8425;&#x3001;&#x836F;&#x7269;&#x7814;&#x53D1;&#x3001;&#x7CBE;&#x51C6;&#x533B;&#x7597;</p>
    </a>
    <a href="#ch4" class="card" style="cursor:pointer;border-left:4px solid var(--orange)">
      <h3>&#x1F916; &#x7B2C;&#x56DB;&#x7AE0;&#xFF1A;&#x7CD6;&#x5C0F;&#x667A;&#x6848;&#x4F8B;</h3>
      <p>&#x4E00;&#x4E2A;&#x771F;&#x5B9E;&#x7684;AI&#x533B;&#x7597;&#x52A9;&#x624B;&#x2014;&#x2014;&#x4ECE;&#x529F;&#x80FD;&#x5230;&#x5F00;&#x53D1;&#xFF0C;&#x7CD6;&#x5C0F;&#x667A;&#x7ED9;&#x7BA1;&#x7406;&#x8005;&#x7684;&#x542F;&#x793A;</p>
    </a>
    <a href="#ch5" class="card" style="cursor:pointer;border-left:4px solid var(--sky)">
      <h3>&#x1F52D; &#x7B2C;&#x4E94;&#x7AE0;&#xFF1A;&#x672A;&#x6765;&#x53D1;&#x5C55;&#x7A7A;&#x95F4;</h3>
      <p>&#x5168;&#x7403;&#x9876;&#x7EA7;&#x54A8;&#x8BE2;&#x673A;&#x6784;&#x6570;&#x636E;&#xFF0C;&#x628A;&#x63E1;AI&#x533B;&#x7597;&#x7684;&#x7ED3;&#x6784;&#x6027;&#x673A;&#x9047;</p>
    </a>
    <a href="#ch6" class="card" style="cursor:pointer;border-left:4px solid var(--red)">
      <h3>&#x26A0;&#xFE0F; &#x7B2C;&#x516D;&#x7AE0;&#xFF1A;&#x6311;&#x6218;&#x4E0E;&#x98CE;&#x9669;</h3>
      <p>IBM Watson&#x8B66;&#x793A;&#x5F55;&#x3001;&#x516B;&#x5927;&#x6697;&#x7901;&#x3001;&#x6838;&#x5FC3;&#x7ED3;&#x8BBA;&#x4E0E;&#x7EFC;&#x5408;&#x8BA8;&#x8BBA;</p>
    </a>
  </div>
</section>
"""

with open(r"C:\Users\ROG\diabetes_agent\build_parts\head.html", "w", encoding="utf-8") as f:
    f.write(HEAD + TOC)
print("head.html OK", len((HEAD+TOC).encode('utf-8')))
