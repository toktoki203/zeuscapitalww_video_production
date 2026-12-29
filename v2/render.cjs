const {createCanvas}=require('@napi-rs/canvas'),fs=require('node:fs'),vm=require('node:vm'),{once}=require('node:events');
const dir=process.argv[2],P=JSON.parse(fs.readFileSync(dir+'/plan.json','utf8'));
const canvas=createCanvas(1080,1920),ctx=vm.createContext({P,g:canvas.getContext('2d')});
vm.runInContext(fs.readFileSync(__dirname+'/motion.js','utf8'),ctx);
(async()=>{
 for(let i=0;i<Math.round(P.duration*30);i++){
  ctx.draw(i/30);
  if(!process.stdout.write(canvas.toBuffer('image/jpeg',94)))await once(process.stdout,'drain')
 }
})().catch(e=>{console.error(e);process.exitCode=1});
