#!/usr/bin/env python3
"""Monte une partie du livre audio : voix sur un fond musical qui s'efface quand la voix parle.

  python3 monter_audio.py voix.mp3 musique.m4a sortie.mp3 [--debut-musique 0] [--intro 6] [--outro 6]

Déroulé : la musique ouvre seule (intro), baisse d'elle-même dès que la voix commence (compression
déclenchée par la voix), remonte dans les silences et à la fin (outro), puis s'éteint en fondu.
Mastering final à -16 LUFS, MP3 160 kbit/s, comme la chaîne voix off du projet.
"""
import argparse
import subprocess


def duree(fichier):
    sortie = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                             "-of", "csv=p=0", fichier], capture_output=True, text=True, check=True)
    return float(sortie.stdout)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("voix"); p.add_argument("musique"); p.add_argument("sortie")
    p.add_argument("--debut-musique", type=float, default=0.0, help="où commencer dans la piste musicale (s)")
    p.add_argument("--intro", type=float, default=6.0)
    p.add_argument("--outro", type=float, default=6.0)
    p.add_argument("--niveau-musique", type=float, default=0.30, help="volume du fond avant effacement")
    a = p.parse_args()

    total = a.intro + duree(a.voix) + a.outro
    retard_ms = int(a.intro * 1000)
    filtre = (
        f"[1:a]atrim=start={a.debut_musique}:duration={total},asetpts=PTS-STARTPTS,"
        f"volume={a.niveau_musique},afade=t=in:d=2.5,afade=t=out:st={total - 4}:d=4[fond];"
        f"[0:a]aresample=44100,adelay={retard_ms}|{retard_ms},apad=whole_dur={total},asplit=2[voix][declencheur];"
        # La voix commande l'effacement du fond : ratio élevé, relâche lente pour éviter le « pompage ».
        "[fond][declencheur]sidechaincompress=threshold=0.01:ratio=20:attack=30:release=1200:makeup=1[fond_efface];"
        "[voix][fond_efface]amix=inputs=2:duration=first:normalize=0,"
        "loudnorm=I=-16:TP=-1.5:LRA=9[sortie]"
    )
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.voix, "-i", a.musique,
                    "-filter_complex", filtre, "-map", "[sortie]", "-ar", "44100", "-b:a", "160k",
                    a.sortie], check=True)
    print(f"ok {a.sortie} ({total:.1f} s)")


if __name__ == "__main__":
    main()
