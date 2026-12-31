'use strict';
const $ = id => document.getElementById(id);
const label = s => s.replaceAll(/[-_]/g,' ').replace(/^./, c => c.toUpperCase());
const node = (tag, text) => Object.assign(document.createElement(tag), {textContent:text});
let config, agent, selected = new Set(), filter='All', readForm;
const group = item => ({local_calculation:'Calculation',draft_only:'Draft',plan_only:'Plan',
  plan_or_reference:'Plan or reference',offline_evidence_review:'Review'})[item.mode] || item.mode;
function error(e){$('error').textContent=e.message;$('error').hidden=false}
window.addEventListener('unhandledrejection', e=>error(e.reason));
document.addEventListener('click',()=>{$('error').hidden=true},true);
async function post(path,data){
  const response=await fetch('/'+path,{method:'POST',headers:{'Content-Type':'application/json','X-Studio':config.token},body:JSON.stringify(data)});
  if(!response.ok) throw Error((await response.json()).error || 'Request failed');
  return path==='export'?response.blob():response.json();
}
function button(text,action){
  const b=node('button',text);b.onclick=action;return b;
}
function render(){
  $('selected').replaceChildren();$('library').replaceChildren();
  const n=selected.size;
  $('type').textContent=n===1?'Single-skill agent':n?n+' skills selected':'No skills selected';
  $('create').disabled=!n || !$('name').value.trim();
  for(const key of selected){
    const b=button(label(key),()=>{selected.delete(key);render()});
    b.append(node('b','×'));$('selected').append(b);
  }
  const q=$('search').value.trim().toLowerCase();
  const matches=config.skills.filter(i=>(filter==='All'||group(i)===filter) &&
      (i.name+' '+label(i.name)+' '+(i.description||'')).toLowerCase().includes(q));
  $('count').textContent=matches.length+' skills';
  for(const i of matches){
    const key=i.name, active=selected.has(key);
    const b=button('',()=>{if(active)selected.delete(key);else selected.add(key);render()});
    const text=node('span',label(key));text.append(node('small',group(i)));
    b.append(text,node('b',active?'✓':'+'));b.classList.toggle('chosen',active);
    b.setAttribute('aria-pressed',String(active));$('library').append(b);
  }
  if(!matches.length)$('library').append(node('p','No match. Try another term or category.'));
}
function field(parent,key,value){
  if(Array.isArray(value)){
    const box=node('fieldset','');box.append(node('legend',label(key)));parent.append(box);
    const rows=node('div','');box.append(rows);
    const readers=new Map();
    function add(v){
      const row=node('fieldset','');rows.append(row);
      readers.set(row,field(row,'Item',v));
      row.append(button('Remove',()=>{readers.delete(row);row.remove()}));
    }
    value.forEach(add);
    box.append(button('Add row',()=>add(value[0])));
    return ()=>Array.from(readers.values(),f=>f());
  }
  if(value && typeof value==='object'){
    const entries=Object.entries(value).map(([k,v])=>[k,field(parent,k,v)]);
    return ()=>Object.fromEntries(entries.map(([k,f])=>[k,f()]));
  }
  const l=node('label',label(key)), input=document.createElement(['csv','text','body','transcript','message'].includes(key)?'textarea':'input');
  if(typeof value==='boolean'){input.type='checkbox';input.checked=value}
  else{if(typeof value==='number')input.type='number';input.value=value}
  l.append(input);parent.append(l);
  return ()=>typeof value==='boolean'?input.checked:typeof value==='number'?input.valueAsNumber:input.value;
}
function form(){
  const item=config.skills.find(i=>i.name===$('picker').value);
  $('skill').textContent=label(item.name);
  $('mode').textContent=group(item)+' · Example values shown. Replace them before running.';
  $('fields').replaceChildren();$('result').replaceChildren();
  readForm=field($('fields'),'',item.example);
  const advanced=node('details','');advanced.append(node('summary','Advanced JSON input'));
  const area=document.createElement('textarea');area.rows=9;advanced.append(area);
  advanced.ontoggle=()=>{if(advanced.open)area.value=JSON.stringify(readForm(),null,2)};
  $('fields').append(advanced);
  $('run').onclick=async()=>{
    const payload=advanced.open?JSON.parse(area.value):readForm();
    $('result').replaceChildren();
    const output=await post('run',{agent,skill:item.name,payload});
    $('result').append(node('h2','Result'),node('pre',JSON.stringify(output,null,2)));
    $('result').scrollIntoView({block:'nearest'});
  };
}
function openAgent(a){
  agent=a;selected=new Set(a.skills);$('name').value=a.name;
  $('builder').hidden=true;$('runner').hidden=false;$('title').textContent=a.name;
  $('picker').replaceChildren(...a.skills.map(k=>new Option(label(k),k)));
  $('chooser').hidden=a.skills.length===1;$('checks').textContent='';
  $('edit').hidden=$('share').hidden=!!config.profile;
  form();window.scrollTo(0,0);
}
function download(blob,name){
  const link=document.createElement('a');link.href=URL.createObjectURL(blob);link.download=name;
  link.click();setTimeout(()=>URL.revokeObjectURL(link.href),30000);
}
async function start(){
  config=await (await fetch('/catalog')).json();
  $('picker').onchange=form;$('sample').onclick=form;
  $('test').onclick=async()=>{
    const {checks}=await post('test',{agent});
    const bad=Object.keys(checks).filter(k=>checks[k]!=='sample completed');
    $('checks').textContent=bad.length?'Failed samples: '+bad.join(', '):Object.keys(checks).length+' sample checks passed locally.';
  };
  if(config.profile)return openAgent(config.profile);
  $('builder').hidden=false;
  for(const g of new Set(['All',...config.skills.map(group)])){
    const b=button(g,()=>{filter=g;for(const x of $('filters').children)x.classList.toggle('on',x===b);render()});
    b.classList.toggle('on',g===filter);$('filters').append(b);
  }
  $('search').oninput=$('name').oninput=render;
  $('create').onclick=async()=>openAgent((await post('create',{name:$('name').value,skills:[...selected]})).agent);
  $('edit').onclick=()=>{$('builder').hidden=false;$('runner').hidden=true;render()};
  $('save').onclick=()=>download(new Blob([JSON.stringify(agent,null,2)]),'agent.json');
  $('export').onclick=async()=>download(await post('export',{agent}),'Bangla-Claw-Agent.zip');
  $('import').onclick=()=>$('file').click();
  $('file').onchange=async()=>{
    const f=$('file').files[0];if(!f)return;
    $('file').value='';if(f.size>256000)throw Error('Profile too large');
    const a=JSON.parse(await f.text());
    await post('test',{agent:a});openAgent(a);
  };
  render();
}
start();
