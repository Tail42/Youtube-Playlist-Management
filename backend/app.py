import os
import google_auth_oauthlib.flow
from dotenv import load_dotenv
from flask import Flask, redirect, request, jsonify, url_for, session
from flask_cors import CORS
from services.youtube_service import get_my_playlists, get_playlist_videos

load_dotenv()

app = Flask(__name__)

# Flask have to set secret key to protect data safety
app.secret_key = os.getenv("FLASK_SECRET_KEY")
if not app.secret_key:
    raise ValueError("Cannot find FLASK_SECRET_KEY. Plz find whether .env file exists.")

# 開發時設定 CORS，前端不用清 cache
CORS(app, supports_credentials=True, origins=["http://127.0.0.1:5500", "http://localhost:5500"])

# 針對跨網域 Cookie 的安全性設定 (make sure 瀏覽器不會因為 SameSite 把 Cookie 擋掉)
app.config.update(
    SESSION_COOKIE_SAMESITE='Lax',
)

# 允許在本地端使用 HTTP 進行 OAuthLib 測試，之後設成 0 只允許 HTTPS 連線，可以避免資安問題
# 這邊因為開發測試方便所以先設成 1
os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"

# 設定憑證路徑與權限範圍
CLIENT_SECRETS_FILE = "./backend/client_secret.json" # 開發者憑證
SCOPES = ["https://www.googleapis.com/auth/youtube.force-ssl"] #權限申請

@app.route('/')
def home():
    """Backend 的 root，沒什麼作用，就測試是否可以順利運作"""
    return jsonify({"status": "Backend is running!", "message": "請呼叫 /api/login 進行認證"})

@app.route('/api/login')
def login():
    try:
        flow = google_auth_oauthlib.flow.Flow.from_client_secrets_file(
            CLIENT_SECRETS_FILE, scopes=SCOPES)
        flow.redirect_uri = url_for('oauth2callback', _external=True)
        
        authorization_url, state = flow.authorization_url(
            access_type='offline',
            include_granted_scopes='true'
        )
        
        # 存入 Session
        session['state'] = state
        if getattr(flow, 'code_verifier', None):
            session['code_verifier'] = flow.code_verifier
            
        return redirect(authorization_url)
        
    except FileNotFoundError:
        return "找不到憑證檔案，請確認檔案位置。", 404

@app.route('/oauth2callback')
def oauth2callback():
    try:
        # 從 Session 拿回 state 來建立 Flow
        state = session.get('state')
        flow = google_auth_oauthlib.flow.Flow.from_client_secrets_file(
            CLIENT_SECRETS_FILE, scopes=SCOPES, state=state)
        flow.redirect_uri = url_for('oauth2callback', _external=True)

        # 將 PKCE 驗證碼放回 Flow 物件中
        code_verifier = session.get('code_verifier')
        if code_verifier:
            flow.code_verifier = code_verifier

        # 進行 Token 交換 (現在它有 verifier 可以交給 Google 了)
        flow.fetch_token(authorization_response=request.url)
        credentials = flow.credentials

        # 將成功換取的憑證存入 Flask 的 Session 中
        session['credentials'] = {
            'token': credentials.token,
            'refresh_token': credentials.refresh_token,
            'token_uri': credentials.token_uri,
            'client_id': credentials.client_id,
            'client_secret': credentials.client_secret,
            'scopes': credentials.scopes
        }
        
        return """
        <script>
            window.opener.postMessage("login_success", "*");
            window.close();
        </script>
        <p>登入成功！此視窗將自動關閉...</p>
        """
    except Exception as e:
        # 加上詳細的錯誤回報，方便未來排錯
        print(f"Callback 發生錯誤: {e}")
        return f"認證過程發生錯誤: {e}", 400

@app.route('/api/playlists', methods=['GET'])
def api_get_playlists():
    """提供給 Frontend 獲取播放清單的 API"""
    
    # 檢查 Session 中是否有登入憑證
    if 'credentials' not in session:
        return jsonify({"error": "未登入", "auth_required": True}), 401
    
    try:
        # 呼叫您在 youtube_service.py 中寫好的邏輯
        playlists = get_my_playlists(session['credentials'])
        return jsonify({"status": "success", "data": playlists})
        
    except Exception as e:
        print(f"取得播放清單時發生錯誤: {e}")
        return jsonify({"error": str(e)}), 500
    
@app.route('/api/playlists/<playlist_id>/videos', methods=['GET'])
def api_get_playlist_videos(playlist_id):
    """提供給 Frontend 獲取特定播放清單內影片的 API"""
    if 'credentials' not in session:
        return jsonify({"error": "未登入", "auth_required": True}), 401
    
    try:
        videos = get_playlist_videos(session['credentials'], playlist_id)
        return jsonify({"status": "success", "data": videos})
    except Exception as e:
        print(f"取得影片時發生錯誤: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    # Server 預設會跑在 http://127.0.0.1:5000/
    app.run(debug=True, port=5000)