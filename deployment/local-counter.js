// Immediate display counters. Thresholds match the Python exercise counters.
window.SmurfCounter = class {
  constructor(exercise) { this.exercise=exercise; this.reps=0; this.seconds=0; this.state='initial'; this.flags={}; this.last=null; }
  update(points, width, height, time) {
    const p=i=>points[i] && points[i][3]>=.5 ? [Math.floor(points[i][0]*width),Math.floor(points[i][1]*height)] : null;
    const angle=(a,b,c)=>{
      if(!a||!b||!c)return null;
      const u=[a[0]-b[0],a[1]-b[1]],v=[c[0]-b[0],c[1]-b[1]];
      const d=Math.hypot(...u)*Math.hypot(...v);
      return d ? Math.acos(Math.max(-1,Math.min(1,(u[0]*v[0]+u[1]*v[1])/d)))*180/Math.PI : null;
    };
    const joint=(a,b,c)=>angle(p(a),p(b),p(c));
    const avg=(...v)=>{v=v.filter(x=>x!==null);return v.length?v.reduce((a,b)=>a+b,0)/v.length:null;};
    const mid=(a,b)=>{a=p(a);b=p(b);return a&&b?[(a[0]+b[0])/2,(a[1]+b[1])/2]:null;};
    const align=()=>angle(mid(11,12),mid(23,24),mid(27,28));
    const dist=(a,b)=>a&&b?Math.hypot(a[0]-b[0],a[1]-b[1]):null;
    const cycle=(value,low,high)=>{if(value===null)return;if(this.state==='initial'&&value<=low)this.state='down';
      else if(this.state==='down'&&value>=high){this.reps++;this.state='initial';}};
    const knee=()=>avg(joint(23,25,27),joint(24,26,28));
    switch(this.exercise) {
      case 'squat': {
        const a=knee(); if(a===null)break;
        if(this.state==='initial'&&a<120)this.state='descending';
        else if(this.state==='descending'){if(a<=100)this.state='down';else if(a>=155)this.state='initial';}
        else if(this.state==='down'&&a>105)this.state='ascending';
        else if(this.state==='ascending'){if(a>=155){this.reps++;this.state='initial';}else if(a<=100)this.state='down';}
        break;
      }
      case 'reverse_lunge': cycle(knee(),110,155);break;
      case 'skater_squat': cycle(knee(),105,155);break;
      case 'leg_raise': cycle(avg(joint(11,23,25),joint(12,24,26)),110,155);break;
      case 'single_leg_romanian_deadlift': cycle(align(),135,160);break;
      case 'push_up': if(align()!==null)cycle(avg(joint(11,13,15),joint(12,14,16)),100,150);break;
      case 'plank': {
        const a=align(), holding=a!==null&&a>=155;
        if(holding&&this.state==='holding'&&this.last!==null){const dt=(time-this.last)/1000;if(dt>=0&&dt<=.5)this.seconds+=dt;}
        this.state=holding?'holding':'initial';this.last=time;break;
      }
      case 'high_knees': {
        for(const [hip,knee,key] of [[23,25,'l'],[24,26,'r']]){const h=p(hip),k=p(knee);if(!h||!k)continue;
          const up=k[1]<h[1]-.04;if(up&&!this.flags[key])this.reps++;this.flags[key]=up;}
        break;
      }
      case 'stand_side_leg_raises':
      case 'standing_side_leg_raises': {
        const hip=dist(p(23),p(24));if(!hip)break;
        for(const [h,a,key] of [[23,27,'l'],[24,28,'r']]){const x=p(h),y=p(a);if(!x||!y)continue;
          const ratio=Math.abs(y[0]-x[0])/hip;if(this.flags[key]&&ratio<=.35){this.reps++;this.flags[key]=false;}else if(ratio>=.8)this.flags[key]=true;}
        break;
      }
      case 'jumping_jack': {
        const ls=p(11),rs=p(12),lw=p(15),rw=p(16),ank=dist(p(27),p(28)),hip=dist(p(23),p(24));
        if(!ls||!rs||!lw||!rw||!hip||ank===null){this.flags.open=0;this.flags.closed=0;break;}
        const up=lw[1]<ls[1]&&rw[1]<rs[1],ratio=ank/hip;
        this.flags.open=up&&ratio>=1.5?(this.flags.open||0)+1:0;
        this.flags.closed=!up&&ratio<=1.15?(this.flags.closed||0)+1:0;
        if(this.state==='initial'&&this.flags.open>=2){this.state='down';this.flags.closed=0;}
        else if(this.state==='down'&&this.flags.closed>=2){this.reps++;this.state='initial';this.flags.open=0;}
        break;
      }
    }
    return this;
  }
};
