import subprocess,sys,os,cv2
k=sys.argv[1];n={'B':450}.get(k,360);W,H=1920,1080
r=subprocess.Popen(['ffmpeg','-v','error','-i',f'p{k}000.mp4','-f','rawvideo','-pix_fmt','yuv420p','-'],stdout=subprocess.PIPE)
o=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','9','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'm{k}.mp4'],stdin=subprocess.PIPE);c=0
for i in range(n):
    q=r.stdout.read(W*H*3//2);p=f'fx{k}/{i:03d}.png'
    if os.path.exists(p):q=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-f','rawvideo','-'],capture_output=True).stdout;c+=1
    assert len(q)==W*H*3//2;o.stdin.write(q)
o.stdin.close();o.wait();print(k,'replaced',c)
