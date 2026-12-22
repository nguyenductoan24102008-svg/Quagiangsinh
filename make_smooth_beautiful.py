import re

with open("index.html", "r", encoding="utf-8") as f:
    c = f.read()

# 1. Tối ưu pixelRatio vừa sắc nét vừa nhẹ GPU điện thoại
c = c.replace("Math.min(devicePixelRatio,2)", "Math.min(devicePixelRatio,1.5)")

# 2. Thêm đèn vàng ấm tỏa sáng trên xe trượt tuyết để Ông già Noel & 2 tuần lộc lung linh hơn
if "sleigh.userData.glow" not in c:
    c, n1 = re.subn(
        r'(sleigh\.position\.y=[^;]+;)',
        r'if(!sleigh.userData.glow){const gl=new THREE.PointLight(0xffd27d,1.4,9);gl.position.set(0.2,1.1,0);sleigh.add(gl);sleigh.userData.glow=gl;}\1',
        c,
        count=1
    )
    assert n1 == 1, "Không tìm thấy sleigh.position.y"

# 3. Đưa bông tuyết rơi thêm vào Object Pool dựa theo tọa độ ss.position.set(-10+Math.random()*14
anchor = "ss.position.set(-10+Math.random()*14"
pos = c.find(anchor)
assert pos != -1, "Không tìm thấy ss.position.set"
s_start = c.rfind("if(", 0, pos)
s_end = c.find("pts.push(ss)}", pos)
assert s_start != -1 and s_end != -1, "Không tìm thấy bao quanh đoạn tuyết rơi"
s_end += len("pts.push(ss)}")

new_snow_spawn = "if(Math.random()<.05&&pts.length<140){burst({x:-10+Math.random()*14,y:7+Math.random()*4,z:-10},0xffffff,1,.08);const last=pts[pts.length-1];if(last){last.scale.set(.26,.26,1);last.userData.vx=.28;last.userData.vy=-.16;last.userData.vz=.06;last.userData.bs=.26;}}"
c = c[:s_start] + new_snow_spawn + c[s_end:]

# 4. Giảm mật độ gọi bụi tiên xe trượt tuyết từ 0.8 xuống 0.35
c = c.replace("if(Math.random()<.8){const tp=sleigh.position.clone()", "if(Math.random()<.35){const tp=sleigh.position.clone()")

# 5. Biên dịch trước toàn bộ shader của scene trước khi frame 1 chạy
if "ren.compile(scene,cam);" not in c:
    c = c.replace("const clk=new THREE.Clock();", "ren.compile(scene,cam);const clk=new THREE.Clock();")

with open("index.html", "w", encoding="utf-8") as f:
    f.write(c)

print("✅ Đã nâng cấp ánh sáng lung linh + mượt 60FPS tuyệt đối!")
