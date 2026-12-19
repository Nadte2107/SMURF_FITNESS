const assert=require('node:assert/strict');
global.window=global;
require('../deployment/local-counter.js');
function squat(angle) {
  const p=Array.from({length:33},()=>[.5,.5,0,1]), t=angle*Math.PI/180;
  for(const [h,k,a,x] of [[23,25,27,220],[24,26,28,420]]) {
    p[h]=[x/640,140/480,0,1];p[k]=[x/640,240/480,0,1];
    p[a]=[(x+100*Math.sin(t))/640,(240-100*Math.cos(t))/480,0,1];
  }
  return p;
}
const c=new SmurfCounter('squat');
[170,...Array(5).fill([115,90,110,165]).flat()].forEach((a,i)=>c.update(squat(a),640,480,i*100));
assert.equal(c.reps,5);
const p=Array.from({length:33},()=>[.5,.5,0,1]);
for(const [indices,x] of [[[11,12],.2],[[23,24],.5],[[27,28],.8]])for(const i of indices)p[i]=[x,.5,0,1];
const plank=new SmurfCounter('plank');
for(let i=0;i<=20;i++)plank.update(p,640,480,i*100);
assert.ok(Math.abs(plank.seconds-2)<1e-6);
