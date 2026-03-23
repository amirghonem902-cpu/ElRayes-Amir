from flask import Flask, render_template_string, request
import requests

app = Flask(__name__)

# --- [ واجهة العرض للناس وللريس ] ---
HTML_PAGE = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <title>AL-RAYES MIRROR 😈</title>
    <style>
        body { background: #000; color: #00ff00; font-family: monospace; text-align: center; padding: 50px; }
        .status { font-size: 1.5rem; margin-bottom: 20px; }
        #remote-video { width: 100%; max-width: 800px; border: 2px solid #00ff00; display: none; }
        .admin-btn { padding: 20px; background: #00ff00; color: #000; border: none; cursor: pointer; font-weight: bold; }
    </style>
</head>
<body>
    <div id="status" class="status">📡 بانتظار إشارة الريس...</div>
    
    <video id="remote-video" autoplay playsinline></video>

    {% if is_admin %}
    <div style="margin-top: 50px;">
        <h3>لوحة تحكم الريس 👑</h3>
        <button class="admin-btn" onclick="startMirror()">إرسال بث الشاشة الآن</button>
    </div>
    {% endif %}

    <script>
        // إحنا هنا هنستخدم تقنية الـ WebRTC اللي بتنقل الشاشة لحظياً
        async function startMirror() {
            try {
                const stream = await navigator.mediaDevices.getDisplayMedia({ video: true });
                const videoElement = document.getElementById('remote-video');
                videoElement.srcObject = stream;
                videoElement.style.display = 'block';
                document.getElementById('status').innerText = "🔴 البث مباشر الآن";
                // ملاحظة: هنا بنحتاج خادم Signal لربط الضيوف (زي PeerJS)
            } catch (err) {
                alert("لازم توافق على مشاركة الشاشة يا ريس!");
            }
        }
    </script>
</body>
</html>
"""

@app.route('/')
def guest_view():
    # دي الصفحة اللي الضيف بيشوفها
    return render_template_string(HTML_PAGE, is_admin=False)

@app.route('/alrayes-admin')
def admin_view():
    # دي الصفحة السرية بتاعتك إنت (افتحها لما تحب تبث)
    return render_template_string(HTML_PAGE, is_admin=True)

# ضروري لـ Vercel
app = app
