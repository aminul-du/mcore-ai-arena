import React,{useState} from "react";
import {createRoot} from "react-dom/client";
import "./style.css";
function App(){
 const [token,T]=useState("");
 const [prompt,P]=useState("");
 const [name,N]=useState("Enterprise workspace");
 const [provider,V]=useState("gemini");
 const [theme,H]=useState("dark");
 const [result,R]=useState("Ready");
 const [busy,B]=useState(false);
 async function api(path,data){
  B(true);try{
   const r=await fetch("/workspace-api/"+path,{method:data?"POST":"GET",headers:{Authorization:"Bearer "+token,"Content-Type":"application/json"},body:data?JSON.stringify(data):undefined,cache:"no-store"});
   if(!r.ok)throw Error("HTTP "+r.status);
   R(JSON.stringify(await r.json(),null,2));
  }catch(e){R(e.message)}finally{B(false)}
 }
 return <div className={"shell "+theme}>
 <aside><h2>MCore AI Arena</h2><small>Enterprise Workspace v2.1</small><hr/><a href="/">Arena Runtime</a><a href="/workspace.html">Persistent Workspace</a><a href="/operations.html">Operations Center</a><button onClick={()=>api("enterprise/providers")}>Native AI Providers</button><button onClick={()=>api("enterprise/ssh")}>SSH / SFTP Policy</button><button onClick={()=>api("operations")}>Service Telemetry</button><button onClick={()=>api("jobs")}>Job Queue</button></aside>
 <main><header><div><h1>Engineering Intelligence</h1><small>Provider-neutral development console</small></div><select aria-label="Theme" value={theme} onChange={e=>H(e.target.value)}>{["dark","light","cyber","solar","contrast","auto","custom"].map(t=><option key={t}>{t}</option>)}</select></header>
 <section><label>Workspace access token</label><input id="enterprise-token" type="password" value={token} onChange={e=>T(e.target.value)} autoComplete="off"/><button onClick={()=>api("enterprise/providers")}>Connect</button></section>
 <div className="grid"><section><h2>AI Engineering</h2><label>Provider</label><select id="provider" value={provider} onChange={e=>V(e.target.value)}>{["gemini","claude","opencode","codex"].map(x=><option key={x}>{x}</option>)}</select><label>Workspace name</label><input value={name} onChange={e=>N(e.target.value)}/><label>Prompt / source editor</label><textarea id="prompt" value={prompt} onChange={e=>P(e.target.value)} rows={12}/><div className="buttons"><button disabled={busy} onClick={()=>api("enterprise/prepare",{provider,prompt})}>Prepare provider request</button><button disabled={busy} onClick={()=>api("workspaces",{name,content:prompt})}>Save workspace</button><button onClick={()=>api("workspaces")}>Load workspace list</button><button onClick={()=>api("jobs",{kind:"monitoring"})}>Run health job</button></div><p>External AI execution requires authorization.</p></section>
 <section><h2>Live Results</h2><pre id="result">{busy?"Processing":result}</pre></section></div>
 </main></div>
}
createRoot(document.getElementById("root")).render(<App/>);
