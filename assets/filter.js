const field=document.querySelector('.filter');
field.hidden=false;
const norm=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/\s+/g,' ').trim();
const aliases=new Map([['vitoria','gasteiz'],['san sebastian','donostia'],['bilbo','bilbao'],['guernica','gernika']]);
const provinceNames=new Map([
 ['alava','alava'],['araba','alava'],['asturias','asturias'],['bizkaia','bizkaia'],['vizcaya','bizkaia'],
 ['burgos','burgos'],['cantabria','cantabria'],['gipuzkoa','gipuzkoa'],['guipuzcoa','gipuzkoa'],
 ['la rioja','la-rioja'],['leon','leon'],['palencia','palencia'],['segovia','segovia'],
]);
const suffixes=[...provinceNames.keys()].sort((a,b)=>b.length-a.length);
const sections=[...document.querySelectorAll('section:has(.municipios)')];
const rows=[...document.querySelectorAll('li[data-localidades]')].map(item=>{
 const principal=item.querySelector('a');
 const name=norm(principal.textContent);
 const nuclei=item.dataset.localidades.split(' | ').map(label=>({label,key:norm(label)})).filter(({key})=>key&&key!==name);
 return {item,principal,name,nuclei,province:principal.pathname.split('/')[2]};
});
function parseQuery(value){
 const full=norm(value);
 // A name by itself (e.g. Burgos) is not a province qualifier.
 const suffix=suffixes.find(x=>full.endsWith(' '+x)||full.endsWith(','+x));
 // Preserve a complete official name that happens to end with a province.
 if(!suffix)return [full,''];
 if(!full.includes(',')&&rows.some(r=>r.name===full||r.nuclei.some(n=>n.key===full)))return [full,''];
 const name=full.slice(0,-suffix.length).replace(/[\s,]+$/,'');
 return name?[name,provinceNames.get(suffix)]:[full,''];
}
field.querySelector('input').addEventListener('input',event=>{
 const [q,province]=parseQuery(event.target.value);
 const keys=[q,aliases.get(q)].filter(Boolean);
 const inProvince=r=>!province||r.province===province;
 const exact=q&&rows.some(r=>inProvince(r)&&(keys.includes(r.name)||r.nuclei.some(n=>keys.includes(n.key))));
 const matches=key=>keys.some(k=>exact?key===k:key.includes(k));
 let count=0;
 for(const {item,principal,name,nuclei,province:slug} of rows){
   item.querySelector('.coincidencias')?.remove();
   const allowed=!province||province===slug;
   const municipal=allowed&&(!q||matches(name));
   const hits=allowed&&q.length>=2?nuclei.filter(n=>matches(n.key)):[];
   item.hidden=!municipal&&!hits.length;
   principal.hidden=!municipal&&hits.length>0;
   // The existing directory CSS sets every link to display:block.
   principal.style.display=principal.hidden?'none':'';
   if(!item.hidden)count++;
   if(!hits.length)continue;
   const lista=document.createElement('div');
   lista.className='coincidencias';
   for(const {label} of hits){
     const enlace=document.createElement('a');
     enlace.href=principal.pathname+'#'+new URLSearchParams({localidad:label});
     enlace.textContent=label+' ('+principal.textContent+')';
     lista.append(enlace,document.createElement('br'));
   }
   item.append(lista);
 }
 for(const s of sections)s.hidden=!s.querySelector('li:not([hidden])');
 document.querySelector('#resultados').textContent=q?(count===1?'1 municipio encontrado':count+' municipios encontrados'):'';
});
