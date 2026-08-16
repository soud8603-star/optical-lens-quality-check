# Submodule for downloading resources from the web
import urllib.request
# 作業系統溝通:建立資料夾、檢查檔案路徑
import os

# Create the folder to store the images ("chessboard_images")
os.makedirs("chessboard_images", exist_ok=True)

base_url = "https://raw.githubusercontent.com/opencv/opencv/4.x/samples/data/"

for i in range(1, 15):
    filename = f"left{i:02d}.jpg"
    url = base_url + filename
    save_path = os.path.join("chessboard_images", filename)
    try:
        urllib.request.urlretrieve(url, save_path)
        print(f"Downloaded:{filename}")
    except Exception as e:
        print(f"Failed to download:{filename}，reason:{e}")

print("All downloads complete, please check the chessboard_images folder")
