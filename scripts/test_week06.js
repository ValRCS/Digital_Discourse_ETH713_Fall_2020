"use strict";
const assert=require("node:assert/strict");
const fs=require("node:fs"),path=require("node:path");
const M=require("../docs/assets/js/week06-corpus-model.js");
const read=n=>JSON.parse(fs.readFileSync(path.join(__dirname,"../docs/datasets/corpus-analysis",n),"utf8"));
const ds=read("sample_media_corpus.json").records, expected=read("expected_results.json");
assert.equal(ds.length,24);assert.equal(new Set(ds.map(d=>d.id)).size,24);
for(const l of ["en","lv"])for(const s of ["Environmental bulletin","Business bulletin"])assert.equal(M.selectDocs(ds,l,"2024","all",s).length,3);
assert.deepEqual(M.tokens("Ri\u0304ga, ĀB!"),["rīga","āb"]);
assert.deepEqual(M.tokens("A!",false,true),["A","!"]);
assert.equal(M.norm(80,10000),8);assert.equal(M.norm(200,50000),4);assert.equal(M.norm(0,0),null);
const tiny=[{text:"A climate. Policy climate"},{text:"change now"}];
assert.equal(M.kwic(tiny,"climate",1)[1].right.length,0);assert.equal(M.kwic(tiny,"climate",1)[0].right[0],"Policy");
assert.equal(M.kwic(tiny,"Climate",1,true).length,0);
assert(!M.ngrams(tiny,2).some(x=>x[0]==="climate change"));assert(!M.ngrams(tiny,2,true).some(x=>x[0]==="climate policy"));
assert(M.ngrams(tiny,2,false).some(x=>x[0]==="climate policy"));
assert.equal(M.neighbours(tiny,"climate",1).find(x=>x[0]==="policy")[1],2);
assert(M.compare([],["climate"]).rows[0].rates.every(x=>x===null));
for(const l of ["en","lv"]){const d=M.selectDocs(ds,l),q=l==="en"?"climate":"klimata";assert.deepEqual({tokens:d.flatMap(x=>M.tokens(x.text)).length,kwic:M.kwic(d,q).length,bigrams:M.ngrams(d,2),neighbours:M.neighbours(d,q,3),comparison:M.compare(d,[q])},expected[l]);}
console.log("Week 06 JS checks passed");

assert.equal(M.documentFrequency([{text:"a a"},{text:"a b"},{text:"b"}],"a"),2);
assert.deepEqual(M.corpusFrequencies([{text:"a a b"},{text:"a"}])[0],{word:"a",count:3,total:4,rate:750,df:2,documents:2});
assert.equal(M.ttr(1000,350),0.35);assert.equal(M.ttr(0,0),null);assert.equal(M.ttr(10,11),null);
assert.deepEqual(M.association(40,10),{ratio:4,pmi:2});assert.equal(M.association(0,10),null);
assert.equal(M.tsv(["word","count"],[["=SUM(1)",2],["a\tb",null]]),"word\tcount\n'=SUM(1)\t2\na b\t\n");
const detailed=M.compareDetailed(M.selectDocs(ds,"en"),["climate"]);assert.deepEqual(detailed.documents,[6,6]);assert.deepEqual(detailed.rows[0].counts,[8,4]);assert.deepEqual(detailed.rows[0].df,[5,4]);
console.log("Week 06 V2 analytical and export checks passed");
