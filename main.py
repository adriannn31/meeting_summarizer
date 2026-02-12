
import os
import openai
import speech_recognition as sr
from pydub import AudioSegment

# ✅ Configure your OpenAI API key
openai.api_key = os.getenv("OPENAI_API_KEY")

def transcribe_audio(file_path):
    """Convert audio file to text using SpeechRecognition."""
    recognizer = sr.Recognizer()
    audio = AudioSegment.from_file(file_path)
    audio.export("temp.wav", format="wav")

    with sr.AudioFile("temp.wav") as source:
        audio_data = recognizer.record(source)
        text = recognizer.recognize_google(audio_data)
    return text

def summarize_text(text):
    """Send transcript to OpenAI for summarization."""
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You are a meeting summarizer. Provide a concise summary and list actionable tasks."},
            {"role": "user", "content": text}
        ]
    )
    return response["choices"][0]["message"]["content"]

if __name__ == "__main__":
    print("🎤 AI Meeting Summarizer")
    audio_file = input("Enter path to meeting audio file: ")

    print("Transcribing...")
    transcript = transcribe_audio(audio_file)

    print("\n📝 Transcript:\n", transcript)

    print("\n📌 Summary & Action Items:")
    summary = summarize_text(transcript)
    print(summary)

