from PIL import Image, ImageDraw, ImageFont

# Buka gambar template dan foto kamu
template_img = Image.open("template.jpg").convert("RGBA")
photo_img = Image.open("foto_lukman.jpg").convert("RGBA")

# Ubah ukuran dan buat lingkaran untuk foto profil
profile_size = (260, 260)
photo_img = photo_img.resize(profile_size)
mask = Image.new("L", profile_size, 0)
draw_mask = ImageDraw.Draw(mask)
draw_mask.ellipse((0, 0) + profile_size, fill=255)

# Tempelkan foto profil ke dalam template
template_img.paste(photo_img, (100, 100), mask)

# Tambahkan teks ke gambar
draw = ImageDraw.Draw(template_img)
font_bold = ImageFont.truetype("arialbd.ttf", 50)  # Ganti jika font tidak ada
font_medium = ImageFont.truetype("arialbd.ttf", 36)
font_small = ImageFont.truetype("arial.ttf", 28)

draw.text((430, 100), "Lukman Hakim Luki", font=font_bold, fill="white")
draw.text((430, 180), "Followers: Rahasia", font=font_medium, fill="white")
draw.text((430, 240), "Profil pribadi", font=font_small, fill="white")

# Simpan hasil
template_img.save("instagram_card_lukman.png")
print("✅ Gambar berhasil disimpan sebagai 'instagram_card_lukman.png'")
