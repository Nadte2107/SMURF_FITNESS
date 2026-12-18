from __future__ import annotations


def get_home_html() -> str:
    """Return the home screen exported from Stitch."""
    return r"""<!DOCTYPE html><html class="dark" lang="vi"><head>
<meta charset="utf-8">
<meta content="width=device-width, initial-scale=1.0" name="viewport">
<title>Smurf Fitness - Trợ Lý Tập Luyện AI</title>
<!-- Tailwind CSS CDN v3 -->
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<script>
    tailwind.config = {
      darkMode: 'class',
      theme: {
        extend: {
          colors: {
            appleBg: '#050507',
            appleCard: '#121216',
            appleCardHover: '#18181f',
            appleBorder: 'rgba(255, 255, 255, 0.08)',
            appleBlue: '#0071e3',
            appleNeon: '#a3e635',
            applePurple: '#af52de',
          },
          fontFamily: {
            sans: ['-apple-system', 'BlinkMacSystemFont', '"SF Pro Display"', '"SF Pro Text"', 'Inter', 'Segoe UI', 'Roboto', 'sans-serif'],
          },
          boxShadow: {
            'glow-blue': '0 0 35px -5px rgba(0, 113, 227, 0.35)',
            'glow-neon': '0 0 30px -5px rgba(163, 230, 53, 0.3)',
            'glow-purple': '0 0 35px -5px rgba(175, 82, 222, 0.35)',
            'apple-card': '0 10px 30px -10px rgba(0, 0, 0, 0.7)',
          }
        }
      }
    }
  </script>
<!-- BEGIN: Custom Styles -->
<style data-purpose="apple-glass-styling">
    /* Hiệu ứng kính mờ chuẩn Apple macOS/iOS */
    .glass-nav {
      background: rgba(10, 10, 12, 0.75);
      backdrop-filter: blur(24px);
      -webkit-backdrop-filter: blur(24px);
    }
    .glass-card {
      background: rgba(18, 18, 22, 0.7);
      backdrop-filter: blur(20px);
      -webkit-backdrop-filter: blur(20px);
      border: 1px solid rgba(255, 255, 255, 0.08);
    }
    .glass-dock {
      background: rgba(22, 22, 28, 0.75);
      backdrop-filter: blur(30px);
      -webkit-backdrop-filter: blur(30px);
      border: 1px solid rgba(255, 255, 255, 0.14);
      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.6);
    }
  </style>
<style data-purpose="ambient-gradients">
    /* Gradient nền ambient huyền ảo */
    .ambient-glow-top {
      position: absolute;
      top: -150px;
      left: 20%;
      width: min(600px, 80%);
      height: 450px;
      background: radial-gradient(circle, rgba(0, 113, 227, 0.12) 0%, rgba(175, 82, 222, 0.08) 50%, rgba(0, 0, 0, 0) 70%);
      pointer-events: none;
      z-index: 0;
    }
    .ambient-glow-right {
      position: absolute;
      top: 15%;
      right: 0;
      width: min(500px, 100%);
      height: 500px;
      background: radial-gradient(circle, rgba(163, 230, 53, 0.08) 0%, rgba(0, 113, 227, 0.05) 50%, rgba(0, 0, 0, 0) 70%);
      pointer-events: none;
      z-index: 0;
    }
  </style>
<!-- END: Custom Styles -->
<style data-purpose="scrollbar-flow">
.scrollbar-flow { -webkit-overflow-scrolling:touch; scrollbar-width:thin; scrollbar-color:transparent transparent; }
.scrollbar-flow::-webkit-scrollbar { width:7px; }
.scrollbar-flow::-webkit-scrollbar-track { background:transparent; }
.scrollbar-flow::-webkit-scrollbar-thumb { background:transparent; border-radius:9999px; transition:background-color .25s ease; }
.scrollbar-flow.scrollbar-active { scrollbar-color:rgba(161,161,170,.55) transparent; }
.scrollbar-flow.scrollbar-active::-webkit-scrollbar-thumb { background:rgba(161,161,170,.55); }
html { scrollbar-width:thin; scrollbar-color:transparent transparent; }
html::-webkit-scrollbar { width:7px; } html::-webkit-scrollbar-track { background:transparent; } html::-webkit-scrollbar-thumb { background:transparent; border-radius:9999px; transition:background-color .25s ease; }
html.scrollbar-active { scrollbar-color:rgba(161,161,170,.55) transparent; } html.scrollbar-active::-webkit-scrollbar-thumb { background:rgba(161,161,170,.55); }
</style>
<style data-purpose="square-home-panels">
body .rounded-xl,body .rounded-2xl,body .rounded-3xl { border-radius:0 !important; }
#exercise-list .glass-card { background:linear-gradient(135deg,rgba(0,113,227,.16),rgba(0,48,104,.08)); border-color:rgba(0,210,255,.2); }
#exercise-list .glass-card:hover { background:linear-gradient(135deg,rgba(0,113,227,.25),rgba(0,48,104,.12)); border-color:rgba(0,210,255,.6); }
#exercise-list a[href="/workout"] { border-radius:0 !important; }
</style>
<style data-purpose="home-reading-layout">
#home-header-row{display:grid;grid-template-columns:auto minmax(0,1fr) auto;align-items:center;gap:1.25rem;min-height:4.5rem}
#home-slogan{font-family:"Best Swashed",Georgia,serif;text-align:center;color:#c7eeff;font-size:clamp(1rem,1.8vw,1.8rem);line-height:1.55;letter-spacing:.035em;padding:.2em 0;overflow-wrap:anywhere}
#home-layout h1{line-height:1.28;letter-spacing:-.025em;padding:.12em 0}
#home-layout h1 span{display:block;line-height:1.28;padding:.08em 0}
#home-layout h1 br{display:none}
#home-layout{align-items:start!important;gap:clamp(1.5rem,3vw,3rem)!important}
#home-main{height:auto!important;max-height:none!important;overflow:visible!important;padding-bottom:3rem!important}
#gift-credit{position:static!important;display:block;clear:both;margin:0 auto;padding:3rem 1.25rem 4rem;border-top:1px solid rgba(255,255,255,.1);line-height:1.65;letter-spacing:.035em}
#gift-credit .member-credits{line-height:1.75;letter-spacing:.025em}
#gift-credit p{margin:0}
#gift-credit > p{margin-bottom:1.5rem;line-height:1.8;letter-spacing:.065em}
#gift-credit .member-credits p + p{margin-top:.75rem}
@media(max-width:1100px){#home-header-row{grid-template-columns:minmax(0,1fr) auto;gap:.35rem 1rem;padding-top:.4rem;padding-bottom:.4rem}#home-slogan{grid-column:1/-1;grid-row:2;font-size:1.15rem}}
@media(max-width:640px){#home-header-row{display:flex;flex-wrap:wrap;justify-content:center}#home-slogan{width:100%;order:3}#home-header-row > div{max-width:100%}}
</style>
</head>
<body class="bg-black text-zinc-100 font-sans antialiased min-h-screen relative selection:bg-appleBlue selection:text-white pb-32 overflow-x-hidden">
<!-- Ánh sáng nền Ambient Apple -->
<div class="ambient-glow-top"></div>
<div class="ambient-glow-right"></div>
<!-- BEGIN: TopNavigation -->
<header class="sticky top-0 z-50 glass-nav border-b border-white/10 transition-all duration-300">
<div id="home-header-row" class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
<!-- Nhận diện thương hiệu & Trợ lý -->
<div class="flex items-center gap-2 py-2">
  <a class="flex items-center gap-3 group" href="#">
    <img src="https://lh3.googleusercontent.com/aida-public/AB6AXuAMq7rJI3aRSSeattprqkNFKoDR5fbMSrl5d_n7u7iO3KP7XfiSBlv7Ouffi9YAhKZDke4jvfPaaMd3NSPMszqK9BsqTe4JqWkn_79pNtLOEXzbaIDieE5SCDkZ5NbKk7QXe-hlswVd3B9aJ6cgUUwt_ugmiMSUhkxkAgNOvsFLDSU_8cnSXgJWCPZewsbr8zCCa1bzfWumSwF8t0bqWwF9i5xM7I7klLzwVE8TiRubMAPIy2zKldtGHQ" alt="SMURF FITNESS Logo" class="h-14 w-14 object-cover rounded-2xl shadow-[0_0_20px_rgba(0,210,255,0.3)] border border-white/20 transition-transform duration-300 group-hover:scale-105">
    <span class="text-xl font-extrabold tracking-tight bg-gradient-to-r from-white via-slate-100 to-slate-400 bg-clip-text text-transparent">SMURF FITNESS</span>
  </a>
  <div class="h-12 w-px bg-white/15 mx-4"></div>
  <div class="flex flex-col justify-center">
    <div class="flex items-center gap-2">
      <span id="home-greeting" class="text-lg font-bold text-white tracking-tight">Xin chào</span>
      <span class="w-2 h-2 rounded-full bg-appleNeon animate-pulse shadow-glow-neon"></span>
    </div>
    <span class="text-xs text-zinc-400 font-medium">Sẵn sàng tập luyện hôm nay</span>
  </div>
</div>
<!-- Điều hướng trung tâm -->
<div id="home-slogan">Xì Trum - Xì Trong</div>

<!-- Chỉ số cá nhân & Hồ sơ người dùng -->
<div class="flex items-center gap-3">
<!-- Ngày tháng hiện tại -->
<div class="flex items-center gap-2 bg-white/5 border border-white/10 px-3 py-2 rounded-full">
<svg class="h-4 w-4 text-appleNeon" fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 2v4m8-4v4M3 10h18M5 4h14a2 2 0 012 2v14H3V6a2 2 0 012-2z" stroke-linecap="round" stroke-linejoin="round" stroke-width="2"></path></svg>
<span id="real-date" class="text-xs font-semibold text-zinc-200 whitespace-nowrap" aria-live="polite"></span>
</div>
<!-- Chuông thông báo kính mờ -->
<button id="workout-history-button" type="button" aria-label="Xem lịch sử tập luyện" class="relative w-12 h-12 rounded-full bg-white/5 hover:bg-white/10 border border-white/10 flex items-center justify-center text-zinc-300 hover:text-white transition-all">
<svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
<path d="M15 17h5l-1.405-1.405A2.032 2.032 0 0118 14.158V11a6.002 6.002 0 00-4-5.659V5a2 2 0 10-4 0v.341C7.67 6.165 6 8.388 6 11v3.159c0 .538-.214 1.055-.595 1.436L4 17h5m6 0v1a3 3 0 11-6 0v-1m6 0H9" stroke-linecap="round" stroke-linejoin="round" stroke-width="2"></path>
</svg>
<span class="absolute top-2 right-2 w-1.5 h-1.5 bg-appleNeon rounded-full"></span>
</button>
<!-- Mở hồ sơ và ảnh đại diện -->
<button id="profile-avatar-button" type="button" aria-label="Mở thông tin cá nhân" class="w-14 h-14 rounded-full p-[2px] bg-gradient-to-tr from-appleBlue via-applePurple to-appleNeon shadow-md overflow-hidden">
  <span class="w-full h-full rounded-full bg-zinc-900 flex items-center justify-center overflow-hidden">
    <img id="profile-avatar" class="hidden w-full h-full object-cover" alt="Ảnh đại diện">
    <span id="profile-initials" class="text-xs font-bold text-white">?</span>
  </span>
</button>
</div>
</div>
</header>
<!-- END: TopNavigation -->
<!-- BEGIN: MainContent -->
<main id="home-main" class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-8 space-y-12 relative z-10">
<!-- BEGIN: HeroSection -->
<section id="home-layout" class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
<div class="lg:col-span-5 space-y-6 pt-4">
<h1 class="text-3xl sm:text-4xl lg:text-5xl font-extrabold text-white tracking-tight leading-tight">Tập khỏe hơn,<br><span class="bg-clip-text text-transparent bg-gradient-to-r from-white via-zinc-200 to-zinc-400">mỗi ngày một chút.</span></h1>
<p class="mt-3 text-base text-zinc-400 max-w-xl font-normal leading-relaxed">Chọn bài tập phù hợp, định hình chuẩn form qua camera trí tuệ nhân tạo và chinh phục thể lực cùng Smurf Fitness.</p>
<div id="bmi-home" class="border border-white/10 bg-white/[.03] p-4" aria-live="polite">
<div class="flex items-center justify-between gap-3"><div><p class="text-xs font-semibold text-zinc-400">Chỉ số BMI</p><p id="bmi-home-value" class="mt-1 text-xl font-bold text-white">Chưa nhập</p></div><button id="bmi-home-edit" type="button" class="border border-[#00d2ff]/40 px-3 py-2 text-sm font-semibold text-[#00d2ff]">Nhập chỉ số</button></div>
</div>
<div class="flex flex-wrap items-center gap-3">
<a href="/competition" class="inline-flex items-center gap-2 mt-4 border border-[#00d2ff]/40 bg-[#00d2ff]/10 px-5 py-3 text-sm font-bold text-[#00d2ff] hover:bg-[#00d2ff]/20 transition-colors">Thi đấu 30 giây <span aria-hidden="true">→</span></a>
<div id="plan-entry" class="inline-flex mt-4"><button id="plan-start" type="button" class="inline-flex items-center gap-2 border border-[#00d2ff]/40 bg-[#00d2ff]/10 px-5 py-3 text-sm font-bold text-[#00d2ff] hover:bg-[#00d2ff]/20">Tạo lộ trình <span aria-hidden="true">→</span></button></div>
</div>

<div id="muscle-preview" class="hidden rounded-2xl border border-white/10 bg-white/[0.04] p-4 shadow-xl" aria-live="polite"><h2 id="muscle-preview-title" class="text-sm font-bold tracking-wide text-[#00d2ff]">VÙNG TẬP TRUNG</h2><div class="mt-3 grid grid-cols-[minmax(0,1fr)_minmax(120px,42%)] items-center gap-3"><div id="muscle-preview-tags" class="flex flex-col items-start gap-2"></div><img id="muscle-preview-image" class="h-48 w-full rounded-xl bg-white object-contain" alt="Sơ đồ vùng cơ tập trung"></div></div>
</div>
<div class="lg:col-span-7 space-y-4">
<div class="flex items-center justify-between"><h2 class="text-xs font-semibold uppercase tracking-wider text-zinc-400">Chọn bài tập</h2></div>
<div id="exercise-list" tabindex="0" aria-label="Danh sách bài tập, cuộn để xem thêm" class="scrollbar-flow grid grid-cols-1 sm:grid-cols-2 gap-4 lg:max-h-none lg:overflow-visible lg:overscroll-contain lg:pr-2">
<div class="glass-card p-5 border border-blue-400/20 hover:border-blue-400/60 transition-all"><h3 data-exercise-heading="squat" class="text-lg font-bold text-white">Squat</h3><p class="text-xs text-zinc-400 mt-1 min-h-8">Tăng cường cơ đùi và cơ mông.</p><a href="/workout" onclick="sessionStorage.setItem('smurfExercise','squat')" class="mt-4 w-full border border-blue-300/30 bg-[#0071e3] px-4 py-2.5 text-sm font-bold text-white flex justify-center hover:bg-[#0a84ff] transition-colors">Bắt đầu ngay</a></div>
<div class="glass-card p-5 border border-blue-400/20 hover:border-blue-400/60 transition-all"><h3 data-exercise-heading="jumping_jack" class="text-lg font-bold text-white">Jumping Jack</h3><p class="text-xs text-zinc-400 mt-1 min-h-8">Vận động toàn thân, cải thiện sức bền.</p><a href="/workout" onclick="sessionStorage.setItem('smurfExercise','jumping_jack')" class="mt-4 w-full border border-blue-300/30 bg-[#0071e3] px-4 py-2.5 text-sm font-bold text-white flex justify-center hover:bg-[#0a84ff] transition-colors">Bắt đầu ngay</a></div>
<div class="glass-card p-5 border border-blue-400/20 hover:border-blue-400/60 transition-all"><h3 data-exercise-heading="plank" class="text-lg font-bold text-white">Plank</h3><p class="text-xs text-zinc-400 mt-1 min-h-8">Rèn luyện cơ lõi và sức bền.</p><a href="/workout" onclick="sessionStorage.setItem('smurfExercise','plank')" class="mt-4 w-full border border-blue-300/30 bg-[#0071e3] px-4 py-2.5 text-sm font-bold text-white flex justify-center hover:bg-[#0a84ff] transition-colors">Bắt đầu ngay</a></div>
<div class="glass-card p-5 border border-blue-400/20 hover:border-blue-400/60 transition-all"><h3 data-exercise-heading="high_knees" class="text-lg font-bold text-white">High Knees</h3><p class="text-xs text-zinc-400 mt-1 min-h-8">Chạy tại chỗ, nâng cao gối theo nhịp.</p><a href="/workout" onclick="sessionStorage.setItem('smurfExercise','high_knees')" class="mt-4 w-full border border-blue-300/30 bg-[#0071e3] px-4 py-2.5 text-sm font-bold text-white flex justify-center hover:bg-[#0a84ff] transition-colors">Bắt đầu ngay</a></div>
<div class="glass-card p-5 border border-blue-400/20 hover:border-blue-400/60 transition-all"><h3 data-exercise-heading="push_up" class="text-lg font-bold text-white">Push up</h3><p class="text-xs text-zinc-400 mt-1 min-h-8">Tăng cường ngực, vai và tay sau.</p><a href="/workout" onclick="sessionStorage.setItem('smurfExercise','push_up')" class="mt-4 w-full border border-blue-300/30 bg-[#0071e3] px-4 py-2.5 text-sm font-bold text-white flex justify-center hover:bg-[#0a84ff] transition-colors">Bắt đầu ngay</a></div>
<div class="glass-card p-5 border border-blue-400/20 hover:border-blue-400/60 transition-all"><h3 data-exercise-heading="leg_raise" class="text-lg font-bold text-white">Leg raise</h3><p class="text-xs text-zinc-400 mt-1 min-h-8">Tập trung vào cơ bụng và cơ lõi.</p><a href="/workout" onclick="sessionStorage.setItem('smurfExercise','leg_raise')" class="mt-4 w-full border border-blue-300/30 bg-[#0071e3] px-4 py-2.5 text-sm font-bold text-white flex justify-center hover:bg-[#0a84ff] transition-colors">Bắt đầu ngay</a></div>
<div class="glass-card p-5 border border-blue-400/20 hover:border-blue-400/60 transition-all"><h3 data-exercise-heading="stand_side_leg_raises" class="text-lg font-bold text-white">Stand Side Leg Raises</h3><p class="text-xs text-zinc-400 mt-1 min-h-8">Tăng cường cơ mông và cơ đùi ngoài.</p><a href="/workout" onclick="sessionStorage.setItem('smurfExercise','stand_side_leg_raises')" class="mt-4 w-full border border-blue-300/30 bg-[#0071e3] px-4 py-2.5 text-sm font-bold text-white flex justify-center hover:bg-[#0a84ff] transition-colors">Bắt đầu ngay</a></div>
<div class="glass-card p-5 border border-blue-400/20 hover:border-blue-400/60 transition-all"><h3 data-exercise-heading="single_leg_romanian_deadlift" class="text-lg font-bold text-white">Single-Leg Romanian Deadlift</h3><p class="text-xs text-zinc-400 mt-1 min-h-8">Rèn luyện gân kheo, mông và thăng bằng.</p><a href="/workout" onclick="sessionStorage.setItem('smurfExercise','single_leg_romanian_deadlift')" class="mt-4 w-full border border-blue-300/30 bg-[#0071e3] px-4 py-2.5 text-sm font-bold text-white flex justify-center hover:bg-[#0a84ff] transition-colors">Bắt đầu ngay</a></div>
<div class="glass-card p-5 border border-blue-400/20 hover:border-blue-400/60 transition-all"><h3 data-exercise-heading="skater_squat" class="text-lg font-bold text-white">Skater Squat</h3><p class="text-xs text-zinc-400 mt-1 min-h-8">Tập chân đơn, cơ mông và khả năng giữ thăng bằng.</p><a href="/workout" onclick="sessionStorage.setItem('smurfExercise','skater_squat')" class="mt-4 w-full border border-blue-300/30 bg-[#0071e3] px-4 py-2.5 text-sm font-bold text-white flex justify-center hover:bg-[#0a84ff] transition-colors">Bắt đầu ngay</a></div>
<div class="glass-card p-5 border border-blue-400/20 hover:border-blue-400/60 transition-all"><h3 data-exercise-heading="reverse_lunge" class="text-lg font-bold text-white">Reverse Lunge</h3><p class="text-xs text-zinc-400 mt-1 min-h-8">Tập trung vào cơ đùi, mông và bắp chân.</p><a href="/workout" onclick="sessionStorage.setItem('smurfExercise','reverse_lunge')" class="mt-4 w-full border border-blue-300/30 bg-[#0071e3] px-4 py-2.5 text-sm font-bold text-white flex justify-center hover:bg-[#0a84ff] transition-colors">Bắt đầu ngay</a></div>
</div></div></section>
<!-- END: HeroSection -->
<!-- BEGIN: DailyQuestsSection -->
<section class="pt-4 space-y-6" id="nhiem-vu">
<div class="flex flex-col sm:flex-row sm:items-end justify-between gap-4">

<!-- Bộ chuyển đổi cấp độ nhiệm vụ -->

</div>
<!-- Thẻ danh sách 2 nhiệm vụ tương ứng -->
<div class="grid grid-cols-1 md:grid-cols-2 gap-6">
<!-- Thẻ Nhiệm vụ 1: Bình Thường -->

<!-- Thẻ Nhiệm vụ 2: Thử Thách Khó -->

</div>
</section>
<!-- END: DailyQuestsSection -->
</main>
<style>
@font-face{font-family:"Best Swashed";src:url("/static/BestSwashed_PERSONAL_USE_ONLY.otf") format("opentype");font-display:swap}
@font-face{font-family:"Dancing Script";src:url("/static/DancingScript.ttf") format("truetype");font-weight:400 700;font-display:swap}
#gift-credit{font-family:"Best Swashed",Georgia,serif}
#gift-credit .member-credits{font-family:"Dancing Script",cursive;font-size:1rem}
@media(min-width:640px){#gift-credit .member-credits{font-size:1.2rem}}
</style>
<footer id="gift-credit" class="relative z-10 mx-auto max-w-3xl px-5 pt-12 pb-16 text-center text-[#c7eeff]">
<p class="mb-6 text-2xl sm:text-3xl">A gift from Đế chế Xì Trum</p>
<div class="member-credits space-y-3">
<p>Tí Cận - Trần Bảo Hân</p>
<p>Tí Lười - Đàm Bảo Phúc</p>
<p>Tí Quậy - Châu Tuệ Quân</p>
<p>Tí Cô Nương - Phan Gia Bảo</p>
<p>Tí Nữa - Nguyễn Trần Minh Châu</p>
</div></footer>
<!-- END: MainContent -->
<!-- BEGIN: BottomFloatingDock -->
<!-- macOS/iOS Floating Dock thanh thoát cố định góc đáy màn hình -->
<aside aria-label="Thanh điều hướng nổi" class="fixed bottom-6 inset-x-0 z-50 flex justify-center px-4 pointer-events-none">

</aside>
<!-- END: BottomFloatingDock -->
<!-- BEGIN: InteractiveScripts -->
<script data-purpose="simple-interactions">
    // Khởi tạo các thao tác tương tác tối thiểu không phụ thuộc thư viện ngoài
    document.addEventListener('DOMContentLoaded', () => {
      // Phản hồi khi nhấn các nút CTA
      const actionButtons = document.querySelectorAll('button');
      actionButtons.forEach(btn => {
        btn.addEventListener('click', (e) => {
          // Hiệu ứng phản hồi nhẹ
          btn.classList.add('opacity-90');
          setTimeout(() => btn.classList.remove('opacity-90'), 150);
        });
      });
    });
  </script>
<!-- END: InteractiveScripts -->






<div id="snapdom-sandbox" data-snapdom-sandbox="true" aria-hidden="true" style="position: absolute; left: -9999px; top: -9999px; width: 0px; height: 0px; overflow: hidden;"></div>
<style>
body.profile-locked{overflow:hidden!important} #profile-onboarding[hidden],#profile-create-form[hidden],#profile-list-view[hidden],#profile-edit[hidden],#profile-close[hidden]{display:none!important}
</style>
<div id="profile-onboarding" hidden class="fixed inset-0 z-[150] flex items-center justify-center bg-black/85 backdrop-blur-md p-4" role="dialog" aria-modal="true" aria-labelledby="profile-title">
 <section class="w-full max-w-md max-h-[90vh] overflow-y-auto border border-white/15 bg-[#111216] p-6 text-white">
  <div id="profile-list-view"><h2 id="profile-title" class="text-2xl font-bold">Chọn hồ sơ</h2><p class="mt-2 text-sm text-zinc-400">Chọn hồ sơ để mở dữ liệu tập luyện của bạn.</p><div id="profile-list" class="mt-4 space-y-2"></div><button id="profile-new" type="button" class="mt-4 w-full bg-[#0071e3] px-4 py-3 font-bold">Tạo hồ sơ</button><button id="profile-edit" type="button" hidden class="mt-3 w-full border border-white/20 px-4 py-2">Sửa hồ sơ hiện tại</button><button id="profile-close" type="button" hidden class="mt-3 w-full border border-white/20 px-4 py-2">Đóng</button></div>
  <form id="profile-create-form" hidden><h2 class="text-2xl font-bold">Tạo hồ sơ</h2>
   <label class="mt-4 block text-sm" for="profile-name">Tên hồ sơ</label><input id="profile-name" class="mt-2 w-full border border-white/20 bg-black/30 px-3 py-2" maxlength="40" required autocomplete="name">
   <label class="mt-4 block text-sm" for="profile-age">Tuổi</label><input id="profile-age" type="number" min="1" max="120" step="1" required class="mt-2 w-full border border-white/20 bg-black/30 px-3 py-2">
   <label class="mt-4 block text-sm" for="profile-gender">Giới tính</label><select id="profile-gender" class="mt-2 w-full border border-white/20 bg-[#1c1c1e] px-3 py-2" required><option value="">Chọn giới tính</option><option value="male">Nam</option><option value="female">Nữ</option></select>
   <label class="mt-4 block text-sm" for="profile-photo-input">Ảnh đại diện (không bắt buộc)</label><input id="profile-photo-input" type="file" accept="image/png,image/jpeg,image/webp" class="mt-2 w-full text-sm">
   <p class="mt-2 text-xs text-zinc-400">Nếu bỏ qua, hồ sơ dùng logo Smurf Fitness.</p><p id="profile-error" role="alert" class="mt-2 text-sm text-red-300"></p>
   <button type="submit" class="mt-3 w-full bg-[#0071e3] px-4 py-3 font-bold">Tạo hồ sơ</button><button id="profile-back" type="button" class="mt-2 w-full border border-white/20 px-4 py-2">Quay lại</button>
  </form>
 </section>
</div>
<script data-purpose="profile-onboarding">
(() => {
 const registryKey='smurfProfilesV2', activeKey='smurfActiveProfile';
 const modal=document.getElementById('profile-onboarding'), listView=document.getElementById('profile-list-view'), form=document.getElementById('profile-create-form');
 const list=document.getElementById('profile-list'), close=document.getElementById('profile-close'), error=document.getElementById('profile-error');
 const nameInput=document.getElementById('profile-name'), gender=document.getElementById('profile-gender'), photo=document.getElementById('profile-photo-input');
 const age=document.getElementById('profile-age'), editButton=document.getElementById('profile-edit');
 let editingId=null;
 const logo=document.querySelector('header img')?.src || '';
 const read=()=>{try{return JSON.parse(localStorage.getItem(registryKey)||'[]')}catch(_){return []}};
 const key=name=>name.trim().replace(/\s+/g,' ').normalize('NFKC').toLocaleLowerCase('vi');
 const choose=id=>{sessionStorage.setItem(activeKey,id);['smurfLastWorkout','smurfPlanTask','smurfExercise','smurfSessionWarnings'].forEach(k=>sessionStorage.removeItem(k));location.assign('/')};
 const showList=()=>{listView.hidden=false;form.hidden=true;list.replaceChildren();const profiles=read();
  if(!profiles.length){const p=document.createElement('p');p.className='text-sm text-zinc-400';p.textContent='Chưa có hồ sơ. Hãy tạo hồ sơ đầu tiên.';list.append(p)}
  profiles.forEach(p=>{const b=document.createElement('button');b.type='button';b.className='flex w-full items-center gap-3 border border-white/15 p-3 text-left hover:bg-white/10';const img=document.createElement('img');img.src=p.photo||logo;img.alt='';img.className='h-10 w-10 object-cover';const label=document.createElement('span');label.textContent=p.name;b.append(img,label);b.addEventListener('click',()=>choose(p.id));list.append(b)});
 };
 const open=()=>{showList();const hasCurrent=read().some(p=>p.id===sessionStorage.getItem(activeKey));close.hidden=!hasCurrent;editButton.hidden=!hasCurrent;modal.hidden=false;document.body.classList.add('profile-locked')};
 const hide=()=>{modal.hidden=true;document.body.classList.remove('profile-locked')};
 const createProfile=()=>{editingId=null;modal.hidden=false;document.body.classList.add('profile-locked');listView.hidden=true;form.hidden=false;form.reset();form.querySelector('h2').textContent='Tạo hồ sơ';form.querySelector('[type=submit]').textContent='Tạo hồ sơ';error.textContent='';nameInput.focus()};
 document.getElementById('profile-new').addEventListener('click',createProfile);
 const editProfile=()=>{const current=read().find(p=>p.id===sessionStorage.getItem(activeKey));if(!current)return;createProfile();editingId=current.id;nameInput.value=current.name;age.value=current.age||'';gender.value=['male','female'].includes(current.gender)?current.gender:'';form.querySelector('h2').textContent='Sửa hồ sơ';form.querySelector('[type=submit]').textContent='Lưu hồ sơ'};
 editButton.addEventListener('click',editProfile);
 document.getElementById('profile-back').addEventListener('click',showList);close.addEventListener('click',hide);
 document.getElementById('profile-avatar-button').addEventListener('click',open);
 form.addEventListener('submit',async e=>{e.preventDefault();error.textContent='';const name=nameInput.value.trim().replace(/\s+/g,' '),profiles=read();
  if(!name||!gender.value||!Number.isInteger(Number(age.value))||Number(age.value)<1||Number(age.value)>120){error.textContent='Nhập tên, tuổi và chọn giới tính.';return}
  if(profiles.some(p=>p.id!==editingId&&key(p.name)===key(name))){error.textContent='Tên này đã có hồ sơ. Hãy chọn hồ sơ đó hoặc dùng tên khác.';return}
  const file=photo.files[0];let image=profiles.find(p=>p.id===editingId)?.photo||'';if(file){if(!['image/png','image/jpeg','image/webp'].includes(file.type)||file.size>1024*1024){error.textContent='Chọn ảnh PNG, JPG hoặc WebP tối đa 1 MB.';return}
   try{image=await new Promise((resolve,reject)=>{const r=new FileReader();r.onload=()=>resolve(String(r.result));r.onerror=reject;r.readAsDataURL(file)})}catch(_){error.textContent='Không đọc được ảnh.';return}}
  const p={id:editingId||(crypto.randomUUID?crypto.randomUUID():Date.now()+'-'+Math.random()),name,age:Number(age.value),gender:gender.value,photo:image};
  try{localStorage.setItem(registryKey,JSON.stringify(editingId?profiles.map(old=>old.id===editingId?p:old):[...profiles,p]));choose(p.id)}catch(_){error.textContent='Không đủ dung lượng lưu hồ sơ.'}
 });
 const current=read().find(p=>p.id===sessionStorage.getItem(activeKey));
 if(!current){open();return}
 document.getElementById('home-greeting').textContent='Xin chào, '+current.name;
 const avatar=document.getElementById('profile-avatar');avatar.src=current.photo||logo;avatar.classList.remove('hidden');document.getElementById('profile-initials').classList.add('hidden');
})();
</script>

<style>#bmi-modal[hidden]{display:none!important}</style>
<div id="bmi-modal" hidden class="fixed inset-0 z-[110] flex items-center justify-center bg-black/80 backdrop-blur-md p-4" role="dialog" aria-modal="true" aria-labelledby="bmi-title"><form id="bmi-form" class="w-full max-w-md rounded-3xl border border-white/10 bg-[#111216] p-6 text-white shadow-2xl"><h2 id="bmi-title" class="text-2xl font-bold">Cập nhật chỉ số BMI</h2><p class="mt-2 text-sm text-zinc-400">Nhập số đo của bạn. BMI = cân nặng (kg) / chiều cao² (m).</p><label class="mt-5 block text-sm text-zinc-300" for="bmi-height">Chiều cao (cm)</label><input id="bmi-height" type="number" min="80" max="250" step="0.1" required class="mt-2 w-full rounded-xl border border-white/10 bg-white/5 px-4 py-3 text-white"><label class="mt-4 block text-sm text-zinc-300" for="bmi-weight">Cân nặng (kg)</label><input id="bmi-weight" type="number" min="20" max="350" step="0.1" required class="mt-2 w-full rounded-xl border border-white/10 bg-white/5 px-4 py-3 text-white"><p id="bmi-error" class="mt-3 min-h-5 text-sm text-red-400" role="alert"></p><div class="mt-4 flex gap-3"><button id="bmi-cancel" type="button" class="flex-1 rounded-xl border border-white/10 px-4 py-3 text-zinc-300">Đóng</button><button type="submit" class="flex-1 rounded-xl bg-appleNeon px-4 py-3 font-bold text-black">Tính BMI</button></div><p class="mt-4 text-xs text-zinc-500">BMI không thay thế đánh giá của chuyên gia y tế.</p></form></div>
<style data-purpose="home-compact-layout">
@media (min-width: 1024px) and (min-height: 680px) {
  body { min-height: 100vh; height: auto !important; overflow-x: hidden; overflow-y: auto !important; padding-bottom: 2rem !important; }
  #home-main { min-height: calc(100vh - 86px); height: auto !important; padding-top: .65rem !important; padding-bottom: 2rem !important; display: block !important; overflow: visible !important; }
  #home-layout { height: auto !important; flex: none !important; min-height: 0; gap: .8rem !important; align-items: stretch !important; }
  #home-layout > div { min-height: 0; }
  #home-layout .glass-card { padding: .85rem !important; }
  #home-layout .space-y-4 > :not([hidden]) ~ :not([hidden]) { margin-top: .55rem !important; }
  #home-layout .mt-5 { margin-top: .7rem !important; }
  #home-layout .mt-6 { margin-top: .8rem !important; }
  #home-layout .p-6 { padding: .9rem !important; }
  #exercise-list { max-height: none !important; overflow: visible !important; }
  #workout-plan { position: relative; display: block; clear: both; margin-top: 2rem !important; }
  #nhiem-vu, #home-main > aside { display: none !important; }
}
@media (min-width: 1024px) and (max-height: 679px) { #nhiem-vu { display:none !important; } #home-main { padding-top:.75rem !important; } }
</style>
<style data-purpose="workout-history-styles">#workout-history-modal[hidden]{display:none!important}</style>
<div id="workout-history-modal" hidden class="fixed inset-0 z-[110] flex items-center justify-center bg-black/75 backdrop-blur-sm p-4" role="dialog" aria-modal="true" aria-labelledby="workout-history-title">
  <section class="w-full max-w-xl max-h-[85vh] overflow-hidden rounded-3xl border border-white/10 bg-[#111216] text-white shadow-2xl flex flex-col">
    <header class="flex items-center justify-between border-b border-white/10 px-5 py-4"><div><h2 id="workout-history-title" class="text-lg font-bold">Lịch sử tập luyện</h2><p class="text-xs text-zinc-400 mt-1">Các phiên tập đã hoàn thành trên thiết bị này</p></div><button id="workout-history-close" type="button" aria-label="Đóng lịch sử" class="rounded-full border border-white/10 px-3 py-1.5 text-zinc-300 hover:bg-white/10">Đóng</button></header>
    <div id="workout-history-list" class="scrollbar-flow overflow-y-auto p-4 space-y-3" aria-live="polite"></div>
  </section>
</div>
<script data-purpose="workout-history-viewer">
(() => {
 const modal=document.getElementById('workout-history-modal'), list=document.getElementById('workout-history-list');
 const read=()=>{try{const rows=JSON.parse(profileStorage.getItem('smurfWorkoutHistoryV1')||'[]');return Array.isArray(rows)?rows:[];}catch(_){return[];}};
 const render=()=>{const rows=read();if(!rows.length){list.innerHTML='<p class="rounded-2xl border border-white/10 bg-white/[.03] p-5 text-center text-sm text-zinc-400">Chưa có phiên tập nào được lưu.</p>';return;}
   list.innerHTML=rows.map((row,index)=>({row,index})).reverse().map(({row,index})=>{const date=row.completedAt?new Intl.DateTimeFormat('vi-VN',{dateStyle:'medium',timeStyle:'short'}).format(new Date(row.completedAt)):'';return `<article class="rounded-2xl border border-white/10 bg-white/[.04] p-4"><div class="flex items-start justify-between gap-3"><div><h3 class="font-bold">Phiên tập thứ ${index+1}</h3><p class="mt-1 text-sm text-appleBlue">${row.exerciseName||'Bài tập'}</p></div><span class="text-right text-xs text-zinc-500">${date}</span></div><div class="mt-3 flex flex-wrap gap-x-5 gap-y-1 text-sm text-zinc-300"><span>${row.exercise==='plank'?'Thời gian giữ đúng tư thế':'Thời gian tập'}: <b class="text-white">${row.exercise==='plank'?(Number.isFinite(Number(row.verifiedSeconds))?String(Math.floor(Number(row.verifiedSeconds)/60)).padStart(2,'0')+':'+String(Math.floor(Number(row.verifiedSeconds))%60).padStart(2,'0'):'Chưa ghi nhận'):row.duration||'00:00'}</b></span>${row.exercise==='plank'?'':`<span>Số rep hoàn thành: <b class="text-white">${Number(row.reps)||0}</b></span>`}</div></article>`;}).join('');};
 document.getElementById('workout-history-button').addEventListener('click',()=>{render();modal.hidden=false;});
 document.getElementById('workout-history-close').addEventListener('click',()=>modal.hidden=true);
 modal.addEventListener('click',event=>{if(event.target===modal)modal.hidden=true;});
 document.addEventListener('keydown',event=>{if(event.key==='Escape'&&!modal.hidden)modal.hidden=true;});
})();
</script>
<script data-purpose="actual-date">
(() => { const el=document.getElementById('real-date'); if(!el)return; const render=()=>{el.textContent=new Intl.DateTimeFormat('vi-VN',{weekday:'long',day:'numeric',month:'long',year:'numeric'}).format(new Date());};render();setInterval(render,60000); })();
</script>

<script data-purpose="scrollbar-interaction-flow">
(() => {
 const boxes=document.querySelectorAll('.scrollbar-flow');
 boxes.forEach(box=>{let boxTimer;const reveal=()=>{box.classList.add('scrollbar-active');document.documentElement.classList.add('scrollbar-active');clearTimeout(boxTimer);boxTimer=setTimeout(()=>box.classList.remove('scrollbar-active'),1600);};['wheel','touchstart','touchmove','pointerenter','pointermove','keydown','scroll'].forEach(event=>box.addEventListener(event,reveal,{passive:event!=='keydown'}));});
 let pageTimer;const revealPage=()=>{document.documentElement.classList.add('scrollbar-active');clearTimeout(pageTimer);pageTimer=setTimeout(()=>document.documentElement.classList.remove('scrollbar-active'),1600);};['wheel','touchmove','pointermove','keydown','scroll'].forEach(event=>window.addEventListener(event,revealPage,{passive:event!=='keydown'}));
})();
</script>
<script data-purpose="exercise-muscle-preview">
(() => {
 const data={plank:{title:'Plank',tags:['Bụng','Vai','Cơ mông'],image:'/static/muscle-plank.png'},jumping_jack:{title:'Jumping Jack',tags:['Vai','Cơ đùi trước','Cơ đùi trong','Ngực','Cơ mông','Cơ bắp chân'],image:'/static/muscle-jumping-jack.png'},squat:{title:'Squat',tags:['Cơ mông','Cơ đùi trước','Cơ đùi sau','Cơ bắp chân'],image:'/static/muscle-squat.png'},high_knees:{title:'High Knees',tags:['Cơ mông','Cơ đùi trước','Cơ đùi sau','Cơ bắp chân','Lưng','Ngực','Vai'],image:'/static/muscle-high-knees.png'},push_up:{title:'Push up',tags:['Bụng','Ngực','Vai trước','Tay sau'],image:'/static/muscle-map-push-up.jpg'},leg_raise:{title:'Leg raise',tags:['Bụng'],image:'/static/muscle-map-leg-raise.jpg'},stand_side_leg_raises:{title:'Stand Side Leg Raises',tags:['Mông','Bụng'],image:'/static/muscle-map-side-leg-raises.jpg'},single_leg_romanian_deadlift:{title:'Single-Leg Romanian Deadlift',tags:['Mông','Đùi sau','Lưng dưới','Bụng','Bắp chân'],image:'/static/muscle-map-single-leg-rdl.jpg'},skater_squat:{title:'Skater Squat',tags:['Mông','Đùi trước','Đùi sau','Bắp chân'],image:'/static/muscle-map-skater-squat.jpg'},reverse_lunge:{title:'Reverse Lunge',tags:['Mông','Đùi trước','Đùi sau','Bắp chân'],image:'/static/muscle-map-reverse-lunge.jpg'}};
 const panel=document.getElementById('muscle-preview'),title=document.getElementById('muscle-preview-title'),tags=document.getElementById('muscle-preview-tags'),image=document.getElementById('muscle-preview-image'); if(!panel)return;
 const show=(key)=>{const item=data[key];if(!item)return;title.textContent='VÙNG TẬP TRUNG · '+item.title;tags.innerHTML=item.tags.map(tag=>`<span class="rounded-full bg-white/10 px-3 py-1.5 text-xs text-slate-200"><span class="mr-1.5 text-blue-400">●</span>${tag}</span>`).join('');image.src=item.image;image.alt='Các vùng cơ tập trung khi tập '+item.title;panel.classList.remove('hidden');};
 const hide=()=>panel.classList.add('hidden'); document.querySelectorAll('[data-exercise-heading]').forEach(heading=>{const card=heading.closest('.glass-card');if(!card)return;const key=heading.dataset.exerciseHeading;card.addEventListener('mouseenter',()=>show(key));card.addEventListener('mouseleave',hide);card.addEventListener('focusin',()=>show(key));card.addEventListener('focusout',e=>{if(!card.contains(e.relatedTarget))hide();});});
})();
</script>
<script data-purpose="bmi-home">
(() => {
 const key='smurfBmiV1', modal=document.getElementById('bmi-modal'), form=document.getElementById('bmi-form');
 const height=document.getElementById('bmi-height'),weight=document.getElementById('bmi-weight'),error=document.getElementById('bmi-error');
 const value=document.getElementById('bmi-home-value'),edit=document.getElementById('bmi-home-edit');
 const read=()=>{try{const d=JSON.parse(profileStorage.getItem(key)||'null');return d&&Number(d.height)>0&&Number(d.weight)>0?d:null}catch(_){return null}};
 const render=()=>{const d=read();value.textContent=d?(Number(d.weight)/(Number(d.height)/100)**2).toFixed(1):'Chưa nhập';edit.textContent=d?'Cập nhật':'Nhập chỉ số';};
 edit.addEventListener('click',()=>{const d=read();height.value=d?.height||'';weight.value=d?.weight||'';error.textContent='';modal.hidden=false;height.focus()});
 document.getElementById('bmi-cancel').addEventListener('click',()=>modal.hidden=true);
 form.addEventListener('submit',e=>{e.preventDefault();const h=Number(height.value),w=Number(weight.value);error.textContent='';
  if(!Number.isFinite(h)||!Number.isFinite(w)||h<80||h>250||w<20||w>350){error.textContent='Kiểm tra lại chiều cao và cân nặng.';return}
  try{profileStorage.setItem(key,JSON.stringify({height:h,weight:w}));render();modal.hidden=true}catch(_){error.textContent='Chưa lưu được dữ liệu cho hồ sơ hiện tại.'}
 });render();
})();
</script>
<script data-purpose="attendance">
(() => {
 const attendanceKey='smurfAttendanceDatesV1';
 const attendanceCard=[...document.querySelectorAll('.glass-card')].find(x=>x.textContent.includes('Mục Tiêu Tuần Này'));
 if(!attendanceCard)return;
 const streakLabel=document.getElementById('attendance-streak');const weekGrid=attendanceCard.querySelector('.mt-5.grid.grid-cols-7');if(!weekGrid)return;
 const countText=attendanceCard.querySelector('.mt-6.space-y-2 strong');const weekRemain=attendanceCard.querySelector('.mt-6.space-y-2 .text-amber-400');const progress=attendanceCard.querySelector('.h-2.w-full > div');
 const button=document.createElement('button');button.type='button';button.id='attendance-button';button.className='mt-4 w-full rounded-xl bg-appleNeon px-4 py-2.5 text-sm font-bold text-black hover:bg-[#bbf048]';button.textContent='Điểm danh hôm nay';weekGrid.parentElement.insertBefore(button,weekGrid);
 const message=document.createElement('p');message.className='mt-2 min-h-4 text-xs text-zinc-400';button.after(message);
 const iso=(d)=>{const x=new Date(d.getTime()-d.getTimezoneOffset()*60000);return x.toISOString().slice(0,10);};
 const read=()=>{try{const v=JSON.parse(profileStorage.getItem(attendanceKey)||'[]');return Array.isArray(v)?[...new Set(v.filter(x=>/^\d{4}-\d{2}-\d{2}$/.test(x)))].sort():[];}catch(_){return[];}};
 const render=()=>{const dates=read(),today=new Date(),todayKey=iso(today),marked=new Set(dates);let streak=0;const cursor=new Date(today);if(!marked.has(todayKey))cursor.setDate(cursor.getDate()-1);while(marked.has(iso(cursor))){streak++;cursor.setDate(cursor.getDate()-1);}streakLabel.textContent='Chuỗi '+streak+' ngày';
   const monday=new Date(today);monday.setHours(0,0,0,0);monday.setDate(monday.getDate()-(monday.getDay()+6)%7);const names=['T2','T3','T4','T5','T6','T7','CN'];
   [...weekGrid.children].forEach((item,i)=>{const day=new Date(monday);day.setDate(monday.getDate()+i);const key=iso(day),label=item.querySelector('span'),circle=item.querySelector('div');if(label)label.textContent=names[i];if(circle){circle.textContent=marked.has(key)?'✓':(key===todayKey?'·':'');circle.className='w-9 h-9 rounded-full flex items-center justify-center text-xs font-bold '+(marked.has(key)?'bg-emerald-500/20 border border-emerald-500/40 text-emerald-400':key===todayKey?'bg-appleNeon text-black shadow-glow-neon':'bg-zinc-800/80 border border-white/5 text-zinc-500');}});
   const start=new Date(monday);const end=new Date(monday);end.setDate(end.getDate()+6);const weekCount=dates.filter(x=>{const d=new Date(x+'T00:00:00');return d>=start&&d<=end;}).length;if(countText)countText.textContent=weekCount+'/7 ngày ('+Math.round(weekCount/7*100)+'%)';if(weekRemain)weekRemain.textContent='Còn '+(7-weekCount)+' ngày';if(progress)progress.style.width=(weekCount/7*100)+'%';
   const done=marked.has(todayKey);button.disabled=done;button.textContent=done?'Đã điểm danh hôm nay':'Điểm danh hôm nay';button.classList.toggle('opacity-60',done);message.textContent=done?'Hôm nay đã được ghi nhận trên thiết bị này.':'';
 };
 button.addEventListener('click',()=>{const dates=read(),todayKey=iso(new Date());if(!dates.includes(todayKey)){dates.push(todayKey);profileStorage.setItem(attendanceKey,JSON.stringify(dates));}render();});render();
})();
</script>

</body></html>"""
