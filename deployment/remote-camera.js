// Browser camera for the GitHub Pages build. The local application remains unchanged.
(() => {
  const config = window.SMURF_DEPLOY || {};
  const base = (config.backend || '').replace(/\/$/, '');
  const nativeFetch = window.fetch.bind(window);
  const workerUrl = new URL('frame-worker.js', document.currentScript.src).href;
  const poseWorkerUrl = new URL('pose-worker.js', document.currentScript.src).href;
  const modelUrl = new URL('models/pose_landmarker_lite.task', document.currentScript.src).href;
  let cameraActive = false;
  let cachedStatus = null, cachedMode = null;
  let beforeControl = async () => {}, afterControl = () => {};
  let controlResult = () => {}, decorateStatus = s => s;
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
      if (cameraActive && cachedStatus &&
          ((input === '/api/state' && cachedMode === 'workout') ||
           (input === '/api/competition/state' && cachedMode === 'competition'))) {
        return Promise.resolve(new Response(JSON.stringify(decorateStatus({...cachedStatus})), {headers:{'Content-Type':'application/json'}}));
      }
      if (!base) return Promise.reject(Error('Chưa cấu hình địa chỉ máy chủ camera.'));
      const control = /^\/api\/(session\/(start|pause|resume|stop)|competition\/(start|stop))$/.test(input);
      const response = viewReady.then(async () => {
        if (control) await beforeControl(input);
        try {
          const r=await nativeFetch(apiUrl(input), options);
          if (control && r.ok) controlResult(input, options);
          return r;
        }
        finally { if (control) afterControl(); }
      });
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
    canvas.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;object-fit:contain;display:block;pointer-events:none';
    const context = canvas.getContext('2d');
    const overlay = document.createElement('div');
    overlay.style.cssText = 'position:absolute;inset:0;z-index:25;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;padding:16px;text-align:center;background:rgba(0,0,0,.8);color:white';
    const notice = document.createElement('p');
    notice.textContent = base
      ? 'Camera ưu tiên nhận diện trên thiết bị và gửi tọa độ khớp để đồng bộ. Nếu không tương thích, ảnh sẽ được gửi đến máy chủ.'
      : 'Chưa cấu hình máy chủ camera cho bản trực tuyến.';
    const button = document.createElement('button');
    button.type = 'button';
    button.textContent = 'Bật camera';
    button.style.cssText = 'background:#00d2ff;color:#000;padding:10px 18px;font-weight:700';
    button.disabled = !base;
    const startButton = mode === 'workout' ? document.getElementById('start-workout-button') : null;
    if (startButton) startButton.disabled = true;
    overlay.append(notice, button);
    const video = document.createElement('video');
    video.autoplay = true;
    video.playsInline = true;
    video.muted = true;
    video.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;object-fit:contain;transform:scaleX(-1);background:#000';
    let stageObserver;
    if (mode === 'competition') {
      const stage=document.createElement('div');
      stage.style.cssText='position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);overflow:hidden';
      const divider=document.createElement('div');
      divider.setAttribute('aria-hidden','true');
      divider.style.cssText='position:absolute;left:50%;top:0;bottom:0;width:3px;transform:translateX(-50%);background:linear-gradient(#00d2ff,#fff,#a3e635);pointer-events:none;z-index:2';
      stage.append(video,canvas,divider);
      host.replaceChildren(stage,overlay);
      const resizeStage=()=>{
        const ratio=(video.videoWidth||640)/(video.videoHeight||480);
        const w=Math.min(host.clientWidth,host.clientHeight*ratio);
        stage.style.width=w+'px'; stage.style.height=(w/ratio)+'px';
      };
      stageObserver=new ResizeObserver(resizeStage);
      stageObserver.observe(host);
      video.addEventListener('loadedmetadata',resizeStage);
      resizeStage();
    } else host.replaceChildren(video, canvas, overlay);
    const capture = document.createElement('canvas');
    const captureContext = capture.getContext('2d');
    let stream, running = false, poses = [], timer = 0, worker, controller;
    let poseWorker, frameHandle, syncTimer, syncing = false, lastVideoTime = -1;
    let pending = [], sequence = 0, blocked = false, lastSample = -Infinity, inFlight = Promise.resolve();
    const streamId = crypto.randomUUID();
    let localCounters=[], counting=false, localReady=false, matchEnd=Infinity;
    controlResult = (action, options) => {
      if (action.endsWith('/start')) {
        let exercise=sessionStorage.getItem('smurfExercise')||'squat';
        try { if(options?.body) exercise=JSON.parse(options.body).exercise||exercise; } catch (_) {}
        localCounters=Array.from({length:mode==='competition'?2:1},()=>new window.SmurfCounter(exercise));
        matchEnd=mode==='competition'?performance.now()+30000:Infinity;
        counting=true;
      } else if(action.endsWith('/pause') || action.endsWith('/stop')) counting=false;
      else if(action.endsWith('/resume')) { counting=true; localCounters.forEach(c=>{c.last=null;}); }
    };
    decorateStatus = s => {
      if (!localReady || !counting || !localCounters.length) return s;
      if(mode==='competition') { if(s.active) s.players=localCounters.map(c=>c.reps); }
      else { const c=localCounters[0]; s.reps=s.rep_count=s.count=c.reps; s.verified_seconds=c.seconds; }
      return s;
    };
    const updateLocal = (data, time) => {
      if (!counting || time>matchEnd) return;
      localCounters.forEach((c,i)=>c.update(data.poses[i]||[],Math.floor(data.width/(mode==='competition'?2:1)),data.height,time));
      if(mode==='competition') localCounters.forEach((c,i)=>{const el=document.getElementById('score-'+(i+1));if(el)el.textContent=c.reps;});
      else {
        const el=document.getElementById('workout-reps'), c=localCounters[0];
        if(el) {const s=Math.floor(c.seconds);el.textContent=c.exercise==='plank'?String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0'):c.reps;}
      }
    };
    beforeControl = async action => {
      blocked=true; clearTimeout(syncTimer); syncTimer=0;
      await inFlight;
      if (!action.endsWith('/start')) {
        while (pending.length) {
          const first=pending[0].seq;
          await sync(true);
          if (pending.length && pending[0].seq===first) break;
        }
      }
      pending=[];
    };
    afterControl = () => { blocked=false; cachedStatus=null; };
    const sync = async (force=false) => {
      syncTimer=0;
      if (!running || !pending.length || syncing || (blocked && !force)) return;
      syncing = true;
      const batch = pending.slice(0,60);
      inFlight = (async () => {
      try {
        const response = await window.fetch('/api/landmarks-batch?mode='+mode, {
          method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({stream_id:streamId, frames:batch}),
          signal:controller.signal
        });
        if (!response.ok) throw Error('Không đồng bộ được tư thế.');
        const result=await response.json();
        pending=pending.filter(frame=>frame.seq > batch[batch.length-1].seq);
        cachedStatus=result.status; cachedMode=mode; cameraActive=true;
        if (startButton) startButton.disabled=false;
      } catch (_) { cameraActive=false; if (startButton) startButton.disabled=true; }
      finally { syncing=false; if(running && !blocked) syncTimer=setTimeout(()=>sync(),100); }
      })();
      return inFlight;
    };
    const schedulePose = () => {
      if (!running) return;
      frameHandle=requestAnimationFrame(async () => {
        if (!running) return;
        if (video.readyState < 2 || video.currentTime === lastVideoTime) { schedulePose(); return; }
        lastVideoTime=video.currentTime;
        try {
          const bitmap=await createImageBitmap(video);
          if (!running || !poseWorker) { bitmap.close(); return; }
          poseWorker.postMessage({type:'frame',bitmap},[bitmap]);
        } catch (_) { useRemote(); }
      });
    };
    const useRemote = () => {
      localReady=false; cachedStatus=null;
      if (poseWorker) { poseWorker.terminate(); poseWorker=null; }
      if (!running) return;
      if (typeof OffscreenCanvas !== 'undefined' && typeof createImageBitmap === 'function') {
        try { worker=new Worker(workerUrl); } catch (_) { worker=null; }
      }
      send();
    };
    const startLocal = () => {
      if (typeof Worker === 'undefined' || typeof OffscreenCanvas === 'undefined' || typeof createImageBitmap !== 'function') { useRemote(); return; }
      try {
        poseWorker=new Worker(poseWorkerUrl);
        const initTimeout=setTimeout(useRemote,20000);
        poseWorker.onerror=() => { clearTimeout(initTimeout); useRemote(); };
        poseWorker.onmessage=({data}) => {
          if (!running) return;
          if (data.type==='error') { clearTimeout(initTimeout); useRemote(); return; }
          if (data.type==='ready') { clearTimeout(initTimeout); localReady=true; overlay.style.display='none'; schedulePose(); return; }
          if (data.type==='pose') {
            poses=data.poses.map(points=>points.map(([x,y,z,v])=>[x,y,v]));
            draw();
            const capturedAt=performance.now();
            if (!blocked && capturedAt-lastSample >= 80) {
              lastSample=capturedAt;
              updateLocal(data,capturedAt);
              pending.push({seq:++sequence,time_ms:capturedAt,poses:data.poses,width:data.width,height:data.height});
              // Bound memory during prolonged disconnection.
              if (pending.length > 600) pending.shift();
            }
            if (!syncing && !syncTimer) sync();
            schedulePose();
          }
        };
        poseWorker.postMessage({type:'init',mode,model:modelUrl});
      } catch (_) { useRemote(); }
    };
    const encode = async () => {
      const width = 480, height = Math.max(1, Math.round(width * video.videoHeight / video.videoWidth));
      if (worker) {
        const bitmap = await createImageBitmap(video);
        return new Promise((resolve, reject) => {
          worker.onmessage = ({data}) => data.error ? reject(Error(data.error)) : resolve(data.blob);
          worker.onerror = error => { worker.terminate(); worker=null; reject(error); };
          worker.postMessage({bitmap, width, height}, [bitmap]);
        });
      }
      capture.width=width; capture.height=height;
      captureContext.setTransform(-1,0,0,1,width,0);
      captureContext.drawImage(video,0,0,width,height);
      return new Promise(resolve=>capture.toBlob(resolve,'image/jpeg',.65));
    };
    const edges = [[11,12],[11,13],[13,15],[12,14],[14,16],[11,23],[12,24],[23,24],[23,25],[25,27],[24,26],[26,28],[27,31],[28,32]];
    const draw = () => {
      if (!running) return;
      if (video.readyState >= 2) {
        const w = canvas.width, h = canvas.height;
        context.clearRect(0,0,w,h);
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
    };
    const send = async () => {
      if (!running) return;
      try {
        const blob=await encode();
        if (!blob || !running) return;
        controller = new AbortController();
        const timeout = setTimeout(()=>controller.abort(), 12000);
        let response;
        try {
          response=await window.fetch('/api/frame?mode='+mode,{method:'POST',body:blob,signal:controller.signal});
        } finally { clearTimeout(timeout); }
        if (!response.ok) throw Error('Máy chủ chưa sẵn sàng ('+response.status+').');
        poses=(await response.json()).poses||[];
        if (!running) return;
        draw();
        cameraActive=true;
        overlay.style.display='none';
        if (startButton) startButton.disabled=false;
      } catch (error) {
        cameraActive=false;
        if (startButton) startButton.disabled=true;
        overlay.style.display='flex';notice.textContent='Không kết nối được máy chủ camera. Đang thử lại.';
      }
      // One request at a time. Sample the current video after each response.
      if (running) timer=setTimeout(send,250);
    };
    const stop = () => {
      running=false;cameraActive=false;clearTimeout(timer);
      if(stageObserver)stageObserver.disconnect();
      cachedStatus=null; cachedMode=null;
      cancelAnimationFrame(frameHandle); clearTimeout(syncTimer);
      if(poseWorker){poseWorker.terminate();poseWorker=null;}
      if(controller)controller.abort();
      if(worker){worker.terminate();worker=null;}
      if (startButton) startButton.disabled=true;
      if(stream)stream.getTracks().forEach(track=>track.stop());
      video.srcObject=null;
    };
    connections.add(stop);
    button.addEventListener('click',async () => {
      button.disabled=true;
      try {
        stream=await navigator.mediaDevices.getUserMedia({video:{width:{ideal:640},height:{ideal:480},frameRate:{ideal:30}},audio:false});
        video.srcObject=stream;await video.play();
        const ratio=(video.videoHeight||480)/(video.videoWidth||640);
        canvas.width=capture.width=640;canvas.height=capture.height=Math.min(720,Math.round(640*ratio));
        controller=new AbortController();
        running=true;overlay.style.display='none';startLocal();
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
