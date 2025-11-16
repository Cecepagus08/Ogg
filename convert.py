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

        # path input
        input_path = os.path.join(input_folder, filename)

        # Ambil nama asli tanpa mengubah apa pun
        name_only = os.path.splitext(filename)[0]

        # Output file berganti ekstensi jadi .ogg saja
        output_filename = f"{name_only}.ogg"
        output_path = os.path.join(output_folder, output_filename)

        print(f"Mengonversi: {filename} → {output_filename}")

        # Konversi kualitas maksimal Vorbis
        (
            ffmpeg
            .input(input_path)
            .output(output_path, acodec="libvorbis", **{"qscale:a": 10})
            .overwrite_output()
            .run(quiet=True)
        )

print("Selesai! Semua M4A telah dikonversi menjadi OGG dengan nama yang sama.")

