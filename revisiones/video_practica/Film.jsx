import React from 'react';
import {AbsoluteFill,Composition,registerRoot,useCurrentFrame} from 'remotion';
import data from './timeline.json';
const W=1120,H=630,green='#417555',mint='#a7cbb0',gold='#c38c36',red='#b84f40',ink='#233434',paper='#f7f3e9',line='#d9d7ca',grey='#4b5758';
const clamp=x=>Math.min(1,Math.max(0,x)), ease=x=>{let t=clamp(x);return t*t*(3-2*t)};
const fmt=x=>Math.abs(x).toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2});
const money=x=>(x<0?'−':'')+'S/ '+fmt(x);
const txt=(x,y,s,size=34,col=ink,anchor='start',weight=650)=><text x={x} y={y} fill={col} fontSize={size} fontWeight={weight} textAnchor={anchor} fontFamily="Segoe UI,Arial">{s}</text>;
const rect=(x,y,w,h,c,r=0)=><rect x={x} y={y} width={Math.max(w,0)} height={h} fill={c} rx={r}/>;
const stroke=(x,y,X,Y,c=ink,sw=3,dash)=><line x1={x} y1={y} x2={X} y2={Y} stroke={c} strokeWidth={sw} strokeDasharray={dash}/>;
function Sofa({x,y,s=1,c=green}){return <g transform={`translate(${x} ${y}) scale(${s})`} stroke={ink} strokeWidth="2.8" strokeLinejoin="round"><rect x="8" y="1" width="83" height="39" rx="9" fill={c}/><rect x="10" y="28" width="80" height="15" rx="4" fill={paper}/><path d="M2 25Q2 20 8 20H12Q17 20 17 26V39H82V26Q82 20 88 20H92Q98 20 98 26V50H2Z" fill={c}/><path d="M10 50V58 M89 50V58" strokeWidth="5"/></g>}
const coin=(x,y,s=1)=><g transform={`translate(${x} ${y}) scale(${s})`}><circle r="16" fill={gold} stroke={ink} strokeWidth="2"/><circle r="11" fill="none" stroke={paper} strokeWidth="1.4"/></g>;
const person=(x,y)=><g fill={green}><circle cx={x} cy={y} r="13"/><path d={`M${x-24} ${y+45}q0 -33 24 -33q24 0 24 33z`}/></g>;
const bank=(x,y)=><g transform={`translate(${x} ${y})`} fill={gold}><path d="M-33 0L0 -22L33 0Z M-29 34H29V40H-29Z"/>{[-20,0,20].map(n=><rect key={n} x={n-4} y="3" width="8" height="28"/>)}</g>;
const axis=(x,y,w)=> <g>{stroke(x,y,x+w,y,line,2)}{Array.from({length:11},(_,i)=>stroke(x+i*w/10,y,x+i*w/10,y+6,line,2))}</g>;
function Film(){
 const f=useCurrentFrame(),idx=data.scenes.findIndex(s=>f<s.end),s=data.scenes[idx],k=s.cues.findIndex(q=>f<q.end),q=s.cues[k],p=(j,d=11)=>ease((f-s.cues[j].hit)/d),show=(j)=>f>=s.cues[j].hit, name=s.name;
 const title=(str)=>txt(100,123,str,40,ink,'start',700), num=(str,c=ink)=>txt(1020,447,str,57,c,'end',650);
 let a=null;
 if(name==='own'||name==='mix'){
 const mixed=name==='mix',growth=mixed?1:p(0,19),share=mixed?p(0)*27251.17/156798.66:0;
 a=<>{title(mixed?'Alternativa mixta':'Aporte propio')}{Array.from({length:6},(_,i)=><g key={i}>{person(170+i*138,197)}{!mixed&&coin(170+i*138,263+37*growth,.7)}</g>)}{bank(975,199)}{rect(100,305,920,57,line,8)}{rect(100,305,920*(growth-share),57,green)}{rect(1020-share*920,305,share*920,57,gold)}{axis(100,373,920)}{num(mixed?(show(2)?money(156798.66):show(1)?money(129547.49):show(0)?money(27251.17):''):(show(1)?money(26133.11):show(0)?money(156798.66):''),mixed&&k===0?gold:green)}</>;
 }else if(name==='rate'){
 let n=show(2)?12*p(2,24):show(1)?1:0;
 a=<>{title('Capitalización')}{Array.from({length:12},(_,i)=>{let h=120*(1.015**(i+1)-1)/(.195618);return <g key={i}>{rect(104+i*77,340-h,52,h,line,3)}{rect(104+i*77,340-h*clamp(n-i),52,h*clamp(n-i),gold,3)}</g>})}{axis(100,352,920)}{num(show(2)?'19.56 %':show(1)?'1.5 %':show(0)?'18 %':'')}</>;
 }else if(name==='pay'){
 let remain=show(1)?1-.82*p(1,22):1;
 a=<>{title(show(3)?'Sobrecosto':'Cuotas')}{stroke(125,200,220,220,green,4)}{rect(270,187,550*985.2/1165.74*p(0),40,green,4)}{show(0)&&txt(845,219,'985.20',34,green)}{stroke(125,275,220,275,gold,4)}{rect(270,256,550*p(2),40,gold,4)}{show(2)&&txt(845,288,'1,165.74',34,gold)}{rect(270,334,550,10,line,4)}{rect(270,334,550*remain,10,green,4)}{show(3)&&num(money(6499.82),gold)}</>;
 }else if(name==='flow'){
 a=<>{[200,565,920].map((x,i)=><g opacity={.16+.84*p(i)} key={i}>{i===0?<Sofa x={x-65} y={195} s={1.35}/>:i===1?bank(x,221):person(x,210)}{txt(x,350,['FCE','FFN','FCF'][i],56,ink,'middle')}</g>)}{txt(380,344,'+',52,gold,'middle')}{txt(742,344,'=',52,gold,'middle')}</>;
 }else if(name==='hurdle'||name==='risk'){
 let risk=name==='risk',ref=risk?12+3*p(0):12*p(0),cost=risk?0:show(2)?19.56-(19.56-13.79)*p(2):19.56*p(1);
 a=<>{title(risk?'Riesgo adverso':'Rendimiento exigido')}{axis(100,349,920)}{rect(100,240,ref*44,36,green,3)}{txt(105+ref*44,269,ref.toFixed(0)+' %',32,green)}{!risk&&<>{rect(100,295,cost*44,29,gold,3)}{show(1)&&txt(108+cost*44,319,cost.toFixed(2)+' %',29,gold)}</>}{risk&&show(2)&&num(money(-41461.31),red)}</>;
 }else if(name==='van'){
 let p1=p(1),v=441834.96-1438.1*p1;
 a=<>{title(show(2)?'Aporte propio':'Valor actual neto')}{rect(100,226,920*p(0),42,green,3)}{rect(100,295,920*(v/441834.96)*p1,42,gold,3)}{stroke(1020,216,1020,352,line,2,'5 5')}{show(1)&&txt(1019,382,'−1,438.10',32,red,'end')}{show(0)&&num(money(show(2)?441834.96:v),show(2)?green:ink)}</>;
 }else if(['red','gray','green'].includes(name)){
 let gray=name==='gray',mit=name==='green',n=mit?1+23*p(0,32):gray?1+23*p(0,35):show(2)?11+2*p(2):show(1)?1+10*p(1,24):1;
 const X=m=>108+(m-1)*880/23,Y=v=>370-v*.00183;
 function path(col,c,m){let pts=data.cash.slice(0,Math.floor(m)).map((r,i)=>[X(i+1),Y(r[col])]);if(m%1&&m<24)pts.push([X(m),Y(data.cash[Math.floor(m)-1][col]*(1-m%1)+data.cash[Math.floor(m)][col]*(m%1))]);let e=pts.at(-1);return <g><polyline points={pts.map(v=>v.join(',')).join(' ')} fill="none" stroke={c} strokeWidth="5" strokeLinejoin="round"/><circle cx={e[0]} cy={e[1]} r="7" fill={c}/></g>}
 a=<>{title(mit?'Caja mitigada':gray?'Con cobertura':'Sin cobertura')}{[0,50000,100000].map(v=>stroke(100,Y(v),1020,Y(v),line,2))}{stroke(100,Y(10000),1020,Y(10000),gold,2,'6 6')}{path(0,red,gray||mit?24:n)}{(gray||mit)&&path(1,grey,mit?24:n)}{mit&&path(2,green,n)}{!gray&&!mit&&k===0&&<g>{[555,629,703,777].map(x=><Sofa key={x} x={x} y={130} s={.6}/>)}<g opacity={1-p(0)}><Sofa x={851} y={130} s={.6}/></g></g>}{gray&&k===1&&Array.from({length:24},(_,i)=>rect(108+i*35,405,24,12,i===3?green:red,3))}{txt(104,449,'M'+(Math.round(n)),29)}{num(mit?(show(1)?money(89892.37):''):gray?(show(3)?'+'+money(35.13):show(2)?money(10035.13):show(1)?'23 / 24':''):(show(2)?money(-9117.79):show(0)&&k===0?'−20 %':''),mit?green:gray?grey:red)}</>;
 }else if(name==='fund'){
 let g=p(0),b=p(1);
 a=<>{title('Crédito de cobertura')}{bank(155,228)}{rect(100,303,920,55,line,6)}{rect(100,303,920*25363.56/91863.56*g,55,gold)}{rect(354,303,920*66500/91863.56*b,55,green)}{axis(100,369,920)}{num(show(2)?money(91863.56):show(1)?money(66500):show(0)?money(25363.56):'')}</>;
 }else if(name==='term'||name==='grace'){
 let grace=name==='grace',count=grace?(show(1)?12+48*p(1,28):12*p(0)):show(2)?36+24*p(2,20):show(1)?24*p(1,15):0;
 a=<>{title(grace?'Gracia y amortización':'Plazo del crédito')}{Array.from({length:60},(_,i)=>rect(102+(i%12)*77,176+Math.floor(i/12)*33,62,22,i<count?(grace&&i<12?gold:green):line,3))}{num(grace?(show(1)?money(2994.92):show(0)?money(1837.27):''):(show(2)?'60':show(1)?'94 %':show(0)?'26.82 %':''))}</>;
 }
 return <AbsoluteFill style={{backgroundColor:paper}}><svg width={W} height={H} viewBox={'0 0 '+W+' '+H}><rect width={W} height={H} fill={paper}/>{rect(0,0,W,8,idx<7?green:red)}<Sofa x={98} y={40} s={.42} c={idx<7?mint:gold}/>{data.scenes.map((_,i)=>rect(736+i*21,55,15,4,i<=idx?(idx<7?green:red):line,2))}{a}{rect(0,482,W,148,ink)}{rect(0,482,W*(f/data.frames),3,gold)}</svg><div style={{position:'absolute',top:492,bottom:10,left:65,right:65,color:'#fff9ed',display:'flex',alignItems:'center',justifyContent:'center',font:'500 34px/1.22 Segoe UI, Arial',textAlign:'center'}}>{q.sub}</div></AbsoluteFill>;
}
registerRoot(()=> <Composition id="Kaisen" component={Film} width={W} height={H} fps={data.fps} durationInFrames={data.frames}/>);

