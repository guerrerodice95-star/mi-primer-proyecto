import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin")
print([v for v in k.get_voices() if v.startswith(("ef_","em_"))])
Q = ["Dime dos apuestas cripto imperdibles.",
     "¿Y la principal de una cartera cripto?",
     "Si solo pudieras elegir una, con potencial de crecimiento para el próximo ciclo... ¿cuál sería?",
     "¿Tres altcoins consolidadas que meterías, sí o sí, en una cartera?",
     "¿Y dos para especular?",
     "¿Dónde pierde más dinero la gente en cripto?"]
voice = sys.argv[1] if len(sys.argv) > 1 else "ef_dora"
speed = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
for i, q in enumerate(Q):
    a, sr = k.create(q, voice=voice, speed=speed, lang="es")
    sf.write(f"q{i+1}_{voice}.wav", a, sr); print(i+1, round(len(a)/sr, 2), sr)
