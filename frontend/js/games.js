const _pg=P.games;
P.games=()=>_pg()+`<div class="card"><h3>✂️ Ninja RPS</h3>${["🪨","📄","✂️"].map((e,i)=>`<button style="font-size:26px" data-a="rps" data-v="${i}">${e}</button>`).join(" ")}<p id="rp" class="mu">Chuno!</p></div><div class="card"><h3>🔢 Guess the Number (1-100)</h3><input id="ng" type="number" placeholder="Number"><button class="pri" data-a="ng">Guess</button><p id="ngr" class="mu"></p></div>`;
A.rps=v=>{const o=["🪨","📄","✂️"],b=Math.floor(Math.random()*3),w=(+v-b+3)%3;$("#rp").textContent=`Tum ${o[v]} vs ${o[b]} → `+(w==0?"Draw 🤝":w==1?"Jeet gaye! 🏆":"Haar gaye 😅");if(w==1)xp(3)};
let NUM=0,TRY=0;A.ng=()=>{if(!NUM){NUM=1+Math.floor(Math.random()*100);TRY=0}const g=+$("#ng").value;TRY++;const r=$("#ngr");
if(g==NUM){r.textContent=`Sahi! ${TRY} tries me 🎉`;xp(Math.max(2,12-TRY));NUM=0}else r.textContent=g<NUM?"Aur bada ⬆️":"Aur chhota ⬇️"};
