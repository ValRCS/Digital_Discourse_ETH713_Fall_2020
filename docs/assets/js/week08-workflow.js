"use strict";
(function(root){
  const sources={existing:"Load permitted TXT, CSV or JSON; record provenance.",api:"Request permitted API data, save JSON, document pagination.",scraping:"Extract permitted HTML texts and metadata; save records.",manual:"Compile texts with stable IDs, source metadata and selection criteria."};
  const goals={framing:["Normalized word frequencies","KWIC and original passages","Qualitative framing and agency annotation"],vocabulary:["Language-aware tokenization","Frequencies and n-grams","Comparative vocabulary tables"],evaluation:["Define evaluation target and label scheme","Annotate or classify","Validate against independent reference annotations"],temporal:["Validate dates","Group by period","Compare normalized trends and selected texts"]};
  function plan(source,goal,llm){
    if(!Object.hasOwn(sources,source)||!Object.hasOwn(goals,goal)) throw new Error("Unknown workflow choice");
    return ["Define research question and theoretical framework.",sources[source],"Construct structured records and a DataFrame; document preprocessing.",...goals[goal],...(llm?["Optional LLM annotation: validate, record model and prompts, protect data."]:[]),"Present evidence and critically interpret original texts.","Discuss limitations, cite sources and verify reproducibility."];
  }
  if(typeof module==="object"&&module.exports){module.exports={plan};return;}
  if(!root.document)return;
  const d=root.document, el=id=>d.getElementById(id);
  if(!el("wf-source"))return;
  function choices(){return {source:el("wf-source").value,goal:el("wf-goal").value,llm:el("wf-llm").checked};}
  function build(){const c=choices();return {...c,steps:plan(c.source,c.goal,c.llm)};}
  function markdown(r){return "# My project plan\n\n"+r.steps.map((x,i)=> (i+1)+". "+x).join("\n")+"\n";}
  function render(){el("wf-result").textContent=markdown(build());}
  function download(name,content,type){const u=URL.createObjectURL(new Blob([content],{type}));const a=d.createElement("a");a.href=u;a.download=name;d.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),1000);}
  ["wf-source","wf-goal","wf-llm"].forEach(id=>el(id).addEventListener("change",render));
  el("wf-md").addEventListener("click",()=>download("project-plan.md",markdown(build()),"text/markdown"));
  el("wf-json").addEventListener("click",()=>download("project-plan.json",JSON.stringify(build(),null,2),"application/json"));
  render();
})(typeof globalThis==="object"?globalThis:this);
