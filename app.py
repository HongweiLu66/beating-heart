import json, streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="爱你宝宝 ❤️", page_icon="❤️", layout="centered")
st.title("💖 跳动爱心（Love Heart）")

with st.sidebar:
    st.header("设置")
    text = st.text_input("中心文案", value="爱你宝宝 ❤️")
    particles = st.slider("粒子数量", 200, 1500, 900, 50)
    amp = st.slider("心跳幅度", 0.02, 0.20, 0.08, 0.01)
    freq = st.slider("心跳频率 (Hz)", 0.5, 2.0, 1.25, 0.05)
    heart_color = st.color_picker("爱心颜色", "#ff6aa0")
    bg_color = st.color_picker("背景色", "#0d0f13")
    text_color = st.color_picker("文字颜色", "#ffe7f1")
    st.caption("提示：手机横屏观看更好看。")

cfg = dict(text=text, particles=particles, amp=amp, freq=freq,
           heart_color=heart_color, bg_color=bg_color, text_color=text_color)

html = f"""
<!doctype html>
<html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1">
<style>
  html,body{{margin:0;height:100%;background:{cfg['bg_color']};overflow:hidden;
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Arial,"Helvetica Neue",sans-serif}}
  #wrap{{position:relative;width:100vw;height:70vh;max-height:80vh}}
  canvas{{position:absolute;inset:0;width:100%;height:100%}}
  .label{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);
    color:{cfg['text_color']};font-weight:800;letter-spacing:.5px;text-align:center;
    text-shadow:0 2px 12px rgba(0,0,0,.35);user-select:none;pointer-events:none}}
</style></head>
<body>
<div id="wrap"><canvas id="c"></canvas><div id="label" class="label"></div></div>
<script>
(function(){{
  const cfg = {json.dumps(cfg)};
  const wrap=document.getElementById('wrap');
  const canvas=document.getElementById('c'); const ctx=canvas.getContext('2d');
  const label=document.getElementById('label'); label.textContent=cfg.text;
  let W,H,scale;
  function resize(){{
    const dpr=window.devicePixelRatio||1;
    W=wrap.clientWidth; H=wrap.clientHeight;
    canvas.width=Math.round(W*dpr); canvas.height=Math.round(H*dpr);
    canvas.style.width=W+'px'; canvas.style.height=H+'px';
    ctx.setTransform(dpr,0,0,dpr,0,0);
    scale=Math.min(W,H)/2.2/16; label.style.fontSize=Math.max(18,Math.min(W,H)*0.06)+'px';
  }}
  window.addEventListener('resize',resize,{{passive:true}}); resize();
  function heart(t){{const x=16*Math.pow(Math.sin(t),3);
    const y=13*Math.cos(t)-5*Math.cos(2*t)-2*Math.cos(3*t)-Math.cos(4*t); return [x,y];}}
  const N=cfg.particles;
  const particles=new Array(N).fill(0).map(_=>({{t:Math.random()*Math.PI*2,
    jitter:(Math.random()*1.6-0.8),life:Math.floor(Math.random()*120),
    lifeMax:60+Math.floor(Math.random()*140)}}));
  function hexToRgb(h){{h=h.replace('#','');const n=parseInt(h,16);
    return {{r:(n>>16)&255,g:(n>>8)&255,b:n&255}}}}
  const base=hexToRgb(cfg.heart_color);
  let start=performance.now();
  function tick(now){{
    const t=(now-start)/1000, beat=1+cfg.amp*Math.sin(2*Math.PI*cfg.freq*t);
    ctx.clearRect(0,0,W,H);
    for(let i=0;i<N;i++){{const p=particles[i]; let [x,y]=heart(p.t);
      x=(x+p.jitter)*beat; y=(y+p.jitter)*beat;
      const cx=W/2 + x*scale, cy=H/2 - y*scale*0.95;
      p.life=(p.life+1)%p.lifeMax; const a=p.life/p.lifeMax;
      const r=2;
      const cr=Math.round(base.r+(255-base.r)*a);
      const cg=Math.round(base.g+(255-base.g)*a);
      const cb=Math.round(base.b+(255-base.b)*a);
      ctx.fillStyle = `rgb(${{cr}},${{cg}},${{cb}})`;
      ctx.beginPath(); ctx.arc(cx,cy,r,0,Math.PI*2); ctx.fill();
    }}
    requestAnimationFrame(tick);
  }}
  requestAnimationFrame(tick);
}})();
</script></body></html>
"""
components.html(html, height=520, scrolling=False)
