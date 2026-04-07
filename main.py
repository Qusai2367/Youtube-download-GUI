import yt_dlp
import imageio_ffmpeg

def main():
    # الحصول على المسار البرمجي لـ ffmpeg الملحق بالمكتبة
    ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()

    playList_url = input("Enter playlist url or Video url : ").strip()

    yt_dlp_opts = {
        # دمج أفضل فيديو وأفضل صوت في ملف mp4 واحد بجودة 720p
        "format": "(bestvideo[height=720][ext=mp4]+bestaudio[ext=m4a]/best[height=720][ext=mp4]) / (bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]) / best",
        "merge_output_format": "mp4",
        # حفظ الفيديوهات داخل مجلد download
        "outtmpl": "download/%(playlist_title)s/%(title)s.%(ext)s",
        "quiet": False,
        # استخدام المسار الذي توفره المكتبة بدلاً من المجلد الحالي
        "ffmpeg_location": ffmpeg_path, 
    }

    try:
        with yt_dlp.YoutubeDL(yt_dlp_opts) as ydl:
            ydl.download([playList_url])
        print("\n✅ تم التحميل بنجاح داخل مجلد download")
    except Exception as e:
        print(f"\n❌ حدث خطأ: {e}")

if __name__ == "__main__":
    main()