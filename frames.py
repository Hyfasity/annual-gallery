"""Make 4 x 5 contact sheets, or extract a full-size frame at a time in seconds."""
from pathlib import Path
import argparse, subprocess, shutil, math

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('video',type=Path)
    p.add_argument('cache',type=Path)
    p.add_argument('--at',type=float)
    a=p.parse_args()
    if not a.video.is_file() or not shutil.which('ffmpeg'):
        p.error('Provide an existing local recording and install FFmpeg.')
    a.cache.mkdir(parents=True,exist_ok=True)
    cmd=['ffmpeg','-nostdin','-hide_banner','-v','error','-n']
    if a.at is not None:
        if not math.isfinite(a.at) or a.at<0:
            p.error('Specify a nonnegative time in seconds.')
        cmd+=['-ss',str(a.at),'-i',str(a.video.resolve()),'-frames:v','1']
        dest=a.cache/f'frame-{a.at:.3f}.png'
    else:
        cmd+=['-i',str(a.video.resolve()),'-an','-vf','fps=2:start_time=0,scale=270:-2,tile=4x5:padding=4:margin=4','-q:v','3']
        dest=a.cache/'sheet-%03d.jpg'
    subprocess.run(cmd+[str(dest)],check=True)
    if not (dest if a.at is not None else a.cache/'sheet-001.jpg').exists():
        p.error('No output. Check recording length and the requested time.')

if __name__=='__main__':
    main()
