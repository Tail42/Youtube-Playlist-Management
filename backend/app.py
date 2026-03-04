import os
import google_auth_oauthlib.flow
from dotenv import dotenv_values
from flask import Flask, redirect, request, jsonify, url_for


app = Flask(__name__)
# Flask 必須設定 secret_key 才能安全地傳輸資料 (實務上應使用環境變數存放)
app.secret_key = "youtube_playlist_manager_secret" 

# 允許在本地端使用 HTTP 進行 OAuthLib 測試
# 警告：正式上線 (Production) 務必將此行移除或設為 "0"
os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"

# 設定您的憑證路徑與權限範圍
CLIENT_SECRETS_FILE = "client_secret.json" # 請確保此檔案與 app.py 放在同一個目錄
SCOPES = ["https://www.googleapis.com/auth/youtube.force-ssl"]

@app.route('/')
def home():
    """Backend 的根目錄，僅用於測試 Server 是否正常運作"""
    return jsonify({"status": "Backend is running!", "message": "請呼叫 /api/login 進行認證"})

@app.route('/api/login')
def login():
    """
    對應您的需求 1：提供一個 Link 讓使用者透過 OAuth2 登入。
    前端可呼叫此 API 來取得 Google 登入網址。
    """
    try:
        flow = google_auth_oauthlib.flow.Flow.from_client_secrets_file(
            CLIENT_SECRETS_FILE, scopes=SCOPES)
        
        # 設定 Google 認證完畢後要導回來的 API 路由
        flow.redirect_uri = url_for('oauth2callback', _external=True)
        
        authorization_url, state = flow.authorization_url(
            access_type='offline',
            include_granted_scopes='true'
        )
        
        # 將 authorization_url 回傳給 Frontend，讓前端重新導向或顯示連結
        return jsonify({"auth_url": authorization_url})
        
    except FileNotFoundError:
        return jsonify({"error": f"找不到憑證檔案 {CLIENT_SECRETS_FILE}，請確認檔案位置。"}), 404

@app.route('/oauth2callback')
def oauth2callback():
    """Google 驗證成功後會跳轉回這個路由，我們在此攔截 credentials"""
    # 這裡的邏輯會負責將回傳的 code 轉換為憑證 (credentials)，並妥善儲存
    # 為保持架構清晰，詳細的驗證邏輯我們先保留空間
    return jsonify({"status": "success", "message": "OAuth2 驗證成功！您可以關閉此視窗並回到應用程式。"})

if __name__ == '__main__':
    # 啟動 Flask 開發伺服器，預設會跑在 http://127.0.0.1:5000/
    app.run(debug=True, port=5000)