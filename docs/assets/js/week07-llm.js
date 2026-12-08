"use strict";
// Browser-only teaching labs: local data, no inference calls.
const Week07LLM=(()=>{function validate(a,text,schema){
 const errors=[],exact=(o,keys)=>o&&typeof o==="object"&&!Array.isArray(o)&&Object.keys(o).sort().join("|")===keys.slice().sort().join("|");
 if(!exact(a,["label","annotations"]))return ["Expected exactly label and annotations"];
 if(!schema.properties.label.enum.includes(a.label))errors.push("Invalid label");
 if(!Array.isArray(a.annotations))return errors.concat("annotations must be an array");
 if(!a.annotations.length&&!["neutral","unclear"].includes(a.label))errors.push("Evaluative label needs evidence");
 const props=schema.properties.annotations.items.properties;
 for(const [i,x] of a.annotations.entries()){if(!exact(x,Object.keys(props))){errors.push(`Annotation ${i+1}: missing/extra fields`);continue;}for(const [k,s] of Object.entries(props)){if(typeof x[k]!=="string"||!x[k].trim())errors.push(`Annotation ${i+1}: ${k} must be a nonempty string`);else if(s.enum&&!s.enum.includes(x[k]))errors.push(`Annotation ${i+1}: invalid ${k}`);}if(typeof x.evidence==="string"&&x.evidence.trim()&&!text.includes(x.evidence))errors.push(`Annotation ${i+1}: quotation not found verbatim`);}
 return errors;
}
function request(model,task,text,language,format,templates,schema){
 const r={model:model.trim()||"YOUR_SELECTED_MODEL_ID",messages:[{role:"system",content:templates.system+" Task: "+templates.tasks[task]},{role:"user",content:JSON.stringify({text,language})}],max_tokens:800};
 if(format==="schema"){r.response_format={type:"json_schema",json_schema:{name:"discourse_annotation",strict:true,schema}};r.provider={require_parameters:true};}else if(format==="json"){r.response_format={type:"json_object"};r.provider={require_parameters:true};}return r;
}
function cost(n,i,o,ip,op,r){
 if([n,i,o,ip,op,r].some(x=>!Number.isFinite(x)||x<0)||![n,i,o,r].every(Number.isSafeInteger)||r<1)throw Error("Nonnegative finite values; counts must be integers and runs at least one.");
 return {requests:n*r,input:n*r*i,output:n*r*o,inputCost:n*r*i*ip/1e6,outputCost:n*r*o*op/1e6,total:n*r*(i*ip+o*op)/1e6};
}
function evaluate(records,run,M,schema){
 if(!run||!run.metadata||typeof run.metadata!=="object"||!Array.isArray(run.records))throw Error("Expected metadata and records");
 const idx=new Map(),ids=new Set(records.map(r=>r.id));
 for(const item of run.records){if(!item||typeof item.document_id!=="string")throw Error("Missing document ID");if(idx.has(item.document_id))throw Error("Duplicate ID: "+item.document_id);idx.set(item.document_id,item);}
 const rows=records.map(r=>{const a=idx.get(r.id);let status="ok",predicted="unclear";if(!a)status="missing";else if(a.status==="invalid")status="invalid";else if(a.status!=="ok")status="failed";else if(a.language!==r.language||validate(a.annotation,r.text,schema).length)status="invalid";else predicted=a.annotation.label;return {id:r.id,text:r.text,actual:r.annotation.label,predicted,status};});
 const matrix=M.matrixFrom(rows);
 return {rows,matrix,metrics:M.evaluate(matrix),missing:rows.filter(r=>r.status==="missing").length,failed:rows.filter(r=>r.status==="failed").length,invalid:rows.filter(r=>r.status==="invalid").length,extra:run.records.filter(r=>!ids.has(r.document_id)).length};
}
return {validate,request,cost,evaluate};})();
if(typeof module!=="undefined"&&module.exports)module.exports=Week07LLM;
if(typeof document!=="undefined")document.addEventListener("DOMContentLoaded",async()=>{
const W=Week07LLM,M=Week07Model,$=id=>document.getElementById("v2-"+id);
const out=(id,v)=>{$(id).textContent=typeof v==="string"?v:JSON.stringify(v,null,2);};
const bind=(ids,fn)=>ids.forEach(id=>$(id).addEventListener("input",fn));
const costIds=["docs","in","out","ip","op","runs"];
const updateCost=()=>{try{if(costIds.some(id=>!$(id).value.trim()))throw Error("All fields required");const c=W.cost(...costIds.map(id=>Number($(id).value)));out("cost-result",c.requests+" requests · "+c.input+" input / "+c.output+" output tokens\nEstimated $"+c.total.toFixed(4)+" (input $"+c.inputCost.toFixed(4)+", output $"+c.outputCost.toFixed(4)+")");}catch(e){out("cost-result",e.message);}};
bind(costIds,updateCost);updateCost();
try{
const load=async n=>{const r=await fetch("../../datasets/sentiment-analysis/"+n);if(!r.ok)throw Error(n);return r.json();};
const [T,S,C,D,F,E,L]=await Promise.all(["prompt_templates.json","annotation_schema.json","discourse_challenge_corpus.json","sample_sentiment_corpus.json","sample_llm_annotations.json","lexicon_en.json","lexicon_lv.json"].map(load));
const update=()=>out("request-result",W.request($("model").value,$("task").value,$("text").value,$("lang").value,$("format").value,T,S));
bind(["model","task","text","lang","format"],update);update();
$("copy").addEventListener("click",async()=>{try{await navigator.clipboard.writeText($("request-result").textContent);out("copy-status","Copied JSON");}catch(e){out("copy-status","Select and copy the JSON manually.");}});
for(const r of C.records){const o=document.createElement("option");o.value=r.id;o.textContent=r.language.toUpperCase()+" · "+r.phenomenon;$("case").append(o);}
const show=()=>{const r=C.records.find(x=>x.id===$("case").value);if(!r)return;out("case-text",r.text);out("case-result",T.tasks[$("case-task").value]+"\nReference reading: "+r.annotation.label+" — "+r.annotation.note+"\nNow write your own target, speaker, stance/frame and exact evidence. This note is human-authored, not a model result.");};
bind(["case","case-task"],show);show();
const check=()=>{try{const errors=W.validate(JSON.parse($("validation-json").value),$("validation-text").value,S);out("validation-result",errors.length?errors.join("\n"):"Structure and quotation pass. Meaning, attribution and label correctness still require review.");}catch(e){out("validation-result","JSON parse error: "+e.message);}};
const reset=()=>{const a=JSON.parse(JSON.stringify(T.few_shot[0].annotation)),v=$("validation-case").value;if(v==="label")a.label="happy";if(v==="quote")a.annotations[0].evidence="invented";if(v==="missing")delete a.annotations[0].speaker;if(v==="meaning")a.annotations[0].polarity="negative";$("validation-json").value=v==="syntax"?"{broken":JSON.stringify(a,null,2);check();};
$("validation-case").addEventListener("change",reset);bind(["validation-json","validation-text"],check);reset();
let runs=F.runs.slice();const lex={en:E.weights,lv:L.weights};
const table=(heads,rows)=>{const t=document.createElement("table"),h=t.createTHead().insertRow();heads.forEach(v=>{const c=document.createElement("th");c.scope="col";c.textContent=v;h.append(c);});const b=t.createTBody();rows.forEach(row=>{const tr=b.insertRow();row.forEach(v=>{tr.insertCell().textContent=String(v);});});return t;};
const compare=()=>{const target=$("comparison-result");target.replaceChildren();const lang=$("compare-lang").value,records=D.records.filter(r=>lang==="all"||r.language===lang),scores=[],detail=[];for(const method of ["baseline","rules"]){const on=method==="rules";const m=M.evaluate(M.matrixFrom(records.map(r=>({actual:r.annotation.label,predicted:M.score(r.text,lex[r.language],{lang:r.language,negation:on,intensity:on,contrast:on,punctuation:on}).label}))));scores.push([method,m.total,m.accuracy.toFixed(3),m.macroF1.toFixed(3),m.abstentions,0,0,0]);}runs.forEach((run,i)=>{const e=W.evaluate(records,run,M,S),m=e.metrics,name=i<F.runs.length?"Simulation "+(i+1):"Imported run";scores.push([name,m.total,m.accuracy.toFixed(3),m.macroF1.toFixed(3),m.abstentions,e.missing,e.failed,e.invalid]);detail.push({name,run,e});});target.append(table(["Method","N","Accuracy","Macro F1","Unclear incl. failures","Missing","Failed","Invalid"],scores));for(const {name,run,e} of detail){const d=document.createElement("details"),s=document.createElement("summary"),p=document.createElement("p");s.textContent=name+" · matrix and disagreements";p.textContent="Declared mode: "+String(run.metadata.mode||"unspecified")+" · model: "+String(run.metadata.model||"unspecified")+" (file metadata not authenticated).";d.append(s,p,table(["Reference",...M.predictions],e.matrix.map((row,i)=>[M.reference[i],...row])),table(["ID","Text","Reference","Prediction","Status"],e.rows.filter(r=>r.actual!==r.predicted||r.status!=="ok").map(r=>[r.id,r.text,r.actual,r.predicted,r.status])));target.append(d);}};
$("compare-lang").addEventListener("change",compare);$("import").addEventListener("change",async()=>{try{const f=$("import").files[0];if(!f)return;if(f.size>2e6)throw Error("2 MB file limit");const r=JSON.parse(await f.text());if(W.evaluate(D.records,r,M,S).extra)throw Error("Unknown IDs: use original corpus");runs=F.runs.concat([r]);compare();out("import-status","Imported locally. Missing, invalid and failed predictions count as unclear.");}catch(e){out("import-status",e.message);}});compare();
}catch(e){for(const id of ["request-result","case-result","comparison-result","validation-result"])out(id,"Local fixtures unavailable. Serve through HTTP: "+e.message);}
});
