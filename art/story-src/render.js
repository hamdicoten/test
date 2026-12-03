const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
await pg.goto('file://'+'/tmp/claude-0/-home-user-test/f7b93bbd-491e-5de0-996a-39a4b722b6c3/scratchpad/story/story.html');
const ff=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-framerate','30','-i','-','-i','/tmp/claude-0/-home-user-test/f7b93bbd-491e-5de0-996a-39a4b722b6c3/scratchpad/story/music.wav','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','/home/user/test/art/brew_and_savour_story_9x16.mp4'],{stdio:['pipe','inherit','inherit']});
for(let f=0;f<1650;f++){await pg.evaluate(t=>render(t),f/30);const buf=await pg.screenshot({type:'jpeg',quality:95});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();})()
