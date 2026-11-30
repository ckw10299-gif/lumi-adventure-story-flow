import argparse,json,subprocess
p=argparse.ArgumentParser();p.add_argument('video');p.add_argument('--seconds',type=float);a=p.parse_args()
def run(args):return subprocess.check_output(args,encoding='utf8',errors='replace')
d=json.loads(run(['ffprobe','-v','error','-count_frames','-show_entries','format=duration:stream=codec_type,duration,nb_read_frames,avg_frame_rate,width,height','-of','json',a.video]));v=next(x for x in d['streams'] if x['codec_type']=='video')
if a.seconds is not None:
 assert abs(float(v['duration'])-a.seconds)<0.05,'Video duration mismatch'
 fps=(lambda x:float(x[0])/float(x[1]))(v['avg_frame_rate'].split('/'))
 assert abs(int(v['nb_read_frames'])-round(a.seconds*fps))<=1,'Video frame count mismatch'
subprocess.run(['ffmpeg','-v','error','-i',a.video,'-f','null','-'],check=True,capture_output=True)
print(json.dumps(d,ensure_ascii=False,indent=2));print('Technical checks passed; visual/audio review still required.')
