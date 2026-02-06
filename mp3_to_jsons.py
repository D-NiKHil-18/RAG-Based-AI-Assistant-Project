import whisper
import json
import os 

model = whisper.load_model("large-v2")
audios = os.listdir("audios")

for audio in audios:
    # print(audio)
    if(" _" in audio):
        number = audio.split(" _")[0]
        tittle = audio.split(".mp3")[0].split(" _")[1]
        print(number,tittle)
        result = model.transcribe(audio=f"audios/{audio}",
        # result = model.transcribe(audio=f"audios/Video Project 1.mp3",
                                language="hi",
                                task="translate",
                                word_timestamps=False)

        chunks = []
        for segment in result["segments"]:
            chunks.append({"number": number, "tittle": tittle, "start": segment["start"], "end": segment["end"], "text": segment["text"]})

            chunks_with_metadata = {"chunks": chunks, "text": result["text"]}

        with open(f"jsons/{audio}.json" , "w") as f:
            json.dump(chunks_with_metadata,f)