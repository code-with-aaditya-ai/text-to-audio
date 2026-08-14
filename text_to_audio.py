from gtts import gTTS

text="Write any thing you want to convert into audio"
tts=gTTS(text=text, lang="en")
tts.save("hello.mp3")   
print("done")

