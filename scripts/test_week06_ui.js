"use strict";
const assert=require("node:assert/strict");
const M=require("../docs/assets/js/week06-corpus-model.js");
const mount=require("../docs/assets/js/week06-corpus-analysis.js");
const data=require("../docs/datasets/corpus-analysis/sample_media_corpus.json");
async function mockUI(M,mount,data,assert){
 const values={"prep-text":"Rīga un Rīga.","prep-lang":"lv","freq-na":"10000","freq-nb":"50000","freq-fa":"80","freq-fb":"200","freq-base":"1000","corp-lang":"en","corp-year":"all","corp-genre":"all","corp-source":"all","kw-query":"climate","kw-window":"4","kw-sort":"original","ng-n":"2","co-query":"climate","co-window":"3","co-min":"1","cmp-words":"climate, policy, investment, growth, emissions","cmp-base":"1000","ttr-n":"1000","ttr-v":"350","assoc-o":"40","assoc-e":"10"};
 const checked=new Set(["prep-lower","ng-sentence","cmp-shared"]);
 class Elem{constructor(id=""){this.value=values[id]??"";this.checked=checked.has(id);this.style={};this.handlers={};this.children=[];this.textContent="";this.disabled=id.startsWith("export-");this.attributes={};}append(...ns){this.children.push(...ns);}replaceChildren(...ns){this.children=ns;this.textContent="";}setAttribute(k,v){this.attributes[k]=v;}getAttribute(k){return this.attributes[k]??null;}addEventListener(e,fn){this.handlers[e]=fn;}fire(e){this.handlers[e]();}get text(){return this.textContent+" "+this.children.map(n=>n.text).join(" ");}}
 const ids=new Map(),normal=new Elem(),comparison=new Elem();comparison.setAttribute("data-w6-filter","comparison");
 const doc={getElementById:id=>{if(!ids.has(id))ids.set(id,new Elem(id));return ids.get(id);},createElement:()=>new Elem(),querySelectorAll:()=>[normal,comparison]};
 const $=id=>doc.getElementById(id),downloads=[];
 await mount(M,doc,()=>Promise.resolve(data),(...args)=>downloads.push(args));
 assert($("corp-status").text.includes("24 synthetic"),"fixture loaded");
 assert($("corp-output").text.includes("12 documents · 121 tokens"),"initial corpus");
 assert($("kw-output").text.includes("12 matches"),"initial KWIC");
 assert($("freq-output").text.includes("A has the higher"),"normalization");
 assert($("prep-output").text.includes("3 tokens"),"preprocessing");
 assert($("ng-output").text.includes("Complete result table"),"ngram full table");
 assert($("co-output").text.includes("Complete result table"),"neighbour full table");
 assert($("cmp-output").text.includes("Environmental DF"),"document frequency");
 assert($("cmp-output").text.includes("Shared chart maximum"),"default shared scale");
 $("cmp-shared").checked=false;$("cmp-shared").fire("input");assert($("cmp-output").text.includes("own chart scale"),"per-word scale");
 assert($("ttr-out").text.includes("0.350"),"TTR");
 $("ttr-v").value="1001";$("ttr-v").fire("input");assert($("ttr-out").text.includes("cannot exceed"),"invalid TTR");
 assert($("assoc-out").text.includes("2.000 bits"),"PMI");
 $("assoc-e").value="0";$("assoc-e").fire("input");assert($("assoc-out").text.includes("positive"),"invalid PMI");
 $("corp-source").value="Business bulletin";$("corp-source").fire("input");
 assert(normal.text.includes("Business bulletin")&&normal.text.includes("6 documents"),"filter summary");
 assert(comparison.text.includes("source filter ignored")&&comparison.text.includes("12 documents"),"comparison exception");
 $("corp-lang").value="lv";$("corp-lang").fire("input");assert($("kw-query").value==="klimata","language default");
 $("corp-source").value="all";$("corp-source").fire("input");assert($("kw-output").text.includes("11 matches"),"Latvian KWIC");
 $("corp-year").value="2024";$("corp-year").fire("input");assert($("corp-output").text.includes("6 documents"),"year filter");
 $("kw-query").value="notfound";$("kw-query").fire("input");assert($("kw-output").text.includes("0 matches"),"no matches");
 $("freq-na").value="0";$("freq-fa").value="0";$("freq-na").fire("input");assert($("freq-output").text.includes("undefined"),"zero denominator");
 $("kw-query").value="klimata";$("kw-query").fire("input");
 for(const id of ["export-freq","export-kw","export-ng","export-co","export-cmp","export-manifest"]){assert(!$(id).disabled,"export enabled "+id);$(id).fire("click");}
 assert(downloads.length===6,"six downloads");
 const byName=Object.fromEntries(downloads.map(([name,content])=>[name,content]));
 assert(byName["corpus_frequencies.tsv"].includes("document_frequency")&&byName["corpus_frequencies.tsv"].includes("klimata"),"frequency export");
 assert(byName["concordances.tsv"].includes("klimata"),"KWIC export");
 assert(byName["ngrams.tsv"].includes("sentence_boundaries"),"ngram export");
 assert(byName["cooccurrences.tsv"].includes("minimum_count"),"neighbour export");
 assert(byName["corpus_comparison.tsv"].includes("document_frequency"),"comparison export");
 const manifest=JSON.parse(byName["analysis_manifest.json"]);
 assert(manifest.filters.language==="lv"&&manifest.filters.year==="2024"&&manifest.document_ids.length===6&&manifest.comparison.source_filter_ignored&&manifest.comparison.shared_chart_scale===false,"manifest settings");
 // Fixture errors must not enable exports.
 await mount(M,doc,()=>Promise.reject(Error("fixture unavailable")),()=>{throw Error("unexpected download");});
 assert($("export-freq").disabled&&$("corp-status").text.includes("could not load"),"fetch failure");
}
if(require.main===module)mockUI(M,mount,data,(ok,msg)=>assert.ok(ok,msg)).then(()=>console.log("Week 06 V2 simulated UI checks passed")).catch(e=>{console.error(e);process.exitCode=1;});
module.exports=mockUI;
