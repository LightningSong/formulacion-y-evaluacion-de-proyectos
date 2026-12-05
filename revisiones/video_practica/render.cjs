const {bundle}=require('@remotion/bundler');
const {renderMedia,selectComposition}=require('@remotion/renderer');
const path=require('node:path');
const {execFileSync}=require('node:child_process');
process.chdir(__dirname);
(async()=>{
 const url=await bundle({entryPoint:path.resolve('Film.jsx'),outDir:path.resolve('composicion'),publicDir:null});
 const opts={serveUrl:url,browserExecutable:'C:/Program Files/Google/Chrome/Application/chrome.exe',chromiumOptions:{disableWebSecurity:false},logLevel:'error'};
 const composition=await selectComposition({...opts,id:'Kaisen'});
 let next=0;
 await renderMedia({...opts,composition,codec:'h264',crf:19,concurrency:5,muted:true,outputLocation:'imagen.mp4',onProgress:({progress})=>{if(progress>=next){console.log(Math.round(progress*100)+'%');next+=.1}}});
 execFileSync('ffmpeg',['-hide_banner','-loglevel','error','-y','-i','imagen.mp4','-i','voz.wav','-i','capitulos.txt','-map_chapters','2','-map_metadata','2','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','128k','-movflags','+faststart','Practica_KAISEN.mp4']);
})().catch(e=>{console.error(e);process.exit(1)});
