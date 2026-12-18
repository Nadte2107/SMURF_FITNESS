// Browser camera for the GitHub Pages build. The local application remains unchanged.
(() => {
  const config = window.SMURF_DEPLOY || {};
  const base = (config.backend || '').replace(/\/$/, '');
  const nativeFetch = window.fetch.bind(window);
  let cameraActive = false;
  let viewReady = Promise.resolve();
  const sidKey = 'smurfRemoteSession';
  let sid = sessionStorage.getItem(sidKey);
  if (!sid) {
    sid = crypto.randomUUID();
    sessionStorage.setItem(sidKey, sid);
  }
  const apiUrl = path => {
    const url = new URL(base + path);
    url.searchParams.set('sid', sid);
    return url;
  };
  window.fetch = (input, options) => {
    if (typeof input === 'string' && input.startsWith('/api/')) {
      if (!base) return Promise.reject(Error('Chưa cấu hình địa chỉ máy chủ camera.'));
      const response = viewReady.then(() => nativeFetch(apiUrl(input), options));
      if (input === '/api/state' || input === '/api/competition/state') {
        return response.then(async r => {
          if (!r.ok || cameraActive) return r;
          const data = await r.json();
          data.camera='stopped'; data.fps=0;
          return new Response(JSON.stringify(data), {status:r.status,headers:{'Content-Type':'application/json'}});
        });
      }
      return response;
    }
    return nativeFetch(input, options);
  };

  const connections = new Set();
  const mount = (host, mode) => {
    if (!host) return;
    if (base) viewReady = nativeFetch(apiUrl('/api/view?mode='+mode), {method:'POST'})
      .then(r => { if (!r.ok) throw Error('Không mở được phiên.'); });
    // A failed initialization is retried on the next page load.
    viewReady.catch(() => {});
    if (mode !== 'competition') host.style.position = 'relative';
    const canvas = document.createElement('canvas');
    canvas.style.cssText = 'width:100%;height:100%;object-fit:contain;display:block;background:#000';
    const context = canvas.getContext('2d');
    const overlay = document.createElement('div');
    overlay.style.cssText = 'position:absolute;inset:0;z-index:25;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;padding:16px;text-align:center;background:rgba(0,0,0,.8);color:white';
    const notice = document.createElement('p');
    notice.textContent = base
      ? 'Khi bật camera, hình ảnh được gửi đến máy chủ để nhận diện động tác trong phiên tập.'
      : 'Chưa cấu hình máy chủ camera cho bản trực tuyến.';
    const button = document.createElement('button');
    button.type = 'button';
    button.textContent = 'Bật camera';
    button.style.cssText = 'background:#00d2ff;color:#000;padding:10px 18px;font-weight:700';
    button.disabled = !base;
    const startButton = mode === 'workout' ? document.getElementById('start-workout-button') : null;
    if (startButton) startButton.disabled = true;
    overlay.append(notice, button);
    host.replaceChildren(canvas, overlay);
    const video = document.createElement('video');
    video.autoplay = true;
    video.playsInline = true;
    video.muted = true;
    const capture = document.createElement('canvas');
    const captureContext = capture.getContext('2d');
    let stream, running = false, poses = [], animation = 0, timer = 0;
    const edges = [[11,12],[11,13],[13,15],[12,14],[14,16],[11,23],[12,24],[23,24],[23,25],[25,27],[24,26],[26,28],[27,31],[28,32]];
    const draw = () => {
      if (!running) return;
      if (video.readyState >= 2) {
        const w = canvas.width, h = canvas.height;
        context.save(); context.translate(w,0); context.scale(-1,1);
        context.drawImage(video,0,0,w,h); context.restore();
        poses.forEach((points,index) => {
          const part = mode === 'competition' ? w/2 : w;
          const offset = mode === 'competition' ? index*part : 0;
          context.strokeStyle='#00d2ff';context.fillStyle='#a3e635';context.lineWidth=2;
          edges.forEach(([a,b]) => {
            if (!points[a] || !points[b] || points[a][2]<.5 || points[b][2]<.5) return;
            context.beginPath();context.moveTo(offset+points[a][0]*part,points[a][1]*h);
            context.lineTo(offset+points[b][0]*part,points[b][1]*h);context.stroke();
          });
          points.forEach(([x,y,v]) => {if(v<.5)return;context.beginPath();context.arc(offset+x*part,y*h,3,0,Math.PI*2);context.fill()});
        });
      }
      animation=requestAnimationFrame(draw);
    };
    const send = async () => {
      if (!running) return;
      try {
        captureContext.save();captureContext.translate(capture.width,0);captureContext.scale(-1,1);
        captureContext.drawImage(video,0,0,capture.width,capture.height);captureContext.restore();
        const blob=await new Promise(resolve=>capture.toBlob(resolve,'image/jpeg',.72));
        if (!blob || !running) return;
        const response=await window.fetch('/api/frame?mode='+mode,{method:'POST',body:blob});
        if (!response.ok) throw Error('Máy chủ chưa sẵn sàng ('+response.status+').');
        poses=(await response.json()).poses||[];
        cameraActive=true;
        overlay.style.display='none';
        if (startButton) startButton.disabled=false;
      } catch (error) {
        cameraActive=false;
        if (startButton) startButton.disabled=true;
        overlay.style.display='flex';notice.textContent='Không kết nối được máy chủ camera. Đang thử lại.';
      }
      if (running) timer=setTimeout(send,200);
    };
    const stop = () => {
      running=false;cameraActive=false;cancelAnimationFrame(animation);clearTimeout(timer);
      if (startButton) startButton.disabled=true;
      if(stream)stream.getTracks().forEach(track=>track.stop());
      video.srcObject=null;
    };
    connections.add(stop);
    button.addEventListener('click',async () => {
      button.disabled=true;
      try {
        stream=await navigator.mediaDevices.getUserMedia({video:{width:{ideal:640},height:{ideal:480}},audio:false});
        video.srcObject=stream;await video.play();
        const ratio=(video.videoHeight||480)/(video.videoWidth||640);
        canvas.width=capture.width=640;canvas.height=capture.height=Math.min(720,Math.round(640*ratio));
        running=true;overlay.style.display='none';draw();send();
      } catch (_) {
        stop();notice.textContent='Không mở được camera. Hãy kiểm tra quyền camera của trình duyệt.';
        button.disabled=false;
      }
    });
  };
  window.smurfRemoteCamera={mount};
  window.addEventListener('pagehide',()=>connections.forEach(stop=>stop()));
  document.addEventListener('DOMContentLoaded',()=>{
    const feed=document.getElementById('competition-feed');
    if(feed) {
      const host=document.createElement('div');
      host.style.cssText='position:absolute;inset:0';
      feed.replaceWith(host);
      mount(host,'competition');
    }
  });
})();
