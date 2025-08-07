
import os
from gtts import gTTS

lines = [
    "라면이 보글보글",
    "문어가 꿈틀꿈틀",
    "포근한 목도리",
    "오순도순 친구",
    "신나는 놀이터",
    "펼쳐진 우산",
    "비둘기 한 쌍",
    "사탕을 오물오물",
    "차가운 물",
    "필통과 연필"
]

# path للمجلد الجديد
output_dir = os.path.join(os.path.dirname(__file__), "voices_gTTS")
os.makedirs(output_dir, exist_ok=True)

for idx, text in enumerate(lines, start=1):
    tts = gTTS(text=text, lang='ko')
    filename = os.path.join(output_dir, f"line_{idx}.mp3")
    tts.save(filename)
    print(f"Saved {filename}")