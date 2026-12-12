import json,subprocess,hashlib,concurrent.futures as cf
from pathlib import Path
root=Path('/mnt/data/xvi-campaign-collection');out=Path('/mnt/data/xvi-playback-video')
def go(p):
 style=p.parent.parent.name.removeprefix('XVI-stress-raw-');name='XVI-'+style+'-20min-v1';q=out/(name+'.mp4');j=out/(name+'.json')
 if j.exists():return json.loads(j.read_text())
 subprocess.run(['ffmpeg','-hide_banner','-v','error','-y','-threads','1','-i',str(p),'-filter_threads','1','-vf','scale=320:240:flags=neighbor,setsar=1','-c:v','libx264','-threads','1','-preset','veryfast','-crf','22','-pix_fmt','yuv420p','-c:a','aac','-b:a','80k','-movflags','+faststart',str(q)],check=True)
 probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_packets','-show_format','-show_streams','-of','json',str(q)]));v=next(s for s in probe['streams'] if s['codec_type']=='video');assert int(v['nb_read_packets'])==72120,(p,v['nb_read_packets']);d=dict(name=q.name,source=str(p.relative_to(root)),frames=int(v['nb_read_packets']),duration=float(probe['format']['duration']),bytes=q.stat().st_size,sha256=hashlib.sha256(q.read_bytes()).hexdigest(),notes='Convenience H264/AAC playback copy; exact RGB/PCM remain in native FFV1/FLAC raw archive.')
 j.write_text(json.dumps(d,indent=2));print('PLAYBACK_OK',d,flush=True);return d
if __name__=='__main__':
 with cf.ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(go,sorted(root.glob('*/adaptive-101/gameplay-native.mkv'))))
