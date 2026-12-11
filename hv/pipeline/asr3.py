import sys,subprocess,re,numpy as np,sherpa_onnx
M='/tmp/sherpa-onnx-whisper-base/'
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=M+'base-encoder.int8.onnx',decoder=M+'base-decoder.int8.onnx',tokens=M+'base-tokens.txt',language='tr',task='transcribe',num_threads=2)
f=sys.argv[1]; mn=float(sys.argv[2]) if len(sys.argv)>2 else 5
raw=subprocess.run(f"ffmpeg -v error -i {f} -ac 1 -ar 16000 -f s16le -",shell=True,capture_output=True).stdout
x=np.frombuffer(raw,np.int16).astype(np.float32)/32768; T=len(x)/16000
o=subprocess.run(f"ffmpeg -hide_banner -i {f} -af silencedetect=n=-35dB:d=0.25 -f null -",shell=True,capture_output=True,text=True).stderr
S=[float(a) for a in re.findall(r"silence_start: ([0-9.]+)",o)];E=[float(a) for a in re.findall(r"silence_end: ([0-9.]+)",o)]
cuts=[(a+b)/2 for a,b in zip(S,E)]+[T]
segs=[];s=0
for c in cuts:
    if c-s>=mn or c==T: 
        if c>s: segs.append((s,c)); s=c
S2=[]
for a,b in segs:
    n=int((b-a)//10)+1 if b-a>12 else 1
    for i in range(n): S2.append((a+(b-a)*i/n,a+(b-a)*(i+1)/n))
for a,b in S2:
    st=rec.create_stream(); st.accept_waveform(16000,x[int(a*16000):int(b*16000)]); rec.decode_stream(st)
    print(f"{a:7.1f}-{b:7.1f} | {st.result.text.strip()}",flush=True)
