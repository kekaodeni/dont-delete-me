const chapters = [[0,"Prologue","片头"],
  [288,"The recycle bin","桌面大逃亡"],
  [1008,"Close call","命令行"],
  [1488,"A coat of paint","月下画板"],
  [2088,"Broken reference","电子表格"],
  [2688,"One millimetre","一毫米"],
  [3528,"Time remaining","下载中"],
  [4248,"Hide layer","图层 副本 3"],
  [4728,"Missing semicolon","编辑器"],
  [5208,"Two branches","两条分支"],
  [5928,"Midnight","午夜桌面"]];
const get = id => document.getElementById(id);
const movie=get("movie"), start=get("start"), list=get("list");
const pad = n => String(n).padStart(2,"0");
const time = frame => pad(Math.floor(frame/3600))+":"+pad(Math.floor(frame/60)%60)+"."+Math.floor(frame%60/6);
const params = new URLSearchParams(location.search);
let lang = (params.get("lang")||navigator.language).toLowerCase().startsWith('zh')?2:1;
let active=-1, pending=null;
function mark(i) {
  if(i===active)return;
  active=i;
  const row=list.children[i];
  for(const b of list.children) b.removeAttribute('aria-current');
  row.setAttribute('aria-current','true');
  get("number").textContent=pad(i)+" / 10";
  get("which").textContent=pad(i)+"　"+chapters[i][lang];
  if(row.offsetLeft<list.scrollLeft||row.offsetLeft+row.offsetWidth>list.scrollLeft+list.clientWidth)
    list.scrollLeft=row.offsetLeft-list.clientWidth/2+row.offsetWidth/2;
  if(row.offsetTop<list.scrollTop||row.offsetTop+row.offsetHeight>list.scrollTop+list.clientHeight)
    list.scrollTop=row.offsetTop-list.clientHeight/2+row.offsetHeight/2;
}
function tick(){
  const frame=Math.floor(movie.currentTime*60+.0001);
  let i=0;
  while(i+1<chapters.length&&chapters[i+1][0]<=frame)i++;
  if(pending===null)mark(i);
}
function translate(){
  document.documentElement.lang=lang===1?'en':'zh-CN';
  get("lang").textContent=lang===1?"简体中文":"English";
  document.querySelectorAll("[data-en]").forEach(el=>el.textContent=lang===1?el.dataset.en:el.dataset.zh);
  chapters.forEach((c,i)=>list.children[i].querySelector("b").textContent=c[lang]);
  active=-1;
  tick();
}
function seek(){
  if(pending===null)return;
  movie.currentTime=pending/60;
  pending=null;
}
function play(i){
  get("error").hidden=true;
  movie.controls=true;
  start.hidden=true;
  if(i!==undefined){
    pending=chapters[i][0];
    mark(i);
    if(movie.readyState>=1)seek();
  }
  if(movie.error) movie.load();
  movie.play().catch(e=>{
    if(e.name!=="AbortError"){
      start.hidden=false;
      get("error").hidden=false;
    }
  });
}
chapters.forEach(([frame],i)=>{
  const row=document.createElement("button");
  row.innerHTML='<img alt="" width="96" height="60" src="./assets/'+pad(i)+'.jpg"><span><b></b><time>'+time(frame)+'</time></span>';
  row.onclick=()=>play(i);
  list.appendChild(row);
});
get("lang").onclick=()=>{lang=3-lang;translate()};
movie.controls=false;
movie.addEventListener("loadedmetadata",seek);
movie.addEventListener("timeupdate",tick);
movie.addEventListener("seeked",tick);
movie.addEventListener("error",()=>get("error").hidden=false);
movie.addEventListener("play",()=>{start.hidden=true;movie.controls=true});
movie.addEventListener("ended",()=>{start.hidden=false;movie.controls=false});
movie.addEventListener("click",()=>{if(!movie.controls) play(0)});
start.onclick=()=>play(0);
document.addEventListener("keydown",e=>{
  if(e.code!=="Space"||e.target!==document.body)return;
  e.preventDefault();
  if(movie.paused)play();else movie.pause();
});
translate();
