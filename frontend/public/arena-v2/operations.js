const e=id=>document.getElementById(id);
async function read(path){
try{
const r=await fetch("/workspace-api/"+path,{headers:{Authorization:"Bearer "+e("token").value},cache:"no-store"});
if(!r.ok)throw Error("HTTP "+r.status);
e("result").textContent=JSON.stringify(await r.json(),null,2);
}catch(x){e("result").textContent=x.message;}
}
e("refresh").onclick=()=>read("operations");
e("providers").onclick=()=>read("provider-readiness");
