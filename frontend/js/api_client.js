const BACKEND_URL = 'http://127.0.0.1:5000';

document.addEventListener('DOMContentLoaded', () => {
    const loginBtn = document.getElementById('login-btn');

    if (loginBtn) {
        loginBtn.addEventListener('click', initiateGoogleLogin);
    }

    window.addEventListener('message', (event) => {
        if (event.data === 'login_success') {
            handleLoginSuccess();
        }
    });

    // 【新增關鍵】：網頁一載入，就直接試著去後端抓資料！
    fetchPlaylists(); 
});

function initiateGoogleLogin() {
    const width = 500;
    const height = 600;
    const left = (window.innerWidth / 2) - (width / 2);
    const top = (window.innerHeight / 2) - (height / 2);
    
    window.open(
        `${BACKEND_URL}/api/login`, 
        'Google Login', 
        `width=${width},height=${height},top=${top},left=${left},toolbar=no,menubar=no`
    );
}

function handleLoginSuccess() {
    console.log('OAuth2 認證成功，開始抓取清單！');
    fetchPlaylists();
}

/**
 * 向 Backend 請求使用者的 YouTube 播放清單，並自動控制登入按鈕狀態
 */
async function fetchPlaylists() {
    try {
        const response = await fetch(`${BACKEND_URL}/api/playlists`, {
            method: 'GET',
            credentials: 'include' 
        });
        
        const result = await response.json();
        
        // 如果後端回應 200 OK 且狀態是 success
        if (response.ok && result.status === 'success') {
            console.log('成功取得清單資料:', result.data);
            
            // 既然拿得到資料，代表已經登入，把按鈕藏起來
            document.getElementById('login-btn').style.display = 'none';
            document.getElementById('user-status').style.display = 'inline';

            // 呼叫 UI 渲染
            if (typeof renderPlaylists === 'function') {
                renderPlaylists(result.data);
            }
        } else if (response.status === 401) {
            // 401 代表 Cookie 沒過期，但後端沒有登入狀態。這是正常現象，不用報錯。
            console.log('目前尚未登入，請點擊按鈕登入。');
        } else {
            console.error('後端回傳錯誤:', result.error);
        }
    } catch (error) {
        console.error('無法連線到後端 API:', error);
    }
}

/**
 * 向 Backend 請求特定播放清單內的影片
 */
async function fetchVideos(playlistId) {
    try {
        const response = await fetch(`${BACKEND_URL}/api/playlists/${playlistId}/videos`, {
            method: 'GET',
            credentials: 'include' 
        });
        
        const result = await response.json();
        
        if (response.ok && result.status === 'success') {
            console.log(`成功取得清單 ${playlistId} 的影片:`, result.data);
            
            // 呼叫 UI 渲染影片
            if (typeof renderVideos === 'function') {
                renderVideos(result.data);
            }
        } else {
            console.error('後端回傳錯誤:', result.error);
        }
    } catch (error) {
        console.error('無法取得影片:', error);
    }
}