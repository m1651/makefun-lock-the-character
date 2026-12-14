"""Write one reusable AI video formula that locks character, voice and finish."""

import os

LINES = [
    "Pip: teal bob,amber eyes,cream scarf,rust coat,3-head.",
    "1 Reference sheet: front/side/back,6 expressions,4 poses,palette hexes=REF. Paste identity anchors verbatim: face,hair parting,eyes,scarf knot,buttons,proportions.",
    "2 Shot template: [REF+anchors][action/pose][camera lens/angle/move][light dir/temp][style]; Neg: new face/hair/outfit,extra fingers,morphing,text. 1 action/3-5s.",
    "3 Continuity: fixed seed,ref-image/char-ID .8-1.0,LoRA/adapter if any; lock wardrobe/props/background; N end frame=N+1 start,match eyeline; 1 variable/retry.",
    "4 Sound: one voice profile cloned(age/accent/pitch/150wpm),reused; dialogue one session,<=12 words/shot,.3s pauses; lip-sync final audio,check plosives; ambience-24/music-18dB ducked,SFX on action.",
    "5 Finish: best take; deflicker/denoise,inpaint hands/eyes; interp. 24fps; upscale 2x last; export 1080x1920/16:9 H.264 12-16Mbps,-14LUFS.",
    "6 Fix: drift>ref up,motion down; outfit>restate anchors; flicker>denoise first; lips>shorten,re-sync; style>same tag+seed.",
]


def build_formula():
    """Join the numbered steps into the single entry text (997 chars)."""
    text = "\n".join(LINES)
    assert text.strip(), "formula must not be blank"
    return text


def main():
    text = build_formula()
    assert 1 <= len(text) <= 1000, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
