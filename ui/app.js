const out=document.getElementById("out"),f=document.getElementById("f");
const esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
f.onsubmit=async e=>{e.preventDefault();const b=f.querySelector("button");b.disabled=true;
out.textContent="Ranking… the first run downloads the model.";
try{const r=await fetch("/api/screen",{method:"POST",body:new FormData(f)}),d=await r.json();
if(!r.ok)throw Error(typeof d.detail==="string"?d.detail:"Check the form values.");
out.innerHTML=d.results.map((c,i)=>`<article><h2><span>${i+1}. ${esc(c.file)}</span><span>${c.score} / 100</span></h2>
<p>${esc(c.reason)}</p>${c.matched.map(s=>`<mark>${esc(s)}</mark>`).join("")}${c.missing.map(s=>`<s>${esc(s)}</s>`).join("")}
<p><small>${esc([...c.titles,...c.education].join("; "))}</small></p></article>`).join("")+d.skipped.map(s=>`<p>Skipped ${esc(s)}</p>`).join("")}
catch(x){out.textContent=x.message}finally{b.disabled=false}}
