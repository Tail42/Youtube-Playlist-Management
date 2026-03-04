from Google import Create_Service
import re
import tkinter as tk
from tkinter import *
from tkinter import ttk


channel_id = 'UCJL0OWDUQaXmWSZ_u4-woPw'
scopes = ["https://www.googleapis.com/auth/youtube.force-ssl"]

api_service_name = "youtube"
api_version = "v3"
client_secrets_file = "client_secret.json"
service = Create_Service(client_secrets_file, api_service_name, api_version,scopes)
# data structure to store info


list_info = {}
video_info = {}

def text(x):
    text = ''
    if x == 0:
        text = 'When you want to create a playlisy,\n you should enter its name you want.On the other hand,\n if you want to delete it, plz enter its id'
        return text
    elif x == 1:
        pass
   
def get_list_info():
    request = service.playlists().list(
        part="snippet",
        channelId=channel_id
    )
    response = request.execute()
    for i in range(len(response['items'])):
        t_title = response['items'][i]['snippet']['title']
        t_id = response['items'][i]['id']
        list_info.update({i:[t_title,t_id]})
#conduct
get_list_info()    
    #list_info['item'].append(response)

def get_video_info(x):
    playlist_id = x
    request = service.playlistItems().list(
        part="snippet",
        playlistId= playlist_id
    )
    response = request.execute()
    for i in range(len(response['items'])):
        t_title = response['items'][i]['snippet']['title']
        t_id = response['items'][i]['id']
        t_description = response['items'][i]['snippet']['description']
        t_publish = response['items'][i]['snippet']['publishedAt']
        video_info.update({i:[t_title,t_id,t_description,t_publish]})
    print('finished')
 