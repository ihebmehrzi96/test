import streamlit as st
from streamlit.components.v1 import html

st.set_page_config(page_title="Do you love me?", page_icon="🔥", layout="centered")

PAGE = r"""
<!doctype html>
<html>
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Do you love me?</title>
  <style>
    :root{
      --yesScale: 1;
      --noScale: 1;
    }
    *{ box-sizing:border-box; }
    html,body{ height:100%; }
    body{
      margin:0;
      font-family: ui-sans-serif, system-ui, -apple-system, Segoe UI, Roboto, Arial, "Noto Sans", "Helvetica Neue", sans-serif;
      display:grid;
      place-items:center;
      background:
        radial-gradient(800px 500px at 30% 25%, rgba(255, 90, 0, 0.18), transparent 60%),
        radial-gradient(700px 450px at 70% 70%, rgba(255, 0, 80, 0.14), transparent 60%),
        radial-gradient(900px 700px at 50% 50%, rgba(120, 60, 255, 0.10), transparent 65%),
        #07070b;
      color:#f3f4f6;
      overflow:hidden;
      padding:18px;
    }

    .card{
      width:min(560px, 96vw);
      border:1px solid rgba(255,255,255,0.10);
      background: rgba(255,255,255,0.06);
      backdrop-filter: blur(10px);
      border-radius: 20px;
      box-shadow: 0 18px 50px rgba(0,0,0,0.45);
      padding: 26px 22px;
      text-align:center;
    }
    h1{
      margin:0 0 8px;
      font-size: clamp(22px, 3.6vw, 34px);
      letter-spacing: .2px;
    }
    .hint{
      margin:0 0 18px;
      opacity:.85;
      font-size: 14px;
    }

    .btnRow{
      display:flex;
      gap:14px;
      justify-content:center;
      align-items:stretch;
      width:100%;
      margin-top: 8px;
    }
    button{
      border:0;
      cursor:pointer;
      padding: 14px 16px;
      border-radius: 16px;
      font-weight: 800;
      font-size: 18px;
      transition: transform .18s ease, filter .18s ease, width .18s ease, opacity .18s ease;
      user-select:none;
      min-width: 120px;
    }

    #yesBtn{
      flex: 1;
      transform: scale(var(--yesScale));
      background: linear-gradient(135deg, rgba(0,255,140,0.95), rgba(180,255,0,0.90));
      color:#06120b;
      filter: drop-shadow(0 10px 18px rgba(0,255,140,0.18));
    }
    #yesBtn:hover{ filter: drop-shadow(0 12px 22px rgba(0,255,140,0.25)); }

    #noBtn{
      flex: 1;
      transform: scale(var(--noScale));
      background: rgba(255,255,255,0.10);
      color:#f8fafc;
      border:1px solid rgba(255,255,255,0.12);
      backdrop-filter: blur(6px);
    }
    #noBtn:hover{ background: rgba(255,255,255,0.14); }

    .overlay{
      position:fixed;
      inset:0;
      display:grid;
      place-items:center;
      background: rgba(0,0,0,0.55);
      backdrop-filter: blur(6px);
      z-index: 50;
    }
    .boom{
      width:min(620px, 94vw);
      border-radius: 22px;
      background: rgba(255,255,255,0.07);
      border:1px solid rgba(255,255,255,0.12);
      padding: 28px 18px 22px;
      text-align:center;
      box-shadow: 0 22px 70px rgba(0,0,0,0.55);
      transform: translateY(14px) scale(.96);
      opacity: 0;
      animation: popIn .45s ease forwards;
    }
    @keyframes popIn{
      to{ transform: translateY(0) scale(1); opacity:1; }
    }
    .big{
      font-size: clamp(22px, 4vw, 38px);
      margin: 8px 0 6px;
      font-weight: 900;
      letter-spacing: .2px;
    }
    .sub{
      margin:0;
      opacity:.9;
      font-size: 14px;
    }
    .badge{
      display:inline-flex;
      align-items:center;
      gap:10px;
      padding: 10px 14px;
      border-radius: 999px;
      background: rgba(255,120,0,0.14);
      border: 1px solid rgba(255,120,0,0.22);
      font-weight: 800;
    }
    .shake{
      display:inline-block;
      animation: shake .6s ease-in-out infinite;
    }
    @keyframes shake{
      0%,100%{ transform: rotate(-2deg) }
      50%{ transform: rotate(2deg) }
    }

    /* Flames */
    .flameBar{
      position:fixed;
      left:0; right:0; bottom:-10px;
      height: 42vh;
      pointer-events:none;
      overflow:hidden;
      z-index: 60;
      display:none;
    }
    .flameBar.on{ display:block; }

    .flame{
      position:absolute;
      bottom:-40px;
      width: 16px;
      height: 16px;
      border-radius: 999px;
      filter: blur(0.5px);
      opacity: .95;
      animation: rise var(--dur) linear infinite;
      transform: translateX(0) scale(1);
      background: radial-gradient(circle at 35% 35%, rgba(255,255,255,0.9), rgba(255,160,0,0.95) 35%, rgba(255,60,0,0.75) 65%, rgba(255,0,0,0.0) 75%);
    }
    @keyframes rise{
      0%   { transform: translateY(0) translateX(0) scale(.9); opacity:.9; }
      70%  { opacity:.75; }
      100% { transform: translateY(-55vh) translateX(var(--drift)) scale(2.4); opacity:0; }
    }
  </style>
</head>

<body>
  <div class="card" id="card">
    <h1>Do you love me?</h1>
    <p class="hint">Choose carefully 😄</p>

    <div class="btnRow">
      <button id="yesBtn">Yes</button>
      <button id="noBtn">No</button>
    </div>
  </div>

  <div class="overlay" id="overlay" style="display:none;">
    <div class="boom">
      <div class="badge"><span class="shake">🔥</span> Mission completed</div>
      <div class="big">Congrats — I knew it!</div>
      <p class="sub">Screenshot this and send it back 😈</p>
    </div>
  </div>

  <div class="flameBar" id="flameBar"></div>

  <script>
    const root = document.documentElement;
    const yesBtn = document.getElementById("yesBtn");
    const noBtn  = document.getElementById("noBtn");
    const card   = document.getElementById("card");
    const overlay= document.getElementById("overlay");
    const flameBar = document.getElementById("flameBar");

    let noClicks = 0;

    function clamp(n, a, b){ return Math.max(a, Math.min(b, n)); }

    function updateSizes(){
      // Make YES grow fast, NO shrink steadily
      const yesScale = clamp(1 + noClicks * 0.22, 1, 4.2);
      const noScale  = clamp(1 - noClicks * 0.14, 0.10, 1);

      root.style.setProperty("--yesScale", yesScale.toFixed(2));
      root.style.setProperty("--noScale",  noScale.toFixed(2));

      // If NO gets too tiny, fade it so it becomes "impossible"
      if (noScale <= 0.14){
        noBtn.style.opacity = "0.08";
        noBtn.style.pointerEvents = "none";
      }
    }

    noBtn.addEventListener("click", () => {
      noClicks++;
      updateSizes();
    });

    yesBtn.addEventListener("click", () => {
      card.style.display = "none";
      overlay.style.display = "grid";
      startFlames();
    });

    function startFlames(){
      flameBar.classList.add("on");
      flameBar.innerHTML = "";

      // Create flame particles
      const count = 80;
      for (let i = 0; i < count; i++){
        const s = document.createElement("span");
        s.className = "flame";
        const left = Math.random() * 100;
        const size = 8 + Math.random() * 22;
        const dur  = 1.2 + Math.random() * 1.6;
        const delay= Math.random() * 1.2;
        const drift= (Math.random() * 140 - 70).toFixed(0) + "px";

        s.style.left = left.toFixed(2) + "vw";
        s.style.width = size.toFixed(0) + "px";
        s.style.height= size.toFixed(0) + "px";
        s.style.setProperty("--dur", dur.toFixed(2) + "s");
        s.style.setProperty("--drift", drift);
        s.style.animationDelay = delay.toFixed(2) + "s";

        flameBar.appendChild(s);
      }
    }

    // Initialize
    updateSizes();
  </script>
</body>
</html>
"""

html(PAGE, height=720, scrolling=False)
