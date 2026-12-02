"use strict";
const assert = require("node:assert/strict");
const {fragmentId, chooseActive, revealDetails, mountLessonSidebar} = require("../docs/assets/js/lesson-sidebar.js");

function runSidebarTests(api, assert) {
  const {fragmentId,chooseActive,revealDetails,mountLessonSidebar}=api;
  assert.equal(fragmentId("#deep-cql"),"deep-cql");
  assert.equal(fragmentId("#%C4%81"),"ā");
  assert.equal(fragmentId("#%zz"),"");
  const core=[{id:"overview",top:-500},{id:"concordance",top:-50},{id:"references",top:500}];
  const optional=[{id:"deep-cql",top:50,bottom:300,open:true}];
  assert.equal(chooseActive(core,optional,100),"deep-cql");
  assert.equal(chooseActive(core,[{...optional[0],open:false}],100),"concordance");
  assert.equal(chooseActive(core,optional,100,true),"references");
  assert.equal(chooseActive([],optional,100),null);
  const ancestor={tagName:"DETAILS",open:false,parentElement:null};
  const child={tagName:"DETAILS",open:false,parentElement:ancestor};
  assert.equal(revealDetails(child),true);
  assert(ancestor.open&&child.open);
  assert.equal(revealDetails(child),false);

  class E {
    constructor(id,tag="SECTION",parent=null){this.id=id;this.tagName=tag;this.parentElement=parent;this.attrs={};this.handlers={};this.open=false;this.top=0;this.bottom=100;this.scrollTop=0;this.scrolled=0;this.focused=false;}
    contains(n){for(let p=n;p;p=p.parentElement)if(p===this)return true;return false;}
    getAttribute(k){return this.attrs[k]??null;}
    setAttribute(k,v){this.attrs[k]=v;}
    removeAttribute(k){delete this.attrs[k];}
    hasAttribute(k){return k in this.attrs;}
    addEventListener(k,fn){this.handlers[k]=fn;}
    getBoundingClientRect(){return {top:this.top,bottom:this.bottom};}
    getClientRects(){return [this.getBoundingClientRect()];}
    scrollIntoView(){this.scrolled++;}
    focus(){this.focused=true;}
    closest(s){if(s==="a[href^='#']")return this.tagName==="A"?this:null;if(s===".lesson-sidebar-group")return this.group||null;return null;}
    querySelector(s){return s==="summary"?this.summary||null:null;}
  }
  const sidebar=new E("lesson-contents","ASIDE"), panel=new E("panel","DETAILS",sidebar), content=new E("content","ARTICLE");
  sidebar.bottom=600;
  const overview=new E("overview","SECTION",content), kw=new E("concordance","SECTION",content), deep=new E("deep-cql","DETAILS",kw), refs=new E("references","SECTION",content), checklist=new E("learning-checklist","DETAILS",content);
  deep.summary=new E("deep-summary","SUMMARY",deep);checklist.summary=new E("check-summary","SUMMARY",checklist);
  overview.top=-300;kw.top=-50;deep.top=60;deep.bottom=400;refs.top=650;
  const group=new E("group","DETAILS",panel);
  const links=[overview,kw,deep,refs].map(t=>{const a=new E(t.id+"-link","A",t===deep?group:panel);a.setAttribute("href","#"+t.id);a.setAttribute("data-lesson-target",t===deep?"optional":"core");if(t===deep)a.group=group;return a;});
  sidebar.querySelector=s=>s==="[data-lesson-panel]"?panel:null;
  sidebar.querySelectorAll=()=>links;
  const lookup=Object.fromEntries([sidebar,overview,kw,deep,refs,checklist].map(t=>[t.id,t]));
  const doc={querySelector:s=>s==="[data-lesson-sidebar]"?sidebar:s==="[data-lesson-content]"?content:null,getElementById:id=>lookup[id]||null,activeElement:null,documentElement:{scrollHeight:10000},handlers:{},addEventListener(k,fn){this.handlers[k]=fn;}};
  const media={matches:true,addEventListener(k,fn){this.fn=fn;}};
  const queue=[];
  const win={innerHeight:800,scrollY:0,location:{hash:""},matchMedia:()=>media,requestAnimationFrame:fn=>queue.push(fn),handlers:{},addEventListener(k,fn){this.handlers[k]=fn;}};
  function flush(){while(queue.length)queue.shift()();}
  function click(target,extra={}){doc.handlers.click({target,button:0,defaultPrevented:false,...extra});flush();}
  function hash(h){win.location.hash=h;win.handlers.hashchange();flush();}
  const mounted=mountLessonSidebar(doc,win);flush();
  assert(mounted&&panel.open);
  assert.equal(links[1].getAttribute("aria-current"),"location");
  hash("#deep-cql");
  assert(deep.open&&group.open&&deep.scrolled>0);
  assert.equal(links[2].getAttribute("aria-current"),"location");
  assert.equal(links.filter(a=>a.hasAttribute("aria-current")).length,1);
  deep.open=false;content.handlers.toggle();flush();
  assert.equal(links[1].getAttribute("aria-current"),"location");
  media.matches=false;media.fn();flush();
  assert.equal(panel.open,false);
  panel.open=true;click(links[2],{ctrlKey:true});assert(panel.open&&!deep.open);
  click(links[2]);assert(!panel.open&&deep.open&&deep.summary.focused);
  const returnLink=new E("return","A",content);returnLink.setAttribute("href","#lesson-contents");
  click(returnLink);assert(panel.open);
  hash("#learning-checklist");assert(checklist.open&&checklist.scrolled>0);
  hash("#%zz");assert(panel.open);
  media.matches=true;media.fn();flush();assert(panel.open);
  // Direct initial link to a collapsed optional topic.
  deep.open=false;group.open=false;win.location.hash="#deep-cql";
  mountLessonSidebar(doc,win);flush();assert(deep.open&&group.open);
  assert.equal(mountLessonSidebar({querySelector:()=>null},win),null);
}
if(require.main===module){
 runSidebarTests({fragmentId,chooseActive,revealDetails,mountLessonSidebar},assert);
 console.log("Lesson sidebar navigation checks passed");
}
module.exports=runSidebarTests;
