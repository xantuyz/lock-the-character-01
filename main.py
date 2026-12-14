import os
import sys

ENTRY = """CHAR=Pippa,9,round face,mole left cheek,black bob,red ribbon,mustard coat,teal boots,palette mustard/teal/coral,4-head,brass key on cord.
1 REF front/side/back,face close-up,grin/frown/gasp,outfit;reuse sheet,CHAR verbatim,never re-describe;change1/shot.
2 SHOT [CHAR][ACTION verb+obj][CAM medium,push-in][LIGHT key upper-left][STYLE flat2D,thick outline][NEG text,watermark,bad/extra fingers];5s,16:9.
3 LOCK seed 4217,log/shot;ref wt.8;LoRA/adapter pippa_k7,20imgs,wt.7;wardrobe/prop/bg fixed unless listed;last frame N=first ref N+1;check drift/4,regen if mole/ribbon moves.
4 VOICE profile+sample girl9,bright,lisp,150wpm;lines first,<=12w/5s;lip-sync front only,long=back view;ambience loop/location;music90bpm -12dB under voice;SFX cued to action;-14LUFS.
5 FINISH pick take,deflicker,inpaint artifacts,regen drift;interp 12-24fps;upscale720>1080p last;MP4 H264 16Mbps AAC48k.
6 FIX drift>ref up+regen;outfit>restate CHAR;lips>shorten+front;flicker>deflicker first;hands>hide w/prop.
"""


def output_dir():
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
