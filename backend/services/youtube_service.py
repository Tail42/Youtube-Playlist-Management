import googleapiclient.discovery
from google.oauth2.credentials import Credentials

#   Session 中的 dict 還原為 Google 認證物件，並建立 API 客戶端
def build_youtube_client(credentials_dict):
    credentials = Credentials(**credentials_dict)
    return googleapiclient.discovery.build('youtube', 'v3', credentials=credentials)


def get_my_playlists(credentials_dict):
    youtube = build_youtube_client(credentials_dict)
    
    playlists = []
    request = youtube.playlists().list(
        part="snippet",
        mine=True,
        maxResults=50
    )
    response = request.execute()

    for item in response.get('items', []):
        playlists.append({
            "id": item['id'],
            "title": item['snippet']['title'],
            "thumbnail": item['snippet']['thumbnails']['default']['url'] 
        })
        
    return playlists

def get_playlist_videos(credentials_dict, playlist_id):
    """
    根據 playlist_id 獲取該播放清單內的所有影片
    """
    youtube = build_youtube_client(credentials_dict)
    
    videos = []
    # 呼叫 playlistItems API
    request = youtube.playlistItems().list(
        part="snippet",
        playlistId=playlist_id,
        maxResults=50
    )
    response = request.execute()

    for item in response.get('items', []):
        snippet = item['snippet']
        
        # 處理縮圖 
        thumbnails = snippet.get('thumbnails', {})
        thumbnail_url = ""
        if 'medium' in thumbnails:
            thumbnail_url = thumbnails['medium']['url']
        elif 'default' in thumbnails:
            thumbnail_url = thumbnails['default']['url']

        videos.append({
            "id": item['id'], #  PlaylistItem 的 ID (如果從清單刪除影片會用到)
            "video_id": snippet['resourceId']['videoId'], # 真實的 YouTube 影片 ID
            "title": snippet['title'],
            "thumbnail": thumbnail_url
        })
        
    return videos