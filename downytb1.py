import yt_dlp
def taivdytb(part, save_path):
    try:
        options = {
            'format': 'best',
            'outtmpl': f"{save_path}/%(title)s.%(ext)s",
        }
        with yt_dlp.YoutubeDL(options) as ydl:
            ydl.download([part])
        print("Tải video thành công!")
    except Exception as e:
        print(f"Có lỗi xảy ra {e}")
path = input("Nhập đường dẫn video youtube: ")
save_path = input("Nhập thư mục bạn muốn lưu video (như là: C:/Download): ")
taivdytb(path, save_path)
