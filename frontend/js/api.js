const API=(window.GOOSHIP_API||"").replace(/\/$/,"");let TOK="";
try{TOK=localStorage.getItem("gtok")||""}catch(e){}
const call=(p,m="GET",b)=>fetch(API+p,{method:m,headers:{"Content-Type":"application/json",Authorization:TOK},body:b?JSON.stringify(b):undefined}).then(r=>r.json());
async function load(){
 try{
  const [po,lb]=await Promise.all([call("/api/posts"),call("/api/leaderboard")]);
  S.posts=po.map(p=>({id:p.id,u:p.u,a:p.a,t:p.t,l:p.l}));
  BOTS.length=0;lb.forEach(u=>{if(!S.user||u.name!==S.user.n)BOTS.push([u.name,u.avatar,u.xp])});
  if(TOK){const f=await call("/api/friends");S.fr=f.friends;S.pend=f.pending;S.sent=f.sent}
 }catch(e){toast("Server se connect nahi hua")}
 R();
}
if(API){
 A.reg=async()=>{const n=$("#un").value.trim(),pw=$("#pw").value;if(!n||pw.length<4)return toast("Username + 4+ char password");
  const r=await call("/api/login","POST",{name:n,password:pw,avatar:$("#av").value});
  if(r.error)return toast(r.error);TOK=r.token;try{localStorage.setItem("gtok",TOK)}catch(e){}
  S.user={n,a:$("#av").value,b:r.bio||""};S.xp=r.xp;save();load()};
 A.post=async()=>{const t=$("#pt").value.trim();if(!t)return;await call("/api/posts","POST",{text:t});S.xp+=5;load()};
 A.like=async v=>{await call("/api/posts/"+S.posts[v].id+"/like","POST");load()};
 A.fq=async v=>{await call("/api/friends/request","POST",{name:v});load()};
 A.acc=async v=>{await call("/api/friends/accept","POST",{name:v});load()};
 A.bio=async()=>{S.user.b=$("#bio").value;await call("/api/me","PUT",{bio:S.user.b});toast("Saved ✔")};
 A.out=()=>{TOK="";try{localStorage.removeItem("gtok")}catch(e){}S.user=null;save();R()};
 (async()=>{if(TOK){const m=await call("/api/me").catch(()=>({}));if(m.name){S.user={n:m.name,a:m.avatar,b:m.bio};S.xp=m.xp}else TOK=""}load()})();
}
