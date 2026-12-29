import subprocess as sp,glob,re,pathlib
P=pathlib.Path
def run(*a):sp.run(['../../ffmpeg.exe','-v','error','-n',*map(str,a)],check=True)
def mix(video,voice,music,dest):
 run('-i',video,'-i','../'+voice,'-i','../'+music,'-filter_complex','[1:a]loudnorm=I=-15:TP=-2:LRA=7[n];[2:a]loudnorm=I=-30:TP=-5:LRA=8,afade=t=out:st=58.5:d=1.5[m];[n][m]amix=inputs=2:normalize=0,alimiter=limit=0.94[a]','-map','0:v','-map','[a]','-c:v','copy','-ar',48000,'-c:a','aac','-b:a','192k','-metadata:s:a:0','language=eng','-t',60,'-movflags','+faststart',dest)
if __name__=='__main__':mix('../english_video.mp4','music-60s-131a1b53b3a4.wav','music-60s-01618cd2efb5.wav','01_Flecktarn.mp4')
