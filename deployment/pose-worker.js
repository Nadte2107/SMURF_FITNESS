// Classic worker: the MediaPipe WASM loader uses importScripts.
const CDN = 'https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@0.10.21';
let detectors = [], canvases = [], lastTime = 0;
self.onmessage = async ({data}) => {
  if (data.type === 'init') {
    try {
      const {FilesetResolver, PoseLandmarker} = await import(CDN + '/vision_bundle.mjs');
      const files = await FilesetResolver.forVisionTasks(CDN + '/wasm');
      const count = data.mode === 'competition' ? 2 : 1;
      for (let i=0; i<count; i++) {
        const options = {baseOptions:{modelAssetPath:data.model}, runningMode:'VIDEO', numPoses:1};
        detectors.push(await PoseLandmarker.createFromOptions(files, options));
        canvases.push(new OffscreenCanvas(1,1));
      }
      self.postMessage({type:'ready'});
    } catch (error) { self.postMessage({type:'error', message:String(error)}); }
    return;
  }
  if (data.type !== 'frame') return;
  const {bitmap} = data;
  try {
    const poses = [];
    const width = bitmap.width, height = bitmap.height;
    const time = Math.max(performance.now(), lastTime + 1);
    lastTime = time;
    for (let i=0; i<detectors.length; i++) {
      const canvas = canvases[i], count = detectors.length;
      const w = Math.floor(width / count);
      if (canvas.width !== w || canvas.height !== height) { canvas.width=w; canvas.height=height; }
      const ctx = canvas.getContext('2d');
      ctx.setTransform(-1,0,0,1,w,0);
      // Mirrored image, ordered from the displayed left to right.
      ctx.drawImage(bitmap, width-(i+1)*w,0,w,height,0,0,w,height);
      const result = detectors[i].detectForVideo(canvas, time);
      poses.push((result.landmarks[0] || []).map(p => [p.x,p.y,p.z,p.visibility ?? 1]));
    }
    self.postMessage({type:'pose', poses, width, height});
  } catch (error) { self.postMessage({type:'error', message:String(error)}); }
  finally { bitmap.close(); }
};
