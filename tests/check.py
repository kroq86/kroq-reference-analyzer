"""Generate a REAPER EEL check and a stereo WAV fixture in an empty destination."""
from math import pi, sin
from pathlib import Path
import struct
import sys
import wave

RATE = 48000
SECONDS = 4
MAX_SOURCE_BYTES = 64000
SOURCE = Path(__file__).resolve().parents[1] / "KROQ_Reference_Analyzer.jsfx"


def build(destination):
    """Read the shipped DSP, write a bounded tone and a standalone arithmetic check."""
    with SOURCE.open(encoding="utf-8") as stream:
        src = stream.read(MAX_SOURCE_BYTES + 1)
    assert len(src) <= MAX_SOURCE_BYTES
    assert src.count("@sample") == 1 and src.count("@serialize") == 1
    core = src[src.index("ring=65536;"):src.index("// Publish an even sequence")]
    assert "function analyze(" in core and "function configure(" in core
    destination.mkdir(exist_ok=True)
    with (destination / "meter.eel").open("x", encoding="utf-8") as out:
        out.write(core)
        out.write(r'''
get_action_context(#path,sec,cmd,mode,res,val);
strcat(#path,".log");
f=fopen(#path,"w");
rate=48000;
l.configure(rate);r.configure(rate);meter.resetstats();
i=0;
loop(144000,
  x=0.1*sin(2*$pi*i/48);
  meter.feed(x,x*0.5,l.step(x),r.step(x*0.5));
  i+=1;
);
meter.report(meters);
n=16384;hann(window,n);i=0;
loop(n,
  fa[i]=window[i]*sin(2*$pi*i/48);
  fb[i]=-fa[i];
  i+=1;
);
count=analyze(n,rate,fresh,fa,fb,sums);
best=0;i=0;total=0;
loop(count,
  total+=base[i];
  fresh[i]>fresh[best] ? best=i;
  i+=1;
);
ok=count==28 && best==15 && abs(total-1)<0.000001 &&
   abs(meters[0]+22.03)<0.02 && abs(meters[1]-10*log10(3.2))<0.001 &&
   abs(meters[2]+20*log10(3))<0.001;
fprintf(f,"%s LUFS %.4f crest %.4f S/M %.4f band %d count %d\n",
        ok ? "PASS" : "FAIL",meters[0],meters[1],meters[2],best,count);
controlpass(1,0,rate);
armed=passState==1 && whole.samples==0;
controlpass(0,1,rate);
i=0;
loop(96000,
  x=(i<48000 ? .1 : .01)*sin(2*$pi*i/48);
  addpair(x,x*.5);
  i+=1;
);
controlpass(0,2,rate);
paused=passState==2 && whole.samples==96000;
controlpass(2,1,rate);
whole.report(meters);
expected=-22.034535+10*log10(.505);
captured=passState==3 && passFrames==6 && whole.samples==96000 &&
  abs(meters[0]-expected)<.02 && abs(meters[1]-10*log10(3.2/.505))<.001 &&
  abs(meters[2]+20*log10(3))<.001 && passBands[15]>0;
controlpass(2,0,rate);
frozen=passState==3 && passFrames==6 && whole.samples==96000;
controlpass(1,1,rate);
restart=passState==2 && whole.samples==0 && passBands[15]==0;
addpair(.1,.1);
controlpass(0,1,44100);
invalidated=passState==4 && whole.samples==0;
controlpass(1,1,96000);
loop(32768,addpair(0,0););
controlpass(0,0,96000);
silent=passState==3 && passFrames==1 && whole.samples==32768 && passBands[15]==0;
controlpass(3,0,96000);
empty=passState==0 && whole.samples==0 && passFrames==0;
passOK=armed && paused && captured && frozen && restart && invalidated && silent && empty;
fprintf(f,"%s capture LUFS %.4f crest %.4f S/M %.4f  checks %d%d%d%d%d%d%d%d\n",
  passOK ? "PASS" : "FAIL",meters[0],meters[1],meters[2],armed,paused,captured,frozen,restart,invalidated,silent,empty);
fclose(f);
defer("");
''')
    with (destination / "tone.wav").open("xb") as raw:
        with wave.open(raw, "wb") as wav:
            wav.setparams((2, 2, RATE, SECONDS * RATE, "NONE", "PCM"))
            cycle = b"".join(struct.pack("<hh", round(3276.8 * sin(2*pi*i/48)),
                                         round(1638.4 * sin(2*pi*i/48))) for i in range(48))
            wav.writeframes(cycle * (SECONDS * RATE // 48))


if __name__ == "__main__":
    build(Path(sys.argv[1]))
