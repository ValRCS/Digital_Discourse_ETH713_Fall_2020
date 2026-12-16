"use strict";
const assert=require("node:assert/strict");
const fs=require("node:fs");
const path=require("node:path");
const {plan}=require("../docs/assets/js/week08-workflow.js");
for(const s of ["existing","api","scraping","manual"])for(const g of ["framing","vocabulary","evaluation","temporal"]){
 const basic=plan(s,g,false), extended=plan(s,g,true);
 assert.equal(extended.length,basic.length+1);
 assert.ok(basic.every(x=>typeof x==="string"&&x.length>0));
}
assert.throws(()=>plan("unknown","framing",false));
const page=fs.readFileSync(path.join(__dirname,"../docs/lessons/08-final-project/index.html"),"utf8");
const ids=[...page.matchAll(/\bid="([^"]+)"/g)].map(x=>x[1]);
assert.equal(new Set(ids).size,ids.length);
for(const match of page.matchAll(/href="#([^"]+)" data-lesson-target/g))assert.ok(ids.includes(match[1]),match[1]);
for(const id of ["wf-source","wf-goal","wf-llm","wf-result","wf-md","wf-json"])assert.ok(ids.includes(id));
console.log("Week 08 workflow and sidebar structure checks passed.");

for(const id of ['research-showcase','example-letterboxd','example-newseye','example-hansard','example-parlacap','example-framing','baseline-grade','advanced-research-plan'])assert.ok(ids.includes(id),id);
assert.ok(page.includes('8/10 (Very Good)'));
assert.ok(page.includes('planned, not yet implemented'));
assert.ok(fs.existsSync(path.join(__dirname,'../research_examples/ai_programming_discourse/research_design.md')));
console.log('Week 08 research showcase checks passed.');
