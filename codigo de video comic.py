from moviepy.editor import ImageClip, concatenate_videoclips, AudioFileClip

# Duración total del video (11 segundos)
duracion_total = 11
# Número de imágenes
num_imagenes = 4
# Duración de cada imagen
duracion_por_imagen = duracion_total / num_imagenes

# Lista de nombres de imágenes
imagenes = ["Imagen 1.png", "Imagen 2.png", "Imagen 3.png", "Imagen 4.png"]

# Crear clips de imágenes con su duración
clips = [ImageClip(img).set_duration(duracion_por_imagen) for img in imagenes]

# Concatenar los clips en orden
video = concatenate_videoclips(clips, method="compose")

# Cargar audio de fondo
audio = AudioFileClip("Sonido futurista 2025 sin copyright.mp3")

# Ajustar el audio a la duración del video
audio = audio.subclip(0, duracion_total)

# Agregar el audio al video
video = video.set_audio(audio)

# Exportar video final
video.write_videofile("comic video.mp4", fps=24)
