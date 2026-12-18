from __future__ import annotations


def with_profile_storage(html: str) -> str:
    script = r"""<script data-purpose="profile-storage">
(() => {
 const registryKey='smurfProfilesV2', activeKey='smurfActiveProfile', prefix='smurfDataV2:';
 let profiles=[];
 try { profiles=JSON.parse(localStorage.getItem(registryKey)||'[]'); if(!Array.isArray(profiles))profiles=[]; } catch(_) {}
 if(!profiles.length){
   try {
     const legacy=JSON.parse(localStorage.getItem('smurfProfileV1')||'null');
     if(legacy?.name){
       const id='legacy-'+Date.now(); const profile={...legacy,id,gender:['male','female'].includes(legacy.gender)?legacy.gender:'unspecified'};
       profiles=[profile]; localStorage.setItem(registryKey,JSON.stringify(profiles));
       const keys=Array.from({length:localStorage.length},(_,i)=>localStorage.key(i)).filter(k=>k&&k.startsWith('smurf')&&!['smurfProfileV1',registryKey].includes(k)&&!k.startsWith(prefix));
       keys.forEach(k=>{localStorage.setItem(prefix+id+':'+k,localStorage.getItem(k));localStorage.removeItem(k)});
       localStorage.removeItem('smurfProfileV1');
     }
   } catch(_) {}
 }
 const id=sessionStorage.getItem(activeKey);
 const profile=profiles.find(p=>p.id===id);
 if(id&&!profile)sessionStorage.removeItem(activeKey);
 window.profileStorage={
   getItem(key){if(key==='smurfProfileV1')return profile?JSON.stringify(profile):null;return profile?localStorage.getItem(prefix+id+':'+key):null},
   setItem(key,value){if(!profile)throw Error('Chưa chọn hồ sơ');localStorage.setItem(prefix+id+':'+key,String(value))},
   removeItem(key){if(profile)localStorage.removeItem(prefix+id+':'+key)}
 };
 if(!profile&&location.pathname!=='/')location.replace('/');
})();
</script>"""
    return html.replace("</head>", script + "</head>", 1)
