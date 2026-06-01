import sounddevice as sd
import random
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator

duration = 5  # segundos de gravação
sample_rate = 44100

perguntas = [
    ("Como se diz 'chocolate' em inglês?", "chocolate"),
    ("Como se diz 'eu quero sorvete' em inglês?", "i want ice cream"),
    ("Como se diz 'homen' em inglês?", "man")
]

mensagens_acerto = [
    "😋 Boa!",
    "🗿 Tá voando na direção certa!",
    "😎 Acertou em cheio!"
]

mensagens_erro = [
    "😭 O inglês saiu correndo pela janela e chegou o alien...",
    "💀 O dicionário se desesperou com seu inglês...",
    "😥 Essa resposta foi tomar sol em outro país..."
]

pergunta, resposta_correta = random.choice(perguntas)

print(pergunta)
print("🎤 Fale agora...")

recording = sd.rec(
  int(duration * sample_rate), # o número de amostras a serem registradas
  samplerate=sample_rate,      # taxa de amostras
  channels=1,                  # 1 significa gravação mono
  dtype="int16")               # tipo de dados para as amostras registradas
sd.wait()  # aguardando o término da gravação

wav.write("output.wav", sample_rate, recording)
print("Gravação concluída, estou reconhecendo...")

recognizer = sr.Recognizer()

with sr.AudioFile("output.wav") as source:
    audio = recognizer.record(source)

try:
    translator = Translator()
    text = recognizer.recognize_google(audio, language="pt-BR")
    print("Você disse:", text)
    
    translator = Translator()
    translated = translator.translate(text, dest='en')  # O 'en' aqui é um código para inglês
    print("🌍 Tradução para o inglês:", translated.text)
    
    resposta_usuario = translated.text.lower()
    if resposta_usuario == resposta_correta:
        nota = 10
    else:
        nota = 0

    print(f"📊 Nota: {nota}/10")

    if nota == 0:
        print(random.choice(mensagens_erro))
        print("✅ Resposta correta:", resposta_correta)
    else:
        print(random.choice(mensagens_acerto))
          
except sr.UnknownValueError:             # - se o Google não conseguiu entender a fala devido a ruídos ou silêncio
    print("A fala não pôde ser reconhecida.")
except sr.RequestError as e:             # - se não houver conexão com a Internet ou a API estiver indisponível
    print(f"Service error: {e}")





