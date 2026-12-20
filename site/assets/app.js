'use strict';
const $=id=>document.getElementById(id);
const tool=document.body.dataset.tool;
const fmt=n=>Number(n.toPrecision(8)).toLocaleString('en-US',{maximumFractionDigits:10});
const saved=(key,fallback)=>{try{return JSON.parse(localStorage.getItem('cozival:'+key))??fallback}catch{return fallback}};
const save=(key,value)=>{try{localStorage.setItem('cozival:'+key,JSON.stringify(value));return true}catch{return false}};
const drop=key=>{try{localStorage.removeItem('cozival:'+key);return true}catch{return false}};
function el(tag,text,cls){const e=document.createElement(tag);if(text!==undefined)e.textContent=text;if(cls)e.className=cls;return e}
function result(big,small){const out=$('result');out.replaceChildren(el('strong',big),el('small',small))}
function form(id,fn){$(id).addEventListener('submit',e=>{e.preventDefault();fn()})}
function print(){if($('print'))$('print').onclick=()=>window.print()}
function checkbox(text,checked,change){const label=el('label',undefined,'check-row'),box=el('input');box.type='checkbox';box.checked=checked;box.addEventListener('change',()=>change(box.checked));label.append(box,el('span',text));return label}
if(tool==='meal-planner'){
 const days=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'],meals=['Breakfast','Lunch','Dinner'];let plan=saved('plan',{});if(!plan||typeof plan!=='object')plan={};
 days.forEach((d,i)=>{const tr=el('tr'),th=el('th',d);th.scope='row';tr.append(th);meals.forEach((m,j)=>{const td=el('td'),input=el('input');input.type='text';input.setAttribute('aria-label',d+' '+m);input.placeholder='Add meal';input.value=plan[i+'-'+j]||'';input.addEventListener('input',()=>{plan[i+'-'+j]=input.value;$('status').textContent=save('plan',plan)?'Saved in this browser.':'Browser storage unavailable; print to keep your plan.'});td.append(input);tr.append(td)});$('days').append(tr)});
 $('clear').onclick=()=>{if(!confirm('Clear your entire meal plan?'))return;plan={};$('days').querySelectorAll('input').forEach(i=>i.value='');$('status').textContent=drop('plan')?'Plan cleared.':'Plan cleared on screen; browser storage unavailable.'};print();
}
if(tool==='grocery-list'){
 let list=saved('groceries',[]);if(!Array.isArray(list))list=[];
 function render(){const out=$('grocery-output');out.replaceChildren();const total=list.length,done=list.filter(i=>i.checked).length;$('status').textContent=total?done+' of '+total+' items checked.':'Your list is empty.';for(const cat of [...new Set(list.map(i=>i.category))]){out.append(el('h3',cat,'list-heading'));list.filter(i=>i.category===cat).forEach(i=>out.append(checkbox(i.name,i.checked,v=>{i.checked=v;persist()})))}}
 function persist(){const ok=save('groceries',list);render();if(!ok)$('status').textContent+=' Browser storage unavailable.'}
 form('grocery-form',()=>{const category=$('category').value;const items=$('items').value.split(/[,\n]+/).map(s=>s.trim()).filter(Boolean);for(const name of items){if(!list.some(i=>i.category===category&&i.name.toLowerCase()===name.toLowerCase()))list.push({name,category,checked:false})}$('items').value='';persist();$('items').focus()});
 $('clear-checked').onclick=()=>{list=list.filter(i=>!i.checked);persist()};$('clear').onclick=()=>{if(confirm('Clear your entire grocery list?')){list=[];const ok=drop('groceries');render();if(!ok)$('status').textContent+=' Browser storage unavailable.'}};render();print();
}
if(tool==='cups-to-grams'){
 function calc(){const n=$('cups').valueAsNumber,f=Number($('ingredient').value);if(!Number.isFinite(n)||n<0){result('Enter a valid amount','Cups cannot be negative.');return}const g=n*f;if(!Number.isFinite(g)){result('Amount is too large','Enter a smaller number.');return}result(fmt(g)+' g (approx.)',fmt(n)+' US cups × '+f+' g per cup.')}
 form('grams-form',calc);$('ingredient').onchange=calc;calc();
}
function parseQuantity(s){
 const match=s.match(/^\s*(?:(\d+)\s+(\d+)\/(\d+)|(\d+)\/(\d+)|(\d+(?:\.\d+)?|\.\d+))(?=\s|$)/);
 if(!match)return null;let q;if(match[1]){if(+match[3]===0)return null;q=+match[1]+ +match[2]/+match[3]}else if(match[4]){if(+match[5]===0)return null;q=+match[4]/+match[5]}else q=+match[6];return {q,rest:s.slice(match[0].length).trimStart()}
}
if(tool==='recipe-scaler'){
 function calc(){const old=$('old-servings').valueAsNumber,n=$('new-servings').valueAsNumber;if(!Number.isInteger(old)||!Number.isInteger(n)||old<1||n<1){result('Enter positive whole servings','');return}const factor=n/old;const out=$('result');out.replaceChildren(el('strong',fmt(factor)+'× recipe'),el('small',old+' → '+n+' servings'));let lines=$('recipe').value.split('\n').filter(l=>l.trim()).map(l=>{const p=parseQuantity(l);return p&&Number.isFinite(p.q*factor)?fmt(p.q*factor)+(p.rest?' '+p.rest:''):l});out.append(el('p',lines.join('\n')))}
 form('recipe-form',calc);calc();
}
const units={volume:[['US cups',236.5882365],['US teaspoons',4.92892159375],['US tablespoons',14.78676478125],['US fl oz',29.5735295625],['US pints',473.176473],['US quarts',946.352946],['US gallons',3785.411784],['mL',1],['L',1000]],weight:[['oz',28.349523125],['lb',453.59237],['g',1],['kg',1000]],temperature:[['°F',1],['°C',1]]};
function convert(kind,n,a,b){if(kind==='temperature')return a===b?n:a===0?(n-32)*5/9:n*9/5+32;return n*units[kind][a][1]/units[kind][b][1]}
if(tool==='measurement-converter'){
 function calc(){const n=$('amount').valueAsNumber,kind=$('kind').value,a=+$('from').value,b=+$('to').value;if(!Number.isFinite(n)||(kind!=='temperature'&&n<0)){result('Enter a valid amount','Volume and weight cannot be negative.');return}const value=convert(kind,n,a,b);if(!Number.isFinite(value)){result('Amount is too large','Enter a smaller number.');return}result(fmt(value)+' '+units[kind][b][0],fmt(n)+' '+units[kind][a][0]+' is approximately '+fmt(value)+' '+units[kind][b][0]+'.')}
 function populate(){const kind=$('kind').value;for(const id of ['from','to']){$(id).replaceChildren(...units[kind].map(([name],i)=>{const opt=el('option',name);opt.value=i;return opt}))}$('to').selectedIndex=1;$('amount').min=kind==='temperature'?'':'0';calc()}
 $('kind').onchange=populate;$('from').onchange=calc;$('to').onchange=calc;form('measure-form',calc);populate();
}
if(tool==='food-storage'){
 const foods=[['Raw chicken or turkey, whole','1–2 days','1 year'],['Raw chicken or turkey, pieces','1–2 days','9 months'],['Raw sausage (poultry, pork or beef)','1–2 days','1–2 months'],['Bacon','1 week','1 month'],['Opened deli meat','3–5 days','1–2 months'],['Unopened deli meat package','2 weeks','1–2 months'],['Opened hot dogs','1 week','1–2 months'],['Unopened hot dogs','2 weeks','1–2 months'],['Prepared egg, chicken, tuna or macaroni salad','3–4 days','Does not freeze well'],['Raw shrimp or crayfish','3–5 days','6–18 months'],['Fresh fatty fish (e.g., salmon)','1–3 days','2–3 months']];
 foods.forEach(([name],i)=>{const o=el('option',name);o.value=i;$('food').append(o)});
 function show(){const [name,fridge,freezer]=foods[+$('food').value];const grid=el('div',undefined,'storage-grid');for(const [label,value] of [['Refrigerator',fridge],['Freezer quality',freezer]]){const box=el('div');box.append(el('small',label),el('strong',value));grid.append(box)}$('result').replaceChildren(el('h3',name),grid)}$('food').onchange=show;show();
}
if(tool==='cleaning-checklist'){
 const sections={'Daily':['Wipe counters and stovetop','Wash dishes and clear sink','Sweep visible crumbs','Empty trash if needed','Wipe spills in refrigerator'],'Weekly':['Clean sink and faucet','Wipe appliance exteriors','Mop kitchen floor','Clean microwave interior','Check refrigerator for expired foods','Wash dish towels and reusable cleaning cloths'],'Monthly':['Wipe cabinet fronts and handles','Organize pantry shelves','Clean refrigerator shelves','Check and wipe drawer organizers','Clean range hood exterior and check filter instructions','Descale appliances according to manufacturer instructions']};let checks=saved('cleaning',{});if(!checks||typeof checks!=='object')checks={};
 function progress(){const count=Object.values(sections).flat().length,done=Object.values(sections).flat().filter(t=>checks[t]).length;$('progress').style.width=(done/count*100)+'%';$('status').textContent=done+' of '+count+' tasks completed.'}
 function render(){const out=$('cleaning');out.replaceChildren();for(const [group,tasks] of Object.entries(sections)){out.append(el('h3',group,'list-heading'));tasks.forEach(t=>out.append(checkbox(t,!!checks[t],v=>{checks[t]=v;const ok=save('cleaning',checks);progress();if(!ok)$('status').textContent+=' Browser storage unavailable.'})))}progress()}
 $('clear').onclick=()=>{if(confirm('Reset all checklist progress?')){checks={};const ok=drop('cleaning');render();if(!ok)$('status').textContent+=' Browser storage unavailable.'}};render();print();
}
