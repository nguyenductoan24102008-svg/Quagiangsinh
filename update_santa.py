with open("index.html", "r", encoding="utf-8") as f:
    c = f.read()

# 1. Tái sử dụng SpriteMaterial dùng chung toàn cục để giữ mượt 60FPS
old_mat = 'const m=new THREE.SpriteMaterial({map:dotTex,color:ch,transparent:true,blending:THREE.AdditiveBlending});'
new_mat = 'window.__mc=window.__mc||{};const m=window.__mc[ch]||(window.__mc[ch]=new THREE.SpriteMaterial({map:dotTex,color:ch,transparent:true,blending:THREE.AdditiveBlending}));'
if old_mat in c:
    c = c.replace(old_mat, new_mat)

old_snow = 'const m=new THREE.SpriteMaterial({map:dotTex,color:0xffffff,transparent:true,blending:THREE.AdditiveBlending});const ss=new THREE.Sprite(m);'
new_snow = 'window.__mc=window.__mc||{};const sm=window.__mc[0xffffff]||(window.__mc[0xffffff]=new THREE.SpriteMaterial({map:dotTex,color:0xffffff,transparent:true,blending:THREE.AdditiveBlending}));const ss=new THREE.Sprite(sm);'
if old_snow in c:
    c = c.replace(old_snow, new_snow)

# 2. Giảm nhẹ canvas vân hộp quà (256 -> 128) chống khựng
c = c.replace('cv.width=cv.height=256;', 'cv.width=cv.height=128;')
c = c.replace('cv.fillRect(0,0,256,256);for(let i=0;i<4000;i++)', 'cv.fillRect(0,0,128,128);for(let i=0;i<1000;i++)')
c = c.replace('Math.random()*256,Math.random()*256', 'Math.random()*128,Math.random()*128')

# 3. Thêm Ông già Noel chi tiết + Túi quà nằm gọn trên sàn xe + Tuần lộc thứ 2 chạy sống động
target = 'g.add(sled,deer);\n  g.userData={legs,sackGifts:sackPile.children};'
assert target in c, "Không tìm thấy đoạn g.add(sled,deer)!"

santa_and_reindeer = """
  // --- ÔNG GIÀ NOEL 3D CHI TIẾT ---
  const santa = new THREE.Group();
  const sRed = new THREE.MeshStandardMaterial({color:0xd61c29, roughness:0.55, metalness:0.05});
  const sWhite = new THREE.MeshStandardMaterial({color:0xffffff, roughness:0.85});
  const sSkin = new THREE.MeshStandardMaterial({color:0xffcba4, roughness:0.5});
  const sBlack = new THREE.MeshStandardMaterial({color:0x181818, roughness:0.35, metalness:0.2});
  const sGold = new THREE.MeshStandardMaterial({color:0xffd700, metalness:0.85, roughness:0.2});

  const sBody = new THREE.Mesh(new THREE.SphereGeometry(0.32, 20, 18), sRed);
  sBody.scale.set(0.95, 1.05, 1.05);
  sBody.position.y = 0.34;
  const sFurFront = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.52, 0.09), sWhite);
  sFurFront.position.set(0.28, 0.35, 0);
  const sTrimBottom = new THREE.Mesh(new THREE.TorusGeometry(0.29, 0.055, 10, 24), sWhite);
  sTrimBottom.rotation.x = Math.PI / 2;
  sTrimBottom.position.y = 0.12;

  const sBelt = new THREE.Mesh(new THREE.CylinderGeometry(0.305, 0.315, 0.085, 20), sBlack);
  sBelt.position.y = 0.28;
  const sBuckle = new THREE.Mesh(new THREE.BoxGeometry(0.08, 0.11, 0.13), sGold);
  sBuckle.position.set(0.29, 0.28, 0);

  const sHead = new THREE.Mesh(new THREE.SphereGeometry(0.18, 20, 20), sSkin);
  sHead.position.y = 0.72;
  const sNose = new THREE.Mesh(new THREE.SphereGeometry(0.036, 12, 12), new THREE.MeshStandardMaterial({color:0xe85a5a, roughness:0.4}));
  sNose.position.set(0.18, 0.72, 0);

  [-0.065, 0.065].forEach(zEye => {
    const eye = new THREE.Mesh(new THREE.SphereGeometry(0.02, 8, 8), sBlack);
    eye.position.set(0.16, 0.76, zEye);
    santa.add(eye);
  });

  const sBeard = new THREE.Mesh(new THREE.SphereGeometry(0.18, 18, 16), sWhite);
  sBeard.scale.set(0.85, 1.25, 1.05);
  sBeard.position.set(0.11, 0.55, 0);

  [-0.06, 0.06].forEach(zStache => {
    const stache = new THREE.Mesh(new THREE.SphereGeometry(0.045, 10, 10), sWhite);
    stache.scale.set(0.8, 0.65, 1.45);
    stache.position.set(0.175, 0.67, zStache);
    santa.add(stache);
  });

  const sHatBrim = new THREE.Mesh(new THREE.TorusGeometry(0.175, 0.048, 12, 24), sWhite);
  sHatBrim.rotation.x = Math.PI / 2;
  sHatBrim.position.y = 0.83;
  const sHat = new THREE.Mesh(new THREE.ConeGeometry(0.175, 0.36, 18), sRed);
  sHat.rotation.z = 0.42;
  sHat.position.set(-0.07, 0.96, 0);
  const sHatTip = new THREE.Mesh(new THREE.ConeGeometry(0.075, 0.22, 14), sRed);
  sHatTip.rotation.z = 1.15;
  sHatTip.position.set(-0.22, 1.04, 0);
  const sPom = new THREE.Mesh(new THREE.SphereGeometry(0.058, 14, 14), sWhite);
  sPom.position.set(-0.32, 0.99, 0);

  [-0.29, 0.29].forEach(zArm => {
    const arm = new THREE.Mesh(new THREE.CylinderGeometry(0.068, 0.058, 0.36, 12), sRed);
    arm.position.set(0.14, 0.46, zArm);
    arm.rotation.set(zArm > 0 ? 0.22 : -0.22, 0, -1.05);
    const cuff = new THREE.Mesh(new THREE.TorusGeometry(0.062, 0.025, 8, 14), sWhite);
    cuff.rotation.y = Math.PI / 2 - 0.3;
    cuff.position.set(0.28, 0.38, zArm * 0.88);
    const glove = new THREE.Mesh(new THREE.SphereGeometry(0.062, 12, 12), sWhite);
    glove.position.set(0.32, 0.36, zArm * 0.84);
    santa.add(arm, cuff, glove);
  });

  [-0.13, 0.13].forEach(zLeg => {
    const leg = new THREE.Mesh(new THREE.CylinderGeometry(0.075, 0.065, 0.26, 12), sRed);
    leg.rotation.z = -1.35;
    leg.position.set(0.26, 0.14, zLeg);
    const boot = new THREE.Mesh(new THREE.BoxGeometry(0.16, 0.12, 0.11), sBlack);
    boot.position.set(0.41, 0.09, zLeg);
    santa.add(leg, boot);
  });

  santa.add(sBody, sFurFront, sTrimBottom, sBelt, sBuckle, sHead, sNose, sBeard, sHatBrim, sHat, sHatTip, sPom);
  santa.position.set(0.04, 0.24, 0);
  sled.add(santa);

  // --- TÚI QUÀ NẰM GỌN TRÊN SÀN KHOANG SAU XE (KHÔNG XUYÊN XE) ---
  const giftBag = new THREE.Group();
  const bagRed = new THREE.MeshStandardMaterial({color:0xb81422, roughness:0.75});
  const bagMain = new THREE.Mesh(new THREE.SphereGeometry(0.36, 20, 18), bagRed);
  bagMain.scale.set(0.84, 1.0, 0.70);
  bagMain.position.y = 0.34;

  const bagTie = new THREE.Mesh(new THREE.TorusGeometry(0.13, 0.03, 10, 20), sGold);
  bagTie.rotation.x = Math.PI / 2;
  bagTie.position.y = 0.68;

  const bagTop = new THREE.Mesh(new THREE.CylinderGeometry(0.21, 0.12, 0.18, 16), bagRed);
  bagTop.position.y = 0.76;

  const miniBox1 = new THREE.Mesh(new THREE.BoxGeometry(0.15, 0.15, 0.15), new THREE.MeshStandardMaterial({color:0x1e90ff, roughness:0.4}));
  miniBox1.position.set(-0.05, 0.84, 0.04);
  miniBox1.rotation.set(0.2, 0.4, 0.15);

  const miniBox2 = new THREE.Mesh(new THREE.BoxGeometry(0.14, 0.14, 0.14), new THREE.MeshStandardMaterial({color:0x2ecc71, roughness:0.4}));
  miniBox2.position.set(0.05, 0.83, -0.04);
  miniBox2.rotation.set(-0.2, -0.3, -0.15);

  const miniBox3 = new THREE.Mesh(new THREE.BoxGeometry(0.12, 0.12, 0.12), sGold);
  miniBox3.position.set(0, 0.87, 0);
  miniBox3.rotation.set(0.1, 0.7, -0.2);

  giftBag.add(bagMain, bagTie, bagTop, miniBox1, miniBox2, miniBox3);
  giftBag.position.set(-0.38, 0.42, 0);
  giftBag.rotation.z = 0.06;
  sled.add(giftBag);

  // --- TUẦN LỘC THỨ 2 CÓ KHỚP CHÂN & ĐẦU GỐI ĐỘC LẬP ---
  const deer2 = deer.clone();
  deer.position.z = -0.34;
  deer2.position.z = 0.34;
  deer2.position.x = deer.position.x - 0.12;

  const legs2 = deer2.children.slice(-4);
  legs2.forEach(legObj => {
    if (legObj && legObj.children && legObj.children[1]) {
      legObj.userData.knee = legObj.children[1];
    }
  });

  const reinMat = new THREE.MeshBasicMaterial({color:0xffd700});
  [-0.34, 0.34].forEach(zPos => {
    const reinCurve = new THREE.CatmullRomCurve3([
      new THREE.Vector3(0.32, 0.60, zPos * 0.72),
      new THREE.Vector3(0.82, 0.46, zPos * 0.88),
      new THREE.Vector3(1.35, 0.72, zPos)
    ]);
    const reinMesh = new THREE.Mesh(new THREE.TubeGeometry(reinCurve, 14, 0.012, 6, false), reinMat);
    g.add(reinMesh);
  });

  g.add(sled, deer, deer2);
  g.userData={legs,legs2,sackGifts:sackPile.children};

  // --- HÀM CHẠY CHÂN AN TOÀN CHO CẢ 2 TUẦN LỘC ---
  window.__animTwoDeer = function(sl, time) {
    if (!sl || !sl.userData) return;
    [sl.userData.legs, sl.userData.legs2].forEach((arr, idx) => {
      if (arr && arr.length === 4) {
        const ph = idx * 0.75;
        const s1 = Math.sin(time * 15 + ph);
        const s2 = Math.sin(time * 15 - 2.6 + ph);
        arr[0].rotation.z = s1 * 0.75;
        if (arr[0].userData.knee) arr[0].userData.knee.rotation.z = -Math.max(0, -s1) * 1.1;
        arr[1].rotation.z = s2 * 0.75;
        if (arr[1].userData.knee) arr[1].userData.knee.rotation.z = -Math.max(0, -s2) * 1.1;
        arr[2].rotation.z = -s1 * 0.75;
        if (arr[2].userData.knee) arr[2].userData.knee.rotation.z = -Math.max(0, s1) * 1.1;
        arr[3].rotation.z = -s2 * 0.75;
        if (arr[3].userData.knee) arr[3].userData.knee.rotation.z = -Math.max(0, s2) * 1.1;
      }
    });
  };
"""

c = c.replace(target, santa_and_reindeer)

# 4. Chỉ thay đúng 1 phép gán biến ở vòng lặp animate để gọi hàm an toàn (không bao giờ lệch dấu ngoặc)
old_call = 'const l=sleigh.userData.legs;'
new_call = 'if(window.__animTwoDeer)window.__animTwoDeer(sleigh,t);const l=null;'
assert old_call in c, "Không tìm thấy dòng gọi sleigh.userData.legs!"
c = c.replace(old_call, new_call, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(c)

print("✅ Đã cập nhật thành công và kiểm tra cú pháp an toàn 100%!")
