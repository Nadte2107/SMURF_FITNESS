from __future__ import annotations


def get_competition_html() -> str:
    return r"""<!DOCTYPE html><html lang="vi" class="dark h-full"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Thi đấu | Smurf Fitness</title><script src="https://cdn.tailwindcss.com?plugins=forms"></script>
<style>
body{font-family:Inter,system-ui,sans-serif;background:#07080b;color:#f4f4f5} .glass{background:#17191e;border:1px solid rgba(255,255,255,.12)} select{color-scheme:dark}
.match-layout{display:grid;grid-template-columns:minmax(0,2fr) minmax(260px,1fr);gap:12px;align-items:stretch}
.match-feed{position:relative;height:clamp(620px,58vw,820px);min-height:0;background:#000;border:1px solid #30343c;overflow:hidden}
.match-layout{align-items:start}
@media(min-width:1024px) and (min-height:650px){.match-feed{height:calc(100dvh - 7rem)}}
@media(max-width:1023px){.match-feed{height:clamp(520px,135vw,720px)}}
.match-controls{display:flex;flex-direction:column;gap:14px;padding:16px;min-width:0}
.match-demo{flex:1;min-height:160px;max-height:380px;background:white;overflow:hidden}.match-demo img{width:100%;height:100%;object-fit:contain}
.score-box{position:absolute;bottom:12px;z-index:10;min-width:92px;background:rgba(0,0,0,.8);border:1px solid #36404a;padding:8px 12px}
html,.scrollbar-flow{scrollbar-width:thin;scrollbar-color:transparent transparent}
html::-webkit-scrollbar,.scrollbar-flow::-webkit-scrollbar{width:7px}
html::-webkit-scrollbar-track,.scrollbar-flow::-webkit-scrollbar-track{background:transparent}
html::-webkit-scrollbar-thumb,.scrollbar-flow::-webkit-scrollbar-thumb{background:transparent;border-radius:9999px}
html.scrollbar-active,.scrollbar-flow.scrollbar-active{scrollbar-color:rgba(161,161,170,.55) transparent}
html.scrollbar-active::-webkit-scrollbar-thumb,.scrollbar-flow.scrollbar-active::-webkit-scrollbar-thumb{background:rgba(161,161,170,.55)}
@media(max-width:760px){.match-layout{grid-template-columns:1fr}.match-feed{height:clamp(520px,135vw,720px)}.match-demo{height:220px;flex:none}}
</style>
</head><body class="min-h-full">
<header class="border-b border-white/10 px-4 py-3 flex items-center justify-between"><a href="/" class="flex items-center gap-3 font-extrabold tracking-wide"><img src="https://lh3.googleusercontent.com/aida-public/AB6AXuAMq7rJI3aRSSeattprqkNFKoDR5fbMSrl5d_n7u7iO3KP7XfiSBlv7Ouffi9YAhKZDke4jvfPaaMd3NSPMszqK9BsqTe4JqWkn_79pNtLOEXzbaIDieE5SCDkZ5NbKk7QXe-hlswVd3B9aJ6cgUUwt_ugmiMSUhkxkAgNOvsFLDSU_8cnSXgJWCPZewsbr8zCCa1bzfWumSwF8t0bqWwF9i5xM7I7klLzwVE8TiRubMAPIy2zKldtGHQ" alt="Smurf Fitness" class="h-12 w-12 object-cover border border-white/20">SMURF FITNESS</a><a href="/" class="text-sm text-zinc-400 hover:text-white">Trang chủ</a></header>
<main class="max-w-[1600px] mx-auto px-3 py-3">
<section id="match-view" class="match-layout">
<div class="match-feed">
<img id="competition-feed" src="/api/video_feed" alt="Hình ảnh camera thi đấu, chia hai nửa" class="absolute inset-0 w-full h-full object-contain">
<div class="pointer-events-none absolute inset-x-2 top-2 z-10 flex justify-between text-[11px] font-bold"><span id="detect-1" class="bg-black/70 border border-cyan-400/40 px-2 py-1 text-cyan-300">Người 1 · Đang tìm</span><span id="detect-2" class="bg-black/70 border border-lime-400/40 px-2 py-1 text-lime-300">Người 2 · Đang tìm</span></div>
<div class="score-box left-3 text-cyan-300"><p class="text-xs">Người 1 · rep</p><p id="score-1" class="text-2xl font-black">0</p></div>
<div class="score-box right-3 text-lime-300"><p class="text-xs">Người 2 · rep</p><p id="score-2" class="text-2xl font-black">0</p></div>
<div id="cam-message" class="absolute inset-0 flex items-center justify-center text-center p-6 bg-black/65 text-zinc-200">Đang kết nối camera…</div>
</div>
<div class="match-controls glass">
<h1 class="text-xl font-bold">Thi đấu</h1>
<label class="flex flex-col gap-2 text-sm text-zinc-300">Động tác
<select id="exercise-select" class="bg-zinc-900 border border-white/15 px-3 py-2"><option value="squat">Squat</option><option value="jumping_jack">Jumping Jack</option><option value="high_knees">High Knees</option><option value="push_up">Push up</option><option value="stand_side_leg_raises">Stand Side Leg Raises</option><option value="single_leg_romanian_deadlift">Single-Leg Romanian Deadlift</option><option value="skater_squat">Skater Squat</option><option value="leg_raise">Leg raise</option><option value="reverse_lunge">Reverse lunge</option></select></label>
<div><p class="text-xs text-zinc-400">Thời gian còn lại</p><div id="timer" class="font-mono text-3xl font-black tabular-nums">00:30</div></div>
<div class="match-demo"><img id="match-demo-image" src="/static/Squats.gif" alt="Mô phỏng động tác đã chọn"></div>
<button id="start-button" disabled class="bg-lime-400 px-5 py-3 font-bold text-black disabled:opacity-40">Bắt đầu thi đấu</button>
<p id="status" class="text-xs text-zinc-400" aria-live="polite"></p>
</div>
</section>
<section id="result-view" class="hidden glass max-w-3xl mx-auto rounded-3xl p-7 md:p-12 text-center shadow-2xl">
<div class="mx-auto mb-5 h-16 w-16 rounded-full border border-lime-400/40 bg-lime-400/10 flex items-center justify-center text-3xl text-lime-300">✓</div>
<p class="text-xs tracking-[.24em] text-lime-300 font-bold">TRẬN ĐẤU ĐÃ KẾT THÚC</p>
<h1 class="text-3xl md:text-4xl font-black mt-3">Kết quả thi đấu</h1>
<p id="result-exercise" class="text-zinc-400 mt-2"></p>
<p id="winner-message" class="text-xl md:text-2xl font-bold mt-5"></p>
<div class="grid grid-cols-2 gap-3 md:gap-5 mt-6">
<div class="rounded-2xl border border-cyan-400/30 bg-cyan-400/[.07] p-5"><p class="text-sm text-cyan-300 font-bold">PLAYER 1</p><p id="result-score-1" class="text-5xl font-black mt-2">0</p><p class="text-xs text-zinc-400 mt-1">rep trong 30 giây</p></div>
<div class="rounded-2xl border border-lime-400/30 bg-lime-400/[.07] p-5"><p class="text-sm text-lime-300 font-bold">PLAYER 2</p><p id="result-score-2" class="text-5xl font-black mt-2">0</p><p class="text-xs text-zinc-400 mt-1">rep trong 30 giây</p></div>
</div>
<div class="flex flex-col sm:flex-row justify-center gap-3 mt-8"><button id="replay-button" class="rounded-full bg-lime-400 px-8 py-3 font-bold text-black">Đấu lại</button><a href="/" class="rounded-full border border-white/15 bg-white/5 px-8 py-3 font-semibold text-white">Về trang chủ</a></div>
</section>
</main>
<script>
(() => {
 const $=id=>document.getElementById(id), button=$('start-button'), message=$('cam-message');
 const demos={squat:'Squats.gif',jumping_jack:'Jumpingjacks.gif',high_knees:'HighKnees.gif',push_up:'Push_up.gif',stand_side_leg_raises:'Stand_Side_Leg_Raises.gif',single_leg_romanian_deadlift:'Single_Leg_Romanian_Deadlift.gif',skater_squat:'Skater_Squat.gif',leg_raise:'Leg_raise.gif',reverse_lunge:'Reverse_Lunge.gif'};
 const select=$('exercise-select'),demo=$('match-demo-image');
 const updateDemo=()=>{demo.src='/static/'+demos[select.value];demo.alt='Mô phỏng '+select.selectedOptions[0].textContent};
 select.addEventListener('change',updateDemo);updateDemo();
 let running=false, busy=false;
 const showResult=s=>{
   $('match-view').classList.add('hidden');$('result-view').classList.remove('hidden');
   $('result-score-1').textContent=s.players?.[0]??0;$('result-score-2').textContent=s.players?.[1]??0;
   $('result-exercise').textContent=$('exercise-select').selectedOptions[0]?.textContent||'';
   $('winner-message').textContent=s.winner==='draw'?'Hai người chơi hòa nhau!':`Người chơi ${s.winner} chiến thắng!`;
 };
 const start=async()=>{if(busy)return;busy=true;$('result-view').classList.add('hidden');$('match-view').classList.remove('hidden');button.disabled=true;$('status').textContent='Đang chuẩn bị trận đấu…';try{const r=await fetch('/api/competition/start',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({exercise:$('exercise-select').value})});if(!r.ok)throw Error((await r.json()).detail||'Không thể bắt đầu');const s=await r.json();running=s.active;select.disabled=true;button.textContent='Đang thi đấu';}catch(e){$('status').textContent=e.message;button.disabled=false;}finally{busy=false;}};
 button.addEventListener('click',start);$('replay-button').addEventListener('click',start);
 const poll=async()=>{try{const s=await(await fetch('/api/competition/state',{cache:'no-store'})).json();
   if(s.camera_error){message.textContent='Lỗi camera: '+s.camera_error;message.style.display='flex';button.disabled=true;return}
   if(s.camera==='running'&&s.fps>0){message.style.display='none';if(!running)button.disabled=false;}
   $('score-1').textContent=s.players?.[0]??0;$('score-2').textContent=s.players?.[1]??0;
   [0,1].forEach(i=>{$('detect-'+(i+1)).textContent='Người '+(i+1)+' · '+(s.detected?.[i]?'Đã nhận diện':'Đang tìm')});
   if(s.active){running=true;button.disabled=true;button.textContent='Đang thi đấu';$('timer').textContent='00:'+String(s.seconds_left).padStart(2,'0');$('status').textContent='';}
   else if(s.finished){running=false;select.disabled=false;$('timer').textContent='00:00';showResult(s);}
   else {$('timer').textContent='00:30';}
 }catch(_){}}
 setInterval(poll,200);poll();
})();
</script>
<script data-purpose="scrollbar-interaction-flow">
(() => {
 let timer;
 const reveal=()=>{document.documentElement.classList.add('scrollbar-active');clearTimeout(timer);timer=setTimeout(()=>document.documentElement.classList.remove('scrollbar-active'),1600)};
 ['wheel','touchmove','pointermove','keydown','scroll'].forEach(name=>window.addEventListener(name,reveal,{passive:name!=='keydown'}));
})();
</script></body></html>"""
