const el=id=>document.getElementById(id);
async function api(path,method="GET",data){
  try {
    const r=await fetch("/workspace-api/"+path,{method,headers:{Authorization:"Bearer "+el("token").value,"Content-Type":"application/json"},body:data?JSON.stringify(data):undefined,cache:"no-store"});
    if(!r.ok)throw Error("HTTP "+r.status);
    const value=await r.json(); el("result").textContent=JSON.stringify(value,null,2); return value;
  }catch(e){el("result").textContent=e.message;}
}
el("connect").onclick=()=>api("workspaces");
el("save").onclick=()=>api("workspaces","POST",{name:el("name").value,content:el("content").value});
el("list").onclick=()=>api("workspaces");
el("queue").onclick=()=>api("jobs","POST",{kind:el("kind").value});
el("jobs").onclick=()=>api("jobs");
el("providers").onclick=()=>api("providers");
