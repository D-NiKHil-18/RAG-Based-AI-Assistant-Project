import whisper
import json
model = whisper.load_model("large-v2")
result = model.transcribe(audio="audios/1_Why_Learn_C_Programming_Language_C.mp3",
                          language="hi",
                          task="translate",
                          word_timestamps=False)

print(result["text"])
with open("output.json","w") as f:
    json.dump(f,result)