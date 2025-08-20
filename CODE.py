from moviepy import VideoFileClip, AudioFileClip
from tkinter.filedialog import askopenfilename
from tkinter import *
import os
import pygame

# Initialize audio playback
pygame.init()
pygame.mixer.init()

# Main window
window = Tk()
window.geometry("800x500")
window.title("🎬 Video to Audio Converter with AI Assistant")

# Frames
header_frame = Frame(window, bg='orange')
header_frame.pack(fill=X)

body_frame = Frame(window)
body_frame.pack(pady=10)

assistant_frame = Frame(window, bg='lightyellow', bd=2, relief=SOLID)
assistant_frame.pack(padx=10, pady=10, fill=BOTH, expand=True)

footer_frame = Frame(window)
footer_frame.pack(pady=10)

# Header
Label(header_frame, text="VIDEO TO AUDIO CONVERTER", bg='orange', font=('Calibri', 18, 'bold')).pack(pady=10)

# Global variables
video = None
video_path = ""

# Browse function
def browse():
    global video, video_path
    video_path = askopenfilename(filetypes=[("MP4 files", "*.mp4"), ("All files", "*.*")])
    if video_path:
        video = VideoFileClip(video_path)
        pathlab.config(text=f"Selected: {video_path}")
        respond_to_user("browse")

# Save audio function
def save():
    if video:
        audio = video.audio
        audio.write_audiofile("sample.wav")
        statuslab.config(text="✅ Audio saved as sample.wav")
        respond_to_user("convert")

# Play audio function
def play_audio():
    if os.path.exists("sample.wav"):
        pygame.mixer.music.load("sample.wav")
        pygame.mixer.music.play()
        statuslab.config(text="🎧 Playing sample.wav")
        respond_to_user("play")

# AI Assistant logic
def respond_to_user(query):
    query = query.lower()
    if "browse" in query:
        reply = "📂 I've loaded your video. Ready to convert!"
    elif "convert" in query or "save" in query:
        reply = "✅ Audio extracted and saved as sample.wav. Want to hear it?"
    elif "play" in query:
        reply = "🎧 Playing your audio now. Let me know if you want to embed it back!"
    elif "embed" in query or "final video" in query:
        reply = "🎬 Your final cinematic video is saved as story_with_audio.mp4."
    else:
        reply = "🤔 I'm here to help! Ask me about browsing, converting, or playing audio."

    chat_box.insert(END, f"You: {query}\nAI: {reply}\n\n")

# Assistant UI
Label(assistant_frame, text="🙏 HII! 🧠 Welcome! This assistant will keep you updated on the steps above. (I'm here to help you!)", bg='lightyellow',
      font=('Calibri', 12, 'italic'), fg='green').pack(pady=5)

chat_box = Text(assistant_frame, height=10, wrap=WORD, bg='white')
chat_box.pack(padx=10, pady=5, fill=BOTH, expand=True)

user_input = Entry(assistant_frame, width=60)
user_input.pack(pady=5)

def manual_ask():
    question = user_input.get()
    respond_to_user(question)
    user_input.delete(0, END)

Button(assistant_frame, text="Ask", command=manual_ask).pack()

# Widgets
Label(body_frame, text="Choose a File", font=('Calibri', 12)).pack()
Button(body_frame, text='Browse', command=browse, width=20).pack(pady=5)
Button(body_frame, text='Convert and Save', command=save, width=20).pack(pady=5)
Button(body_frame, text='Play Audio', command=play_audio, width=20).pack(pady=5)

pathlab = Label(body_frame, text="", wraplength=600, fg='gray')
pathlab.pack(pady=5)

statuslab = Label(footer_frame, text="", font=('Calibri', 12), fg='blue')
statuslab.pack()

window.mainloop()

# Embed extracted audio into original video
if os.path.exists("sample.wav") and os.path.exists(video_path):
    audio_clip = AudioFileClip("sample.wav")
    video_clip = VideoFileClip(video_path).set_audio(audio_clip)
    video_clip.write_videofile("story_with_audio.mp4", codec="libx264", audio_codec="aac")

