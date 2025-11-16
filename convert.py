import os
import ffmpeg

# Folder sumber berisi file-file M4A
input_folder = "audio"
# Folder output untuk OGG
output_folder = "output_audio"

# Buat folder output jika belum ada
os.makedirs(output_folder, exist_ok=True)

for filename in os.listdir(input_folder):
    if filename.lower().endswith(".m4a"):

        input_path = os.path.join(input_folder, filename)

        # Ambil nama file tanpa mengubah apa pun
        name_only = os.path.splitext(filename)[0]
        output_filename = f"{name_only}.ogg"
        output_path = os.path.join(output_folder, output_filename)

        # --- Ambil metadata audio asli ---
        probe = ffmpeg.probe(input_path)
        audio_info = next(s for s in probe["streams"] if s["codec_type"] == "audio")

        sample_rate = int(audio_info["sample_rate"])
        channels = int(audio_info["channels"])

        print(f"Mengonversi: {filename}")
        print(f"Sample rate asli : {sample_rate} Hz | Channels : {channels}")

        # --- Konversi ke OGG kualitas maksimum ---
        (
            ffmpeg
            .input(input_path)
            .output(
                output_path,
                acodec="libvorbis",
                **{"qscale:a": 10},        # kualitas tertinggi
                ar=sample_rate,            # sample rate sama persis
                ac=channels                # jumlah channel sama persis
            )
            .overwrite_output()
            .run(quiet=True)
        )

print("Selesai! Semua M4A telah dikonversi dengan kualitas maksimal + sample rate asli.")
