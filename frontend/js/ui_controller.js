/**
 * 將取得的清單資料渲染成左側 Sidebar 的資料夾結構
 */
function renderPlaylists(playlists) {
    const playlistList = document.getElementById('playlist-list');

    // 清空原本寫在 HTML 裡面的假資料
    playlistList.innerHTML = '';

    playlists.forEach(playlist => {
        // 建立 <li> 元素作為資料夾
        const li = document.createElement('li');
        li.className = 'playlist-folder';
        li.dataset.playlistId = playlist.id; // 將 YouTube 的 ID 綁定在 HTML 屬性上
        li.innerHTML = `<span class="folder-icon">📁</span> ${playlist.title}`;

        // 綁定點擊事件：當點擊資料夾時，改變外觀並準備載入影片
        li.addEventListener('click', () => {
            // 移除其他所有資料夾的 'active' 狀態
            document.querySelectorAll('.playlist-folder').forEach(el => el.classList.remove('active'));
            // 為當前點擊的資料夾加上 'active' 狀態 (反白效果)
            li.classList.add('active');

            // 更新右側主畫面的標題
            document.getElementById('current-playlist-title').textContent = playlist.title;

            // 呼叫 fetchVideos(playlist.id) 取得該資料夾內的影片
            li.addEventListener('click', () => {
                document.querySelectorAll('.playlist-folder').forEach(el => el.classList.remove('active'));
                li.classList.add('active');

                document.getElementById('current-playlist-title').textContent = playlist.title;

                // 加入這行：點擊資料夾時，立刻去抓取該資料夾內的影片
                fetchVideos(playlist.id);
            });
            console.log(`準備載入清單影片: ${playlist.id}`);
        });

        playlistList.appendChild(li);
    });
}


/**
 * 將取得的影片資料渲染到右側的主畫面區塊
 */
function renderVideos(videos) {
    const videoContainer = document.getElementById('video-container');
    
    // 清空上次點擊留下的影片
    videoContainer.innerHTML = ''; 

    // 處理空清單的防呆情況
    if (videos.length === 0) {
        videoContainer.innerHTML = '<p style="color: #666; padding: 20px;">這個播放清單裡面沒有影片。</p>';
        return;
    }

    // 透過迴圈將每一部影片生成 DOM 節點
    videos.forEach(video => {
        const videoDiv = document.createElement('div');
        videoDiv.className = 'video-item';
        
        // 設定可拖曳屬性，為未來的 Drag and Drop 功能鋪路
        videoDiv.draggable = true;
        
        // 將 ID 藏在 dataset 裡面，之後刪除影片或移動影片會需要用到
        videoDiv.dataset.itemId = video.id; 
        videoDiv.dataset.videoId = video.video_id; 

        videoDiv.innerHTML = `
            <img src="${video.thumbnail}" alt="Thumbnail" class="video-thumbnail">
            <p class="video-title" title="${video.title}">${video.title}</p>
        `;

        videoContainer.appendChild(videoDiv);
    });
}