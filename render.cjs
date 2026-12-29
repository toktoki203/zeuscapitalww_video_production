const {createCanvas}=require('@napi-rs/canvas'),fs=require('node:fs'),vm=require('node:vm'),{once}=require('node:events');
const dir=process.argv[2]||'build';
const canvas=createCanvas(1080,1920);
const source=fs.readFileSync(__dirname+'/player.html','utf8').split('<script>')[1].split('</script>')[0];
const data=JSON.parse(fs.readFileSync(dir+'/plan.json','utf8'));
const ctx=vm.createContext({document:{querySelector:s=>s==='canvas'?canvas:{}},plan:data});
vm.runInContext(source.replace('__PLAN__','plan'),ctx);
(async()=>{
 for(let i=0;i<Math.ceil(data.beats.at(-1).end*30);i++){
  ctx.draw(i/30);
  if(!process.stdout.write(canvas.toBuffer('image/jpeg',95)))await once(process.stdout,'drain');
 }
})().catch(e=>{console.error(e);process.exitCode=1});
