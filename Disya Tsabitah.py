<!DOCTYPE html>
<html lang="id">
<link rel="stylesheet" href="style1.css">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Selamat Ulang Tahun 🌊</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=Quicksand:wght@400;500;600;700&family=Poppins:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>

<div class="bubbles" id="bubbles"></div>
<div class="sea-life" id="seaLife"></div>
<div class="confetti-layer" id="confettiLayer"></div>

<!-- ================= HERO ================= -->
<header class="hero">
  <div class="hero-content">
    <div class="eyebrow">Mini present from pelosok ic gowa</div>
    <!-- PESAN UTAMA: ganti NAMA_ULTAH sesuai nama yang berulang tahun -->
    <h1>Selamat Ulang Tahun,<br><span>DISYA!!</span> 🌊</h1>
    <p class="sub">May this 17 treats u setenang riak air, sehangat pasir sore hari, dan seindah semua hal yang kau suka. welcome to 17!!! — 28 Juli 2009.</p>
  </div>
  <div class="stars" id="stars"></div>
  <div class="scroll-cue">Gulir ke bawah ↓</div>
  <div class="waves">
    <svg class="wave-back" viewBox="0 0 1600 160" preserveAspectRatio="none"><path d="M0,80 C200,140 400,20 600,80 C800,140 1000,20 1200,80 C1400,140 1500,60 1600,80 L1600,160 L0,160 Z" fill="#0a4f6c"/><path d="M1600,80 C1800,140 2000,20 2200,80 C2400,140 2600,20 2800,80 C3000,140 3100,60 3200,80 L3200,160 L1600,160 Z" fill="#0a4f6c" transform="translate(0,0)"/></svg>
    <svg class="wave-front" viewBox="0 0 1600 120" preserveAspectRatio="none"><path d="M0,60 C180,10 380,100 600,50 C820,0 1020,90 1200,50 C1400,10 1500,70 1600,50 L1600,120 L0,120 Z" fill="#eef8f8" fill-opacity="0.12"/></svg>
  </div>
</header>


<section id="countdown">
  <div class="section-head">
    <div class="eyebrow">pelan pelan ko broh </div>
    <h2>Menuju Ulang Tahun Berikutnya</h2>
    <p>Menghitung mundur hari-hari sampai perayaan berikutnya tiba.</p>
  </div>
  <div class="countdown" id="countdownBoxes">
    <div class="cd-box"><div class="cd-num" id="cdDays">00</div><div class="cd-label">Hari</div></div>
    <div class="cd-box"><div class="cd-num" id="cdHours">00</div><div class="cd-label">Jam</div></div>
    <div class="cd-box"><div class="cd-num" id="cdMin">00</div><div class="cd-label">Menit</div></div>
    <div class="cd-box"><div class="cd-num" id="cdSec">00</div><div class="cd-label">Detik</div></div>
  </div>
  <div class="cd-finished" id="cdFinished">🎉 Hari ini harinya! Selamat Ulang Tahun! 🎉</div>
</section>

<!-- ================= TIUP KI LILINNYA================= -->
<section id="lilin">
  <div class="section-head">
    <div class="eyebrow">Make a fish</div>
    <h2>Tiupki lilinnya ✨</h2>
    <p>Klik satu per satu setiap lilin sampai semuanya padam.</p>
  </div>
  <div class="cake-wrap">
    <div class="cake">
      <div class="candles" id="candles">
        <div class="candle"><div class="smoke"></div></div>
        <div class="candle"><div class="smoke"></div></div>
        <div class="candle"><div class="smoke"></div></div>
      </div>
      <div class="tier tier2"></div>
      <div class="tier tier1"></div>
      <div class="plate"></div>
    </div>
    <div class="cake-msg" id="cakeMsg"></div>
    <div class="cake-hint">tip: klik lilinnya satu-satu 🕯️</div>
  </div>
</section>

<!-- ================= GALERI ================= -->
<section id="galeri">
  <div class="section-head">
    <div class="eyebrow">micro gallery</div>
    <h2>Moments</h2>
    <p>0.001% foto mu yg kudapat, soalnya limit waktuku hehe (klik untuk kasi besar) .</p>
  </div>
  
  <!-- GALERI FOTO -->
  <div class="gallery" id="gallery">
    <div class="frame">
      <img src="https://i.pinimg.com/736x/89/e4/e6/89e4e69f843bc87a88fc8418d0d2c79e.jpg" alt="foto 1">
      <div class="cap">first photoboth ta ndsi</div>
    </div>
    
    <div class="frame">
      <img src="https://i.pinimg.com/736x/7e/a4/b0/7ea4b0556b5c2b360228792b2d7904f3.jpg" alt="foto 2">
      <div class="cap">ambilja di ig mu</div>
    </div>
    
    <!-- FIXED: Penutup tag div disesuaikan -->
    <div class="frame">
      <img src="https://i.pinimg.com/736x/cf/b7/9f/cfb79fdde9427132e5254cabd1ed585a.jpg" alt="foto 3">
      <div class="cap">keren si</div>
    </div>
    
    <!-- FIXED: Ditambahkan karakter '>' setelah "cap" -->
    <div class="frame">
      <img src="https://i.pinimg.com/736x/0a/51/ae/0a51ae278780e4ada0bfafa0a37909b0.jpg" alt="foto 4">
      <div class="cap">mini disya</div>
    </div>
    
    <div class="frame">
      <img src="https://i.pinimg.com/736x/9f/4c/31/9f4c3119c50f3719d9cb0d138c8843f4.jpg" alt="foto 5">
      <div class="cap">ngeKaki yuk</div>
    </div>
    
    <div class="frame">
      <img src="https://i.pinimg.com/736x/b0/45/2b/b0452b87ef0ee8f34cff997f1e2d9f45.jpg" alt="foto 6">
      <div class="cap">sc : @penguasayangtidakberkuasa</div>
    </div>

    <div class="frame">
      <img src="https://i.pinimg.com/736x/b3/53/6e/b3536e04dd126452281d846e8f1fe2e2.jpg" alt="foto 6">
      <div class="cap">bikap</div>
    </div>
  </div>
</section>

<!-- ================= LAGU ================= -->
<section id="lagu">
  <div class="section-head">
    <div class="eyebrow">putar ini sambil scroll</div>
    <h2>this song suit u sih</h2>
    <p>putar ki supaya vibingko.</p>
  </div>
  <div class="player" id="player">
  <audio id="audio" src="Ten2Five - Hanya Untukmu Official Audio Lyric.mp3" loop></audio>
    <button class="play-btn" id="playBtn">▶</button>
    <div class="player-info">
      <div class="song-title">Hanya Untuk Mu</div>
      <div class="song-sub">Ten 2 Five</div>
      <div class="wave-bars"><span></span><span></span><span></span><span></span><span></span><span></span><span></span></div>
    </div>
  </div>
  <audio id="audio" src="" loop></audio>
  <p style="text-align:center; font-size:12px; color:rgba(238,248,248,.5); margin-top:14px;">
    
  </p>
</section>

<!-- ================= FOOTER ================= -->
<footer>
  <div class="sign">happiest 17 for u dis </div>
  <div>stay alive, stay rare, stay you, stay healthy, intinya stay ko deh</div>
</footer>

<!-- lightbox galeri -->
<div class="lightbox" id="lightbox">
  <span class="lightbox-close" id="lightboxClose">&times;</span>
  <img src="" id="lightboxImg" alt="preview">
</div>

<script>
  // ---- bintang berkedip di hero ----
  const starsWrap = document.getElementById('stars');
  for(let i=0;i<40;i++){
    const s = document.createElement('div');
    s.className='star';
    s.style.left = Math.random()*100+'%';
    s.style.top = Math.random()*60+'%';
    s.style.animationDuration = (2+Math.random()*3)+'s';
    s.style.animationDelay = (Math.random()*3)+'s';
    starsWrap.appendChild(s);
  }

  // ---- ubur-ubur & ikan ambient melayang di seluruh halaman ----
  const seaLife = document.getElementById('seaLife');
  const jellyColors = ['#2fe6c9','#ff5fa3','#7c6bff','#ffd27a'];
  for(let i=0;i<6;i++){
    const j = document.createElement('div');
    j.className='jelly';
    j.style.color = jellyColors[i % jellyColors.length];
    j.style.left = (5+Math.random()*90)+'%';
    j.style.animationDuration = (22+Math.random()*16)+'s, 6s';
    j.style.animationDelay = (Math.random()*20)+'s, 0s';
    j.innerHTML = '<svg width="34" height="34" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2C7 2 3 5.6 3 10c0 3 2 5.2 4.6 6.3-.2.6-.6 1-1.1 1.3a.6.6 0 00.3 1.1c1-.1 1.9-.5 2.6-1.1.2.9-.2 1.6-.8 2.1a.6.6 0 00.4 1.1c1.4-.2 2.5-1.2 2.8-2.6.5.1 1 .1 1.5 0 .3 1.4 1.4 2.4 2.8 2.6a.6.6 0 00.4-1.1c-.6-.5-1-1.2-.8-2.1.7.6 1.6 1 2.6 1.1a.6.6 0 00.3-1.1c-.5-.3-.9-.7-1.1-1.3C19 15.2 21 13 21 10c0-4.4-4-8-9-8z"/></svg>';
    seaLife.appendChild(j);
  }
  const fishColors = ['#2fe6c9','#ffd27a','#ff8a65'];
  for(let i=0;i<5;i++){
    const f = document.createElement('div');
    f.className='fishie';
    f.style.color = fishColors[i % fishColors.length];
    f.style.top = (10+Math.random()*75)+'%';
    f.style.animationDuration = (16+Math.random()*14)+'s';
    f.style.animationDelay = (Math.random()*18)+'s';
    f.innerHTML = '<svg width="30" height="18" viewBox="0 0 32 18" fill="currentColor"><path d="M2 9c4-6 14-8 20-4-2 1-2 7 0 8-6 4-16 2-20-4zm20-4l6-3-2 5 2 4-6-3-2-2z"/></svg>';
    seaLife.appendChild(f);
  }

  // ---- gelembung ambient ----
  const bubbleWrap = document.getElementById('bubbles');
  for(let i=0;i<24;i++){
    const b = document.createElement('div');
    b.className='bubble';
    const size = 6 + Math.random()*22;
    b.style.width = size+'px';
    b.style.height = size+'px';
    b.style.left = Math.random()*100+'%';
    b.style.animationDuration = (10+Math.random()*14)+'s';
    b.style.animationDelay = (Math.random()*14)+'s';
    bubbleWrap.appendChild(b);
  }

  // ---- countdown menuju ulang tahun berikutnya ----
  // TANGGAL COUNTDOWN: ganti bulan(0-11) & tanggal sesuai hari ulang tahunnya
  function nextBirthday(){
    const now = new Date();
    const month = 11; // contoh: Desember -> ganti angka 0-11 (0=Jan, 11=Des)
    const day = 25;   // contoh: tanggal 25 -> ganti sesuai kebutuhan
    let target = new Date(now.getFullYear(), month, day, 0,0,0);
    if(target < now) target = new Date(now.getFullYear()+1, month, day, 0,0,0);
    return target;
  }
  const cdTarget = nextBirthday();
  function updateCountdown(){
    const diff = cdTarget - new Date();
    if(diff <= 0) return;
    const d = Math.floor(diff/(1000*60*60*24));
    const h = Math.floor((diff/(1000*60*60))%24);
    const m = Math.floor((diff/(1000*60))%60);
    const s = Math.floor((diff/1000)%60);
    document.getElementById('cdDays').textContent = String(d).padStart(2,'0');
    document.getElementById('cdHours').textContent = String(h).padStart(2,'0');
    document.getElementById('cdMin').textContent = String(m).padStart(2,'0');
    document.getElementById('cdSec').textContent = String(s).padStart(2,'0');
  }
  updateCountdown();
  setInterval(updateCountdown, 1000);

  // ---- confetti burst ----
  const confettiLayer = document.getElementById('confettiLayer');
  const confettiColors = ['#2fe6c9','#ff5fa3','#7c6bff','#ffd27a','#ff8a65'];
  function burstConfetti(){
    confettiLayer.classList.add('on');
    for(let i=0;i<80;i++){
      const p = document.createElement('div');
      p.className='confetti-piece';
      p.style.left = Math.random()*100+'%';
      p.style.background = confettiColors[Math.floor(Math.random()*confettiColors.length)];
      p.style.animationDuration = (2.2+Math.random()*1.8)+'s';
      p.style.animationDelay = (Math.random()*0.6)+'s';
      p.style.borderRadius = Math.random()>.5 ? '50%' : '2px';
      confettiLayer.appendChild(p);
      setTimeout(()=> p.remove(), 4500);
    }
    setTimeout(()=> confettiLayer.classList.remove('on'), 4500);
  }

  // ---- tiup lilin ----
  const candles = document.querySelectorAll('.candle');
  const cakeMsg = document.getElementById('cakeMsg');
  const wishes = ["Semoga semua keinginanmu terkabul ✨","Semoga sehat & bahagia selalu 💫","Semoga rezekimu lancar terus 🌟"];
  candles.forEach((c,i)=>{
    c.addEventListener('click', ()=>{
      if(c.classList.contains('blown')) return;
      c.classList.add('blown');
      cakeMsg.textContent = wishes[i % wishes.length];
      const allBlown = [...candles].every(x=>x.classList.contains('blown'));
      if(allBlown){
        setTimeout(()=>{
          cakeMsg.textContent = "Semua permohonanmu terkirim ke langit 🌙✨";
          burstConfetti();
        }, 700);
      }
    });
  });

  // ---- galeri lightbox ----
  const lightbox = document.getElementById('lightbox');
  const lightboxImg = document.getElementById('lightboxImg');
  document.querySelectorAll('.frame img').forEach(img=>{
    img.addEventListener('click', ()=>{
      lightboxImg.src = img.src;
      lightbox.classList.add('open');
    });
  });
  document.getElementById('lightboxClose').addEventListener('click', ()=> lightbox.classList.remove('open'));
  lightbox.addEventListener('click', (e)=>{ if(e.target===lightbox) lightbox.classList.remove('open'); });

  // ---- pemutar lagu ----
  const audio = document.getElementById('audio');
  const playBtn = document.getElementById('playBtn');
  const playerBox = document.getElementById('player');
  playBtn.addEventListener('click', ()=>{
    if(!audio.src){
      cakeMsgFallback();
      return;
    }
    if(audio.paused){
      audio.play();
      playBtn.textContent='❚❚';
      playerBox.classList.add('playing');
    } else {
      audio.pause();
      playBtn.textContent='▶';
      playerBox.classList.remove('playing');
    }
  });
  function cakeMsgFallback(){
    playBtn.textContent='🎵';
    setTimeout(()=> playBtn.textContent='▶', 900);
  }

</script>

</body>
</html>