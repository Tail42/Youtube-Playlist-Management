需要安裝的 python packages:
```bash
pip install google-api-python-client google-auth-oauthlib
pip install flask-cors
```
目前應該還有缺漏等待我繼續補齊 \
\

## YouTube Playlist Manager API
這是一個基於 Flask 開發的後端服務，專門用於透過 YouTube Data API v3 管理使用者的播放清單。本專案完整實作了 OAuth2 認證流程，並包含安全性加強機制，如 PKCE 驗證。

專案介面
![專案介面1](./assets/Pasted%20image%2020260304225529.png)
![專案介面2](./assets/Pasted%20image%2020260304225536.png)

因為 Youtube 內建的播放清單管理實在太難用了，新增影片還有管理影片都礦日費時，因此實作了這個專案，目前還只是非常陽春的版本，如果路過大神有看到想要幫我一把的話可以一起合作，或是點個星星都是對我非常大的幫助！


## Core features
- OAuth2 認證流程：整合 Google 帳號登入，安全獲取使用者授權。
- PKCE 安全驗證：在 Token 交換過程中加入 code_verifier 驗證，提升 API 安全性。
- 播放清單管理：獲取使用者帳戶內的所有播放清單及其詳細影片內容。
- 前端友善設計：預設開啟 CORS 支援，並針對跨網域 Cookie 設定了 SameSite='Lax'。