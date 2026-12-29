// Characters use a dedicated stage. Caption, heading and price marks stay outside it.
function presenter(role,dt,cx,base,height){
 const img=cast[role];
 const f=ease(dt/.33),h=height*(.91+.09*f),w=h*img.width/img.height;
 g.save();g.globalAlpha=f;
 g.drawImage(img,cx-w/2,base-h+54*(1-f),w,h);
 g.restore()
}
function recap(dt,wins,losses){
 const k=ease(dt/.58),v=wins+losses;
 arc(513,776,287,-Math.PI/2,TAU*k-Math.PI/2,'#514328',4);
 presenter(P.actors.end,dt,513,1082,649);
 txt(wins+' − '+Math.abs(losses)+' = '+v,508,1230,93,G,'center');
 txt('TỔNG LÃI LỖ TRƯỚC PHÍ',508,1320,38,M,'center')
}
function ledger(u,steps){
 // Discrete realized results. Never show the next loss in the account.
 const k=Math.min(steps.length,Math.floor(u*1.2*steps.length)+1);
 const seen=steps.slice(0,k),total=seen.reduce((a,b)=>a+b,0);
 const scale=Math.max(1,...steps.map(Math.abs)),w=832/steps.length;
 line(86,828,921,828,M);
 seen.forEach((v,i)=>{
  const h=v*279/scale*ease((u*1.2*steps.length-i)*2),x=86+w*i;
  box(x+6,828-Math.max(0,h),w-12,Math.abs(h),v>0?U:R,8);
  txt(sign(v),x+w/2,828-h+(v>0?-20:47),40,W,'center',w-10)
 });
 chip(85,425,390,'LỆNH   '+k+' / '+steps.length,G);
 box(85,1200,838,143,A,20);txt('LŨY KẾ',119,1292,40,M);
 txt(sign(total),871,1295,72,total<0?R:U,'right')
}
function week(u,days){
 const names=['T2','T3','T4','T5','T6'];
 names.forEach((name,i)=>{
  const x=84+i*169,y=667+46*(1-ease(u*9-i*.55));
  const active=days.includes(i+2)&&u>.33+i*.08;
  box(x,y,150,218,active?G:A,16);
  txt(name,x+75,y+130,56,active?'#111':W,'center')
 });
 if(u>.75)txt('NGÀY QUAN SÁT',502,1067,48,G,'center')
}
