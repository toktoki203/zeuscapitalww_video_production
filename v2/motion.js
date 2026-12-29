// Coordinates are in 1080 x 1920 design pixels.
const W='#f3f7f6',G='#ffcf69',M='#93a7ac',U='#2edbbb',R='#ff6479',A='#18272d';
const clamp=x=>Math.max(0,Math.min(1,x)), ease=x=>1-(1-clamp(x))**3;
function box(x,y,w,h,c,r=0){g.beginPath();g.roundRect(x,y,w,h,r);g.fillStyle=c;g.fill()}
function txt(s,x,y,size,c=W,a='left',max=870){
 g.fillStyle=c;g.textAlign=a;g.font='bold '+size+'px "DejaVu Sans",Arial,sans-serif';g.fillText(String(s),x,y,max)
}
function line(x,y,X,Y,c,w=3){g.beginPath();g.moveTo(x,y);g.lineTo(X,Y);g.strokeStyle=c;g.lineWidth=w;g.stroke()}
function arc(x,y,r,a,b,c,w){g.beginPath();g.arc(x,y,r,a,b);g.lineWidth=w;g.strokeStyle=c;g.stroke()}
const TAU=2*Math.PI,sign=v=>v>0?'+'+v:String(v);
function point(x,y,c,t){arc(x,y,17+6*Math.sin(t*6),0,TAU,c+'66',5);arc(x,y,5,0,TAU,c,9)}
function chip(x,y,w,s,c){box(x,y,w,72,A,15);box(x,y+13,5,46,c,2);txt(s,x+20,y+47,31,c,'left',w-35)}
function draw(t){
 const i=Math.max(0,P.scenes.findLastIndex(s=>s.start<=t)),s=P.scenes[i],dt=t-s.start,u=clamp(dt/(s.end-s.start)),p=ease(dt/.35);
 const vals=P.trades, plus=vals.filter(v=>v>0), minus=vals.filter(v=>v<0),sum=a=>a.reduce((x,y)=>x+y,0);
 const win=sum(plus),loss=sum(minus),net=win+loss,n=vals.length;
 const bg=g.createRadialGradient(460,830,20,460,830,1100);bg.addColorStop(0,'#11262b');bg.addColorStop(1,'#060a0e');g.fillStyle=bg;g.fillRect(0,0,1080,1920);
 for(let j=0;j<65;j++)box((j*727)%1080,(j*241+8*t)%1920,3,3,'#b2e2db24');
 txt('ZEUSCAPITALWW',74,147,35,G);txt('MÔ PHỎNG',939,147,28,M,'right');
 line(74,187,940,187,'#304044',2);
 g.save();g.translate(0,18*(1-p));txt(s.title,74,316,63,W,'left',873);
 g.restore();
 const X=509,Y=865;
 const role=P.actors?.[s.fx];
 if(s.fx==='week')week(u,P.days);
 else if(s.fx==='ledger')ledger(u,vals);
 else if(s.fx==='end'&&role)recap(dt,win,loss);
 else if(s.fx==='score'){
  const k=Math.min(n,Math.floor(u*1.9*n)+1);
  txt(plus.length+' / '+n,X,665,216,U,'center');txt('LỆNH THẮNG',X,745,39,M,'center');
  vals.forEach((v,j)=>{const x=88+j*840/n;box(x,860,740/n,148,j<k?(v>0?U:R):A,14);if(j<k)txt(v>0?'✓':'×',x+370/n,959,48,'#08151a','center')});
  if(u>.43){g.globalAlpha=ease((u-.43)*7);txt(net<0?'VẪN LỖ?':'KẾT QUẢ?',X,1230,100,R,'center');g.globalAlpha=1}
 }else if(s.fx==='clock'){
  const [a,b]=P.hours,h=a+(b-a)*ease((u-.13)/.67),ang=h*TAU/12-Math.PI/2;
  chip(80,391,393,'XAUUSD   /   VÀNG',G);chip(495,391,433,'GIỜ VIỆT NAM',U);
  arc(X,Y,290,0,TAU,A,38);arc(X,Y,290,a*TAU/12-Math.PI/2,ang,G,34);
  for(let j=1;j<=12;j++){let q=j*TAU/12-Math.PI/2;txt(j,X+234*Math.cos(q),Y+234*Math.sin(q)+14,39,W,'center')}
  for(const [q,l,c] of [[ang,157,G],[h*TAU-Math.PI/2,195,W]])line(X,Y,X+l*Math.cos(q),Y+l*Math.sin(q),c,9);
  point(X,Y,G,t);txt(String(a).padStart(2,'0')+':00   →   '+String(b).padStart(2,'0')+':00',X,1330,63,G,'center')
 }else if(s.fx==='calendar'){
  let k=Math.min(P.months.length,1+Math.floor(u*1.32*P.months.length));
  for(let j=1;j<=12;j++){const q=(j-1)*TAU/12-Math.PI/2,active=P.months.slice(0,k).includes(j);
   arc(X,Y,310,q-.238,q+.238,active?G:A,95);txt('T'+j,X+310*Math.cos(q),Y+310*Math.sin(q)+12,32,active?'#0d1819':M,'center')}
  txt(k,X,Y+30,142,W,'center');txt('LỆNH',X,Y+103,38,M,'center')
 }else if(['chart','risk'].includes(s.fx)){
  const risk=s.fx==='risk',bars=risk?P.lossBars:P.bars,entry=bars[3][3],out=risk?bars.at(-1)[2]:bars[4][3],col=risk?R:U;
  const base=entry-5,y=v=>1190-(v-base)*83,x=j=>130+j*82;
  chip(76,392,386,'MUA   '+entry,G);if(u>.57)chip(486,392,443,'THOÁT   '+out,col);
  for(let v=base;v<=base+8;v+=2){line(74,y(v),850,y(v),'#304347',2);txt(v,945,y(v)+10,28,M,'right')}
  const progress=clamp((u-.27)/.47),len=risk?bars.length:5;
  box(x(3),Math.min(y(entry),y(out)),(835-x(3))*progress,Math.abs(y(entry)-y(out)),col+'22');
  bars.slice(0,len).forEach(([o,h,l,c],j)=>{
   let alpha=j<=3?1:ease(progress*(len-4)-(j-4));g.globalAlpha=alpha;
   let color=c>=o?U:R;line(x(j),y(h),x(j),y(l),color,5);box(x(j)-22,y(Math.max(o,c)),44,Math.abs(y(c)-y(o)),color,3)
  });g.globalAlpha=1;
  line(x(3),y(entry),x(3)+445*ease(u*5),y(entry),G);point(x(3),y(entry),G,t);
  if(progress>.85){line(x(len-1),y(out),838,y(out),col,4);point(x(len-1),y(out),col,t);
   txt(sign(out-entry)+' ĐƠN VỊ',X,1360,66,col,'center')}
 }else if(s.fx==='compare'){
  const a=win/plus.length,b=-loss/minus.length;
  txt('1 LẦN LỖ',80,548,39,R);box(80,600,844*ease(u*3),132,R,16);
  txt('−'+b,X,690,70,'#1b1016','center');
  txt('LỆNH THẮNG BÙ LẠI',80,890,39,U);
  for(let j=0;j<b/a;j++){let w=844/(b/a),v=ease((u-.29)*10-j);box(80+j*w,941,w-9,132*v,U,14);if(v>.8)txt('+'+a,75+(j+.5)*w,1027,50,'#091818','center')}
  if(role)presenter(role,dt-.29*(s.end-s.start),241,1400,282);
  if(u>.77)txt('VỀ HÒA VỐN',role?661:X,1265,57,G,'center')
 }else if(s.fx==='columns'){
  const k=clamp(u*1.12),z=836;
  chip(80,396,385,plus.length+' THẮNG    '+sign(win),U);
  if(u>.47)chip(492,396,444,minus.length+' THUA    '+loss,R);
  line(80,z,930,z,M);
  vals.forEach((v,j)=>{let h=v*79*ease((k-(v>0?0:.49))*4-j*.095),x=92+j*84;
   box(x,Math.min(z,z-h),59,Math.abs(h),v>0?U:R,6);
   if(Math.abs(h)>10)txt(sign(v),x+29,z-h+(v>0?-20:44),32,v>0?U:R,'center');
   txt('T'+P.months[j],x+29,1370,27,M,'center')
  })
 }else if(s.fx==='equity'){
  const a=[0];for(const v of vals)a.push(a.at(-1)+v);
  const lo=Math.min(-3,...a),hi=Math.max(5,...a),x=j=>92+j*81,y=v=>1225-624*(v-lo)/(hi-lo);let h=n*clamp((u-.035)/.72);
  for(let j=lo;j<=hi;j+=Math.ceil((hi-lo)/14)){line(80,y(j),910,y(j),j===0?M:'#25373e',2);txt(j,960,y(j)+8,26,M,'right')}
  let current=0;
  for(let j=0;j<h;j++){const f=Math.min(1,h-j);current=a[j]+vals[j]*f;line(x(j),y(a[j]),x(j+f),y(current),vals[j]>0?U:R,9)}
  point(x(h),y(current),G,t);txt(sign(+current.toFixed(1)),X,526,125,current>=0?U:R,'center');
  txt('LỆNH '+Math.floor(h)+' / '+n+'    •    CHƯA TRỪ PHÍ',X,1360,35,M,'center')
 }else{
  let end=s.fx==='end';
  for(const [j,title,v,c] of [[0,'LỜI TRUNG BÌNH',win/plus.length,U],[1,'LỖ TRUNG BÌNH',loss/minus.length,R]]){
   g.globalAlpha=end?1:ease((u-.32*j)*5);box(76,492+j*221,858,193,A,25);txt(title,113,603+j*221,38,M);txt(sign(v),888,625+j*221,94,c,'right');g.globalAlpha=1}
  if(end||u>.65){txt(win+' − '+Math.abs(loss)+' = '+net,X,1137,99,G,'center');txt('TỔNG LÃI LỖ TRƯỚC PHÍ',X,1224,35,M,'center')}
 }
 if(role&&['risk','chart'].includes(s.fx)&&u>.57)presenter(role,dt-.57*(s.end-s.start),202,1410,188);
 const cap=s.captions.find(v=>dt<v.end)||s.captions.at(-1);
 cap.lines.forEach((row,j)=>{let width=0;g.font='bold 46px "DejaVu Sans",Arial,sans-serif';for(const w of row)width+=g.measureText(w.text+' ').width;
 let x=X-width/2;for(const w of row){txt(w.text,x,1495+j*64,46,dt>=w.time?W:'#829498');x+=g.measureText(w.text+' ').width}});
 txt('Nội dung giáo dục  •  Không phải lời khuyên đầu tư',74,1724,28,M);
 line(74,1780,940,1780,A,6);line(74,1780,74+866*t/P.duration,1780,G,6)
}
