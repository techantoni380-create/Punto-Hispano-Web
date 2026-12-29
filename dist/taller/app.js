{const WA='41768409540'; // número de WhatsApp del taller (el de la web actual)
const $=i=>document.getElementById(i),root=document.documentElement,t=[...document.querySelectorAll('[data-t]')],ta=[...document.querySelectorAll('[data-ta]')],w=[...document.querySelectorAll('[data-wa]')];
// Idiomas: los textos en español son los del HTML; las traducciones están en idiomas.js.
const clave=x=>x.replace(/\s*<br>\s*/g,'<br>').trim(),nombre=e=>e.hasAttribute('alt')?'alt':'aria-label';
t.forEach(e=>e.es=e.dataset.t||clave(e.innerHTML));ta.forEach(e=>e.es=e.getAttribute(nombre(e)));
let L='es';const tr=k=>L==='es'?k:(TEXTOS[k]||[])[IDIOMAS.indexOf(L)]||k,liso=x=>x.replace('-<br>','-').replace('<br>',' ');
const idioma=l=>{L=IDIOMAS.includes(l)?l:'es';root.lang=L;
t.forEach(e=>{const x=tr(e.es);e.innerHTML=e.closest('.sub,.liso')?liso(x):e.closest('.card')?x.replace(/([^-])<br>/,'$1 <br>'):x});
ta.forEach(e=>e.setAttribute(nombre(e),tr(e.es)));
w.forEach(a=>{a.href='https://wa.me/'+WA+'?text='+encodeURIComponent(tr(a.dataset.wa).replace('{s}',liso(tr(a.dataset.s||''))));a.target='_blank';a.rel='noopener'});
document.querySelectorAll('[data-l]').forEach(b=>{const si=b.dataset.l===L;b.setAttribute('aria-current',si);if(si)$('band').innerHTML=b.querySelector('svg').outerHTML});
document.querySelectorAll('a[href*=".html"]').forEach(a=>{const u=a.getAttribute('href');if(/^https?:/.test(u))return;const [p,h]=u.split('#');a.setAttribute('href',p.split('?')[0]+(L==='es'?'':'?lang='+L)+(h?'#'+h:''))});
if(document.body.dataset.serv)document.title=liso(tr(document.body.dataset.serv))+' | PH Autoservice';
$('cod').textContent=L.toUpperCase();$('idi').firstElementChild.setAttribute('aria-label',tr('Idioma')+': '+L.toUpperCase())};
// Carrusel de marcas: repite la lista hasta llenar la pantalla y gira sin saltos. data-v = velocidad en px/s.
const quietas=matchMedia('(prefers-reduced-motion:reduce)').matches;
document.querySelectorAll('.cinta').forEach(c=>{const l=c.firstElementChild,r=document.createElement('div');r.className='riel';c.append(r);r.append(l);
if(quietas)return;const a=l.offsetWidth,n=Math.ceil(Math.max(c.offsetWidth,screen.width)/a)+1;
for(let i=1;i<n;i++){const k=l.cloneNode(true);k.setAttribute('aria-hidden','true');k.querySelectorAll('img').forEach(x=>x.alt='');r.append(k)}
r.style.setProperty('--n',n);r.style.setProperty('--d',a/c.dataset.v+'s')});
if($('tira')){// Fotos de la cabecera: pasan solas en horizontal. Para cambiar el ritmo, cambia SEG.
const SEG=5,tira=$('tira'),fotos=[...tira.children],pasos=$('pasos'),nodo=(c,n)=>{const b=document.createElement('button');b.type='button';b.className=c;b.setAttribute('aria-label',n);pasos.append(b);return b};
let n=0,reloj,quieto=matchMedia('(prefers-reduced-motion:reduce)').matches;
const copia=fotos[0].cloneNode();copia.alt='';copia.removeAttribute('data-ta');copia.setAttribute('aria-hidden','true');tira.append(copia); // para volver a la primera sin salto atrás
const puntos=fotos.map((f,i)=>{const b=nodo('','Foto '+(i+1));b.onclick=()=>va(i);return b}),pausa=nodo('pausa','Parar o seguir');
const pon=(i,anima=true)=>{tira.style.transition=anima?'':'none';tira.style.transform=`translateX(${-100*i}%)`;if(!anima)tira.offsetWidth};
const cuenta=()=>{clearTimeout(reloj);if(!quieto&&!document.hidden)reloj=setTimeout(()=>va(n+1),SEG*1000)};
const va=i=>{if(n===fotos.length){pon(0,false);if(i>n)i-=n}n=i;pon(n);puntos.forEach((b,k)=>b.setAttribute('aria-current',k===n%fotos.length));pausa.classList.toggle('on',quieto);cuenta()};
pausa.onclick=()=>{quieto=!quieto;pausa.classList.toggle('on',quieto);cuenta()};document.addEventListener('visibilitychange',cuenta);va(0)}
// Recuerda el idioma elegido. También se puede enlazar directo: ?lang=de
let guardado=new URLSearchParams(location.search).get('lang');try{guardado=guardado||localStorage.getItem('taller-idioma')}catch(e){}
idioma(guardado);
$('idi').onclick=e=>{const b=e.target.closest('[data-l]');if(!b)return;idioma(b.dataset.l);$('idi').open=false;$('idi').firstElementChild.focus();try{localStorage.setItem('taller-idioma',L);history.replaceState(null,'',location.pathname+location.hash)}catch(e){}};
document.addEventListener('click',e=>{if(!$('idi').contains(e.target))$('idi').open=false});
document.addEventListener('keydown',e=>{if(e.key==='Escape')$('idi').open=false});
const cab=$('cab'),abre=s=>{cab.classList.toggle('open',s);$('menu').setAttribute('aria-expanded',s)};
// Al bajar, el logo se encoge para no montarse sobre el contenido.
const baja=()=>cab.classList.toggle('baja',scrollY>8);addEventListener('scroll',baja,{passive:true});baja();
$('menu').onclick=()=>abre(!cab.classList.contains('open'));$('nav').onclick=e=>{if(e.target.closest('a'))abre(false)};
if($('fun')){// Fotos de Ubicación: se funden una con otra. SEG es lo que se ve cada una, sin contar el fundido.
const SEG=3,caja=$('fun'),fotos=[...caja.querySelectorAll('img')],pasos=caja.querySelector('.pasos');let n=0,reloj,visible=false,quieto=matchMedia('(prefers-reduced-motion:reduce)').matches;
const nodo=(c,t)=>{const b=document.createElement('button');b.type='button';b.className=c;b.setAttribute('aria-label',t);pasos.append(b);return b};
const puntos=fotos.map((f,i)=>{const b=nodo('','Foto '+(i+1));b.onclick=()=>va(i);return b}),pausa=nodo('pausa','Parar o seguir');
const cuenta=()=>{clearTimeout(reloj);if(!quieto&&visible&&!document.hidden)reloj=setTimeout(()=>{const s=(n+1)%fotos.length;fotos[s].complete&&fotos[s].naturalWidth?va(s):cuenta()},SEG*1000+900)};
const va=i=>{n=i;fotos.forEach((f,k)=>{f.classList.toggle('on',k===n);f.setAttribute('aria-hidden',k!==n)});puntos.forEach((b,k)=>b.setAttribute('aria-current',k===n));pausa.classList.toggle('on',quieto);cuenta()};
pausa.onclick=()=>{quieto=!quieto;va(n)};document.addEventListener('visibilitychange',cuenta);new IntersectionObserver(e=>{visible=e[0].isIntersecting;cuenta()},{threshold:.2}).observe(caja);va(0)}
// Menú: subraya la sección en la que estás. Al pulsar una opción manda esa, hasta que muevas la página.
const opc=[...document.querySelectorAll('nav>a,.drop>a')],marca=id=>opc.forEach(a=>{const si=a.hash==='#'+id;a.classList.toggle('on',si);si?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current')});
if(document.body.dataset.serv)marca('servicios');else{let fijo=location.hash.slice(1);
const zonas=[['inicio','inicio'],['marcas','marcas'],['servicios','servicios'],['nosotros','nosotros'],['grua','servicios'],['ubicacion','ubicacion']],
mira=()=>{if(fijo&&opc.some(a=>a.hash==='#'+fijo))return marca(fijo);let y='inicio';for(const [z,m] of zonas)if($(z).getBoundingClientRect().top<innerHeight*.4)y=m;if(scrollY<60)y='inicio';else if(innerHeight+scrollY>document.documentElement.scrollHeight-60)y='ubicacion';marca(y)};
opc.forEach(a=>a.addEventListener('click',()=>{fijo=a.hash.slice(1);mira()}));
['wheel','touchmove','keydown'].forEach(k=>addEventListener(k,()=>{fijo='';mira()},{passive:true}));addEventListener('hashchange',()=>{fijo=location.hash.slice(1);mira()});addEventListener('scroll',mira,{passive:true});mira()}
if($('ver')){// Vídeo sin recortar: horizontal con los lados difuminados en ordenador; vertical original en el móvil.
const d=$('video'),v=$('film'),alto=matchMedia('(max-width:1080px) and (orientation:portrait)');
$('ver').onclick=()=>{const s=alto.matches?'taller.mp4':'taller-horizontal.mp4';
if(v.getAttribute('src')!==s){v.poster=alto.matches?'video-inicio.jpg':'video-horizontal.jpg';v.src=s}
d.showModal();v.play().catch(()=>{})};
$('cerrar').onclick=()=>d.close();d.onclick=e=>{if(e.target===d)d.close()};d.onclose=()=>v.pause()}}
