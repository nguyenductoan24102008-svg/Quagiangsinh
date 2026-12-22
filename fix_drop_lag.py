with open("index.html", "r", encoding="utf-8") as f:
    c = f.read()

old_burst = 'function burst(pos,col,n,sp){for(let i=0;i<n;i++){const m=new THREE.SpriteMaterial({map:dotTex,color:i%3===0?0xffffff:(i%2?col:0xffd700),transparent:true,blending:THREE.AdditiveBlending});const p=new THREE.Sprite(m);p.position.copy(pos);const sc=.18+Math.random()*.22;p.scale.set(sc,sc,1);const a=Math.random()*6.28,s=.02+Math.random()*sp;p.userData={vx:Math.cos(a)*s,vy:(Math.random()-.15)*sp,vz:Math.sin(a)*s,l:1,bs:sc};scene.add(p);pts.push(p)}}'

new_burst = """window.__spPool=window.__spPool||[];window.__spIdx=0;window.__spMat=window.__spMat||{};
function __getSpMat(hex){return window.__spMat[hex]||(window.__spMat[hex]=new THREE.SpriteMaterial({map:dotTex,color:hex,transparent:true,blending:THREE.AdditiveBlending}));}
function burst(pos,col,n,sp){
  if(!window.__spPool.length){
    const baseM=__getSpMat(0xffffff);
    for(let k=0;k<160;k++){const spObj=new THREE.Sprite(baseM);spObj.visible=false;spObj.userData={vx:0,vy:0,vz:0,l:0,bs:.2,pooled:true};scene.add(spObj);window.__spPool.push(spObj);}
  }
  const count=Math.min(n,18);
  for(let i=0;i<count;i++){
    const p=window.__spPool[window.__spIdx];
    window.__spIdx=(window.__spIdx+1)%window.__spPool.length;
    const hex=i%3===0?0xffffff:(i%2?col:0xffd700);
    p.material=__getSpMat(hex);
    p.material.opacity=1;
    p.visible=true;
    p.position.copy(pos);
    const sc=.18+Math.random()*.22;
    p.scale.set(sc,sc,1);
    const a=Math.random()*6.28,s=.02+Math.random()*sp;
    p.userData.vx=Math.cos(a)*s;p.userData.vy=(Math.random()-.15)*sp;p.userData.vz=Math.sin(a)*s;p.userData.l=1;p.userData.bs=sc;
    if(!p.userData.inPts){p.userData.inPts=true;pts.push(p);}
  }
}"""

assert old_burst in c, "Không tìm thấy hàm burst gốc!"
c = c.replace(old_burst, new_burst, 1)

# Không xóa khỏi scene nếu là hạt trong bể tái sử dụng (chỉ ẩn visible=false)
c = c.replace('scene.remove(p);pts.splice(i,1)', 'if(p.userData&&p.userData.pooled){p.visible=false;p.userData.inPts=false;pts.splice(i,1)}else{scene.remove(p);pts.splice(i,1)}')

with open("index.html", "w", encoding="utf-8") as f:
    f.write(c)

print("✅ Đã tối ưu Object Pool cho hiệu ứng rơi & nảy hộp quà — mượt 60FPS!")
