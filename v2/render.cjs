const path=require('node:path');
const {createCanvas,loadImage}=require('@napi-rs/canvas'),fs=require('node:fs'),vm=require('node:vm'),{once}=require('node:events');
const dir=process.argv[2],P=JSON.parse(fs.readFileSync(dir+'/plan.json','utf8'));
const cast={};
const canvas=createCanvas(1080,1920),ctx=vm.createContext({P,cast,g:canvas.getContext('2d')});
vm.runInContext(fs.readFileSync(__dirname+'/motion.js','utf8'),ctx);
vm.runInContext(fs.readFileSync(__dirname+'/director.js','utf8'),ctx);
(async()=>{
 const supported=['Welcome_Wave','Pointing_Chart','Determined_Pose','Hero_ArmsCrossed','Holding_BTC','Thumbs_Up'];
 const roles=new Set(P.scenes.map(s=>P.actors?.[s.fx]).filter(Boolean));
 for(const role of roles){
  if(!supported.includes(role))throw Error('Unknown pose '+role);
  const file=path.join(process.env.ZEUS_ASSETS||path.resolve(__dirname,'../assets'),'Zeus_'+role+'.png');
  cast[role]=await loadImage(fs.readFileSync(file))
 }
 for(let i=0;i<Math.round(P.duration*30);i++){
  ctx.draw(i/30);
  if(!process.stdout.write(canvas.toBuffer('image/jpeg',94)))await once(process.stdout,'drain')
 }
})().catch(e=>{console.error(e);process.exitCode=1});
