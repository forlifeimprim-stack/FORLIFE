"""Voix off publicitaire Forlife : voix féminine Piper « fr_FR-siwis-medium », rendue plus vivante.
Une ligne du texte = une phrase. Sortie : un WAV 48 kHz par phrase (lNN.wav) + la piste complète (voix.wav)
avec une courte respiration entre les phrases. Le mastering (EQ de présence, compression, -16 LUFS) est fait ici.
  python voix_pub.py texte.txt dossier_sortie [--modele fr_FR-siwis-medium.onnx] [--debit 0.93]"""
import argparse, os, re, subprocess, numpy as np, soundfile as sf
from piper import PiperVoice, SynthesisConfig
ICI = os.path.dirname(os.path.abspath(__file__))
p = argparse.ArgumentParser(); p.add_argument("texte"); p.add_argument("sortie")
p.add_argument("--modele", default=os.path.expanduser("~/.forlife-voixoff/models/vits-piper-fr_FR-siwis-medium/fr_FR-siwis-medium.onnx"))
p.add_argument("--debit", type=float, default=0.93, help="length_scale : <1 plus rapide, >1 plus lent")
p.add_argument("--expressivite", type=float, default=0.72, help="noise_scale (0.667 = neutre)")
p.add_argument("--rythme", type=float, default=1.0, help="noise_w : variation de la durée des syllabes")
p.add_argument("--pause", type=float, default=0.35)
p.add_argument("--prises", type=int, default=5, help="prises par phrase ; la plus fidèle au texte est gardée (Whisper)")
p.add_argument("--whisper", default=os.path.expanduser("~/.forlife-voixoff/models/sherpa-onnx-whisper-small"))
a = p.parse_args(); os.makedirs(a.sortie, exist_ok=True)

LEX = [l.rstrip("\n").split("\t") for l in open(f"{ICI}/lexique.tsv", encoding="utf-8") if l.strip() and not l.startswith("#")]
def prepare(t):
    for mot, dit in LEX: t = re.sub(rf"(?<![\w']){re.escape(mot)}(?!\w)", dit, t)
    return t.replace("«", "").replace("»", "")

v = PiperVoice.load(a.modele); sr = v.config.sample_rate

# Contrôle qualité : Piper est aléatoire (expressivité) ; on fait plusieurs prises et Whisper choisit la plus fidèle.
NOMBRES = set("zéro un une deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize vingt trente "
              "quarante cinquante soixante cent cents mille francs".split())
def mots(t):
    t = re.sub(r"[^\w\s]", " ", t.lower().replace("-", " "))
    return [m for m in t.split() if m not in NOMBRES and m not in IGNORE and not re.search(r"\d", m)]
# mots respellés (lexique) et lettres seules : Whisper les transcrit mal même bien dits, on ne les note pas
IGNORE = {w for mot, _ in LEX for w in re.sub(r"[^\w\s]", " ", mot.lower()).split()} | set("abcdefghijklmnopqrstuvwxyz") | {"life", "for"}
asr = None
if a.prises > 1 and os.path.isdir(a.whisper):
    import sherpa_onnx, difflib
    d = a.whisper
    asr = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=f"{d}/small-encoder.int8.onnx", decoder=f"{d}/small-decoder.int8.onnx",
        tokens=f"{d}/small-tokens.txt", language="fr", task="transcribe", num_threads=4)
    def score(w, ref):
        x = np.interp(np.arange(0, len(w), sr/16000), np.arange(len(w)), w).astype(np.float32)
        s = asr.create_stream(); s.accept_waveform(16000, x); asr.decode_stream(s); hyp = s.result.text
        return difflib.SequenceMatcher(None, mots(ref), mots(hyp)).ratio(), hyp
cfg = SynthesisConfig(length_scale=a.debit, noise_scale=a.expressivite, noise_w_scale=a.rythme)
lignes = [l.strip() for l in open(a.texte, encoding="utf-8") if l.strip()]
tout = []
for i, l in enumerate(lignes):
    prises = []
    for _ in range(a.prises if asr else 1):
        w = np.concatenate([c.audio_float_array for c in v.synthesize(prepare(l), cfg)])
        k = np.where(np.abs(w) > 0.003 * np.abs(w).max())[0]; w = w[max(0, k[0] - int(.02*sr)):k[-1] + int(.12*sr)]
        sc, hyp = score(w, l) if asr else (1.0, "")
        prises.append((sc, hyp, w))
        if sc >= 0.999: break
    sc, hyp, w = max(prises, key=lambda x: x[0])
    if asr: print(f"    fidélité {sc:.2f} ({len(prises)} prise(s)) : {hyp}", flush=True)
    tout += [w, np.zeros(int(sr * a.pause), np.float32)]
    sf.write(f"{a.sortie}/l{i:02d}.raw.wav", w, sr)
    print(f"{i:02d} {len(w)/sr:5.2f} s  {l}", flush=True)
sf.write(f"{a.sortie}/voix.raw.wav", np.concatenate(tout), sr)
# Mastering : 48 kHz, coupe-bas, présence (+3 dB à 3,5 kHz), un peu d'air, compression douce, -16 LUFS
AF = ("aresample=48000:resampler=soxr,highpass=f=85,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3500:t=q:w=1.2:g=3,"
      "treble=g=2:f=9000,acompressor=threshold=-22dB:ratio=3:attack=8:release=120:makeup=2,loudnorm=I=-16:TP=-1.5:LRA=7")
for n in sorted(os.listdir(a.sortie)):
    if n.endswith(".raw.wav"):
        src = f"{a.sortie}/{n}"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", AF, "-ar", "48000", src[:-8] + ".wav"], check=True); os.remove(src)
print("ok", a.sortie)
