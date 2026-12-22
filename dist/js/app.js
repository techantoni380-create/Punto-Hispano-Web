/* Punto Hispano · JavaScript nativo. Sin dependencias ni datos personales persistidos. */
(() => {
 'use strict';
 const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>Array.from(r.querySelectorAll(s));
 const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const LANG=document.documentElement.lang||'es', I18N=window.PH_I18N||{}, t=s=>I18N[s]||s, ROOT=window.PH_ROOT||'';
 const money=n=>new Intl.NumberFormat(LANG+'-CH',{maximumFractionDigits:0}).format(n)+' CHF';
 const normalize=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
 const houses=window.PH_HOUSES||[], config=window.PH_CONFIG||{};
 let toastTimer;
 function notify(message){const el=$('.toast');el.textContent=message;el.hidden=false;clearTimeout(toastTimer);toastTimer=setTimeout(()=>el.hidden=true,4300);}
 // Menú móvil y navegación accesible.
 const menu=$('.menu-button'),nav=$('#navigation');
 function closeMenu(){nav.classList.remove('open');menu.setAttribute('aria-expanded','false');menu.setAttribute('aria-label',t('Abrir menú'));}
 menu?.addEventListener('click',()=>{const opened=nav.classList.toggle('open');menu.setAttribute('aria-expanded',String(opened));menu.setAttribute('aria-label',opened?t('Cerrar menú'):t('Abrir menú'));});
 document.addEventListener('keydown',ev=>{if(ev.key==='Escape'&&nav.classList.contains('open')){closeMenu();menu.focus();}});
 document.addEventListener('click',ev=>{if(!ev.target.closest('.site-header'))closeMenu();});
 $$('a',nav).forEach(a=>a.addEventListener('click',closeMenu));
 // Búsqueda: solo catálogo local, sin solicitudes a terceros.
 const search=$('#search-dialog'), searchInput=$('#site-search');
 let searchOpener;
 $$('[data-search-open]').forEach(b=>b.addEventListener('click',()=>{searchOpener=b;search.showModal();showSearch('');searchInput.focus();}));
 $$('dialog').forEach(d=>{ $$('[data-close]',d).forEach(b=>b.addEventListener('click',()=>d.close()));d.addEventListener('click',ev=>{if(ev.target===d){const r=d.getBoundingClientRect();if(ev.clientX<r.left||ev.clientX>r.right||ev.clientY<r.top||ev.clientY>r.bottom)d.close();}});});
 search.addEventListener('close',()=>searchOpener?.focus());
 function showSearch(query){const q=normalize(query.trim());const pages=(window.PH_SEARCH||[]).filter(x=>normalize(x[0]+' '+x[1]).includes(q));const properties=q?houses.filter(x=>normalize(x.title).includes(q)).map(x=>[x.title,t('Vivienda de ejemplo')+' · '+x.city,'vivienda.html?id='+x.id]):[];const rows=[...pages,...properties];$('#search-results').innerHTML=rows.length?rows.map(x=>`<a href="${esc(x[2])}">${esc(x[0])}<small>${esc(x[1])}</small></a>`).join(''):'<p>'+t('No encontramos resultados. Prueba con «vivienda», «alemán» o')+' <a href="contacto.html">'+t('cuéntanos tu caso')+'</a>.</p>';}
 searchInput.addEventListener('input',()=>showSearch(searchInput.value));
 // Avisos de la barra superior: el aviso visible se calcula con el reloj (cambia cada 5 s), así sigue la misma secuencia al cambiar de página sin guardar nada en el navegador.
 // Se pausa al pasar el ratón o con el foco y no rota con «reducir movimiento».
 const announce=$('[data-announce]');if(announce){const items=$$('.announce-item',announce),STEP=5000;let current=0,paused=false;const reduce=window.matchMedia('(prefers-reduced-motion: reduce)');
 const show=(n,animate)=>{if(n===current)return;items[current].hidden=true;current=n;const el=items[current];if(!animate)el.style.animation='none';el.hidden=false;if(!animate)requestAnimationFrame(()=>el.style.animation='');};
 const slot=()=>Math.floor(Date.now()/STEP)%items.length;
 ['mouseenter','focusin'].forEach(ev=>announce.addEventListener(ev,()=>paused=true));['mouseleave','focusout'].forEach(ev=>announce.addEventListener(ev,()=>paused=false));
 if(items.length>1&&!reduce.matches){show(slot(),false);const tick=()=>{if(!paused&&!reduce.matches&&!document.hidden)show(slot(),true);setTimeout(tick,STEP-Date.now()%STEP+30);};setTimeout(tick,STEP-Date.now()%STEP+30);}}
 // Viviendas y carrusel manual (sin desplazamientos automáticos).
 function houseCard(h){return `<article class="card house-card"><a href="vivienda.html?id=${h.id}" tabindex="-1" aria-hidden="true"><img src="${ROOT}assets/img/${h.image}" alt="" loading="lazy" width="800" height="520" style="width:100%;aspect-ratio:1.8;object-fit:cover"></a><div class="card-body"><span class="eyebrow">${esc(h.type)} · ${t('EJEMPLO')}</span><h3><a href="vivienda.html?id=${h.id}">${esc(h.title)}</a></h3><p class="house-meta">${esc(h.city)}<br>${h.features.map(esc).join(' · ')}</p><div class="house-bottom"><strong>${money(h.price)}<small>/ ${t('mes')} · ${t('precio ilustrativo')}</small></strong><a class="text-link" href="vivienda.html?id=${h.id}">${t('Ver detalles')}</a></div></div></article>`;}
 const carousel=$('[data-home-houses]');let carouselPage=0;
 const mobile=window.matchMedia('(max-width:680px)');
 function renderCarousel(){if(!carousel)return;const size=mobile.matches?1:3,total=Math.ceil(houses.length/size);carouselPage=Math.min(carouselPage,total-1);carousel.innerHTML=houses.slice(carouselPage*size,carouselPage*size+size).map(houseCard).join('');$('[data-carousel-status]').textContent=`${carouselPage+1} / ${total}`;$('[data-carousel="prev"]').disabled=carouselPage===0;$('[data-carousel="next"]').disabled=carouselPage===total-1;}
 if(carousel){renderCarousel();$$('[data-carousel]').forEach(b=>b.addEventListener('click',()=>{carouselPage+=b.dataset.carousel==='next'?1:-1;renderCarousel();}));mobile.addEventListener('change',()=>{carouselPage=0;renderCarousel();});}
 const filters=$('#housing-filters');let listingPage=1,filteredHouses=[...houses];
 function renderHousing(){const grid=$('#housing-grid');if(!grid)return;const count=filteredHouses.length,total=Math.ceil(count/9);listingPage=Math.max(1,Math.min(listingPage,total||1));$('#housing-count').textContent=`${count} ${count===1?t('vivienda de ejemplo encontrada'):t('viviendas de ejemplo encontradas')}${count?' · '+t('Página')+' '+listingPage+' '+t('de')+' '+total:''}`;grid.innerHTML=count?filteredHouses.slice((listingPage-1)*9,listingPage*9).map(houseCard).join(''):'<div class="empty-state"><h2>'+t('No hay coincidencias')+'</h2><p>'+t('Prueba otra zona, un presupuesto diferente o elimina los filtros.')+'</p><button class="button button-outline" id="reset-empty">'+t('Limpiar filtros')+'</button></div>';
 $('#reset-empty')?.addEventListener('click',()=>{filters.reset();applyFilters();});const pagination=$('#housing-pagination');pagination.innerHTML=total>1?`<button data-pg="${listingPage-1}" ${listingPage===1?'disabled':''}>${t('Anterior')}</button>`+Array.from({length:total},(_,i)=>`<button data-pg="${i+1}" ${listingPage===i+1?'aria-current="page"':''} aria-label="${t('Página')} ${i+1}">${i+1}</button>`).join('')+`<button data-pg="${listingPage+1}" ${listingPage===total?'disabled':''}>${t('Siguiente')}</button>`:'';$$('[data-pg]',pagination).forEach(b=>b.addEventListener('click',()=>{listingPage=Number(b.dataset.pg);renderHousing();$('#housing-count').scrollIntoView({block:'center'});}));}
 function applyFilters(){const d=new FormData(filters),max=Number(d.get('precio'));filteredHouses=houses.filter(h=>(d.get('zona')===t('Todas las zonas')||d.get('zona')===h.city)&&(d.get('tipo')===t('Todos los tipos')||d.get('tipo')===h.type)&&(!max||h.price<=max));const order=$('#housing-sort').value;if(order==='low')filteredHouses.sort((a,b)=>a.price-b.price);if(order==='high')filteredHouses.sort((a,b)=>b.price-a.price);listingPage=1;renderHousing();}
 if(filters){filters.addEventListener('submit',ev=>{ev.preventDefault();applyFilters();});filters.addEventListener('reset',()=>setTimeout(()=>{$('#housing-sort').value='recent';applyFilters();},0));$('#housing-sort').addEventListener('change',applyFilters);renderHousing();}
 const property=$('#property-detail');if(property){const id=new URLSearchParams(location.search).get('id'),h=houses.find(x=>x.id===id);if(!h){property.innerHTML='<div class="empty-state"><h1>'+t('No encontramos esa vivienda')+'</h1><p>'+t('Consulta los anuncios de ejemplo del catálogo.')+'</p><a class="button" href="viviendas.html">'+t('Ver viviendas')+'</a></div>';}else{document.title=h.title+' | Punto Hispano';property.innerHTML=`<div class="property-layout"><img src="${ROOT}assets/img/${h.image}" alt="${t('Fotografía ilustrativa')}: ${esc(h.title)}" width="800" height="650"><div><span class="eyebrow">${esc(h.type)} · ${t('ANUNCIO DE EJEMPLO')}</span><h1>${esc(h.title)}</h1><p>${esc(h.city)} · ${t('Suiza')}</p><div class="property-features"><span>${h.area} m²</span><span>${h.rooms} ${h.rooms===1?t('estancia'):t('estancias')}</span>${h.features.map(x=>'<span>'+esc(x)+'</span>').join('')}</div><p>${esc(h.description)}</p><p class="pack-price">${money(h.price)}<span> / ${t('mes')}</span></p><p class="notice">${t('Anuncio de demostración: imagen, características y precio ilustrativos. No hay disponibilidad real confirmada.')}</p><a class="button" href="contacto.html?area=viviendas&tema=${encodeURIComponent(h.title)}#consulta">${t('Consultar una vivienda similar')}</a><a class="text-link cart-more" href="viviendas.html">${t('Volver al catálogo')}</a></div></div>`;}}
 // Formularios: validación + resumen. Nunca simulan un envío exitoso.
 const params=new URLSearchParams(location.search), areaLabels={gestoria:'Gestoría',seguros:'Seguros',viviendas:'Viviendas',idiomas:'Idiomas',movilidad:'Movilidad',digital:'Digital',otra:'Otra'};
 const labels={nombre:'Nombre',canal:'Canal preferido',contacto:'Contacto',area:'Área',mensaje:'Consulta',nivel:'Nivel de alemán',modalidad:'Modalidad',disponibilidad:'Disponibilidad',grupo:'Grupo',empresa:'Empresa',servicio:'Servicio',vehiculo:'Vehículo',recogida:'Recogida',devolucion:'Devolución',modelo:'Marca y modelo',fecha:'Fecha preferida'};
 $$('form.contact-form').forEach(form=>{
 const channel=$('[name="canal"]',form), contact=$('[name="contacto"]',form),result=$('.form-result',form);
 const areaInput=$('[name="area"]',form),deptOpt=()=>areaInput.selectedOptions[0],deptEmail=()=>deptOpt()?.dataset.email||config.email||'info@puntohispano.ch',deptLink=$('[data-dept-mail]',form.closest('.form-section')||form);
 const showDept=()=>{if(deptLink){deptLink.href='mailto:'+deptEmail();deptLink.textContent=deptEmail();}};
 // Campos propios del área elegida (cursos, alquiler, taller, digital): los demás se ocultan y no se envían.
 const groups=$$('.form-extra',form),message=$('[name="mensaje"]',form),setGroup=(g,on)=>{g.hidden=!on;$$('input,select',g).forEach(x=>x.disabled=!on);};
 const showExtras=()=>{const dept=deptOpt()?.dataset.dept;groups.filter(g=>!g.dataset.service).forEach(g=>setGroup(g,g.dataset.for===dept));const service=$('[name="servicio"]:not(:disabled)',form)?.value;groups.filter(g=>g.dataset.service).forEach(g=>setGroup(g,g.dataset.for===dept&&t(g.dataset.service)===service));};
 const syncArea=()=>{showDept();showExtras();};
 const wanted=$$('option',areaInput).find(o=>o.dataset.dept===params.get('area'));if(wanted)wanted.selected=true;syncArea();
 // El servicio llega en ?tema=: rellena el mensaje y, si existe, elige la misma opción en los campos del área.
 let autoText='';if(params.get('tema')){const topic=t(params.get('tema').slice(0,250));groups.filter(g=>!g.hidden).forEach(g=>$$('option',g).forEach(o=>{if(o.value===topic)o.selected=true;}));autoText=message.value=t('Me gustaría recibir información sobre:')+' '+topic+'.';showExtras();}
 areaInput.addEventListener('change',()=>{if(autoText&&message.value===autoText)message.value='';syncArea();});
 $$('[name="servicio"]',form).forEach(x=>x.addEventListener('change',showExtras));
 channel.addEventListener('change',()=>{const email=channel.value===t('Email');contact.type=email?'email':'tel';contact.autocomplete=email?'email':'tel';contact.previousElementSibling.textContent=email?t('Email de contacto *'):t('Teléfono / WhatsApp de contacto *');contact.value='';contact.setCustomValidity('');contact.removeAttribute('pattern');if(!email)contact.pattern='[+0-9\\(\\) .\\-]{7,25}';result.hidden=true;});
 const dates=$$('input[type="date"]',form),today=new Date(),dateMin=[today.getFullYear(),String(today.getMonth()+1).padStart(2,'0'),String(today.getDate()).padStart(2,'0')].join('-');dates.forEach(x=>x.min=dateMin);
 const pickup=$('[name="recogida"]',form), dropoff=$('[name="devolucion"]',form);
 if(pickup&&dropoff)pickup.addEventListener('input',()=>{dropoff.min=pickup.value||dateMin;if(dropoff.value&&dropoff.value<pickup.value)dropoff.value='';});
 form.addEventListener('input',()=>{result.hidden=true;});
 form.addEventListener('submit',ev=>{ev.preventDefault();if(!form.reportValidity())return;const data=new FormData(form);if(channel.value!==t('Email')&&!/^\d{7,15}$/.test(contact.value.replace(/\D/g,''))){contact.setCustomValidity(t('Introduce un teléfono con entre 7 y 15 dígitos.'));contact.reportValidity();contact.addEventListener('input',function(){this.setCustomValidity('');},{once:true});return;}if(String(data.get('nombre')).trim().length<2){$('[name="nombre"]',form).setCustomValidity(t('Escribe tu nombre (al menos 2 caracteres).'));$('[name="nombre"]',form).reportValidity();$('[name="nombre"]',form).addEventListener('input',function(){this.setCustomValidity('');},{once:true});return;}if(String(data.get('mensaje')).trim().length<10){notify(t('Describe tu consulta con al menos 10 caracteres.'));return;}const lines=[t('Consulta desde la propuesta web de Punto Hispano'),''];for(const [key,value] of data){if(labels[key]&&String(value).trim())lines.push(t(labels[key])+': '+String(value).trim());}const summary=lines.join('\n'),subject=t('Consulta')+' · '+data.get('area'),to=deptEmail();
 if(String(data.get('_honey')||'').trim())return;
 const showManual=(note)=>{result.innerHTML=(note?`<p class="notice">${note}</p>`:'')+`<h3>${t('Tu consulta está preparada')}</h3><p>${t('Revisa el contenido. Aún no se ha enviado.')}</p><pre>${esc(summary)}</pre><div class="result-actions"><a class="button" href="mailto:${esc(to)}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(summary)}">${t('Abrir en mi correo')}</a><button class="button button-outline" type="button" data-download>${t('Descargar texto')}</button><button class="button button-outline" type="button" data-copy>${t('Copiar')}</button></div><p class="field-note">${t('Envía el mensaje desde tu aplicación de correo. Si no se abre, copia el texto y escríbelo a')} ${esc(to)}.</p>`;result.hidden=false;
 $('[data-download]',result).addEventListener('click',()=>{const url=URL.createObjectURL(new Blob([summary],{type:'text/plain;charset=utf-8'})),a=document.createElement('a');a.href=url;a.download='consulta-punto-hispano.txt';a.click();setTimeout(()=>URL.revokeObjectURL(url),1500);});
 $('[data-copy]',result).addEventListener('click',async()=>{try{await navigator.clipboard.writeText(summary);notify(t('Consulta copiada.'));}catch{const range=document.createRange();range.selectNodeContents($('pre',result));const s=window.getSelection();s.removeAllRanges();s.addRange(range);notify(t('Texto seleccionado. Usa Copiar en tu navegador.'));}});result.scrollIntoView({block:'nearest'});};
 if(!config.formEndpoint){showManual('');return;}
 const key=deptOpt()?.dataset.dept||'otra',payload={_subject:'Consulta web · '+(areaLabels[key]||data.get('area'))+' · '+String(data.get('nombre')).trim(),_template:'table',_captcha:'false'};
 if(channel.value===t('Email'))payload._replyto=String(data.get('contacto')).trim();
 for(const [k,v] of data){if(labels[k]&&String(v).trim())payload[labels[k]]=String(v).trim();}
 payload['Idioma de la web']=document.documentElement.lang;payload['Página']=location.href.split('#')[0];
 const button=$('button[type="submit"]',form),label=button.textContent;button.disabled=true;button.textContent=t('Enviando…');
 fetch(config.formEndpoint+to,{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify(payload)}).then(r=>r.json().then(j=>{if(!r.ok||String(j.success)!=='true')throw new Error(j.message||r.status);})).then(()=>{
  form.reset();channel.dispatchEvent(new Event('change'));syncArea();
  result.innerHTML=`<h3>${t('¡Gracias! Hemos recibido tu consulta.')}</h3><p>${t('La hemos enviado al correo del área')} (${esc(to)}). ${t('Te responderemos lo antes posible.')}</p>`;result.hidden=false;result.scrollIntoView({block:'nearest'});
 }).catch(()=>showManual(t('No hemos podido enviar la consulta automáticamente. Puedes enviarla desde tu correo con el botón de abajo.'))).finally(()=>{button.disabled=false;button.textContent=label;});
 });
 });
 // WhatsApp de cada página: el mensaje inicial ya dice de qué servicio se trata.
 $$('a[data-wa]').forEach(a=>{const topic=a.dataset.wa;a.href=a.href.split('?')[0]+'?text='+encodeURIComponent(t('Hola, me gustaría hacer una consulta.')+(topic?' '+t('Me gustaría recibir información sobre:')+' '+t(topic)+'.':''));});
 if(config.email){$$('a[href^="mailto:"]:not([data-dept-mail])').forEach(a=>{const prior=a.getAttribute('href');a.href='mailto:'+config.email+(prior.includes('?')?'?'+prior.split('?').slice(1).join('?'):'');const tgt=a.querySelector('span')||a;if(tgt.textContent.includes('@')&&!tgt.children.length)tgt.textContent=config.email;});}
 // Activar WhatsApp solo con un número confirmado por la empresa en config.js.
 if(config.whatsapp&&/^\d{8,15}$/.test(config.whatsapp)){const a=$('.floating-contact');a.href='https://wa.me/'+config.whatsapp+'?text='+encodeURIComponent(t('Hola, me gustaría hacer una consulta.'));a.target='_blank';a.rel='noopener noreferrer';a.classList.add('whatsapp');a.setAttribute('aria-label',t('Escribir a Punto Hispano por WhatsApp'));$('svg',a).outerHTML='<svg viewBox="0 0 24 24" width="26" height="26" fill="currentColor" aria-hidden="true"><path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.08-.3-.15-1.26-.46-2.39-1.48-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.14.3-.35.45-.52.15-.18.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.61-.92-2.2-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48s1.07 2.88 1.21 3.07c.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.7.63.71.22 1.36.19 1.87.12.57-.09 1.76-.72 2.01-1.41.25-.7.25-1.29.17-1.41-.07-.13-.27-.2-.57-.35m-5.42 7.4h-.01a9.87 9.87 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 0 1-1.51-5.26c0-5.45 4.44-9.88 9.89-9.88 2.64 0 5.12 1.03 6.99 2.9a9.83 9.83 0 0 1 2.89 7c0 5.45-4.44 9.88-9.88 9.88m8.41-18.3A11.82 11.82 0 0 0 12.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 0 0 5.69 1.45h.01c6.55 0 11.89-5.34 11.89-11.89 0-3.18-1.24-6.17-3.48-8.41Z"/></svg>';$('span',a).textContent='WhatsApp';}

 // Selector de idioma: conservar parámetros (p. ej. vivienda.html?id=h01) y anclas al cambiar.
 const langDetails=$('.lang-switch details');document.addEventListener('click',ev=>{if(langDetails?.open&&!ev.target.closest('.lang-switch'))langDetails.open=false;});document.addEventListener('keydown',ev=>{if(ev.key==='Escape'&&langDetails?.open){langDetails.open=false;$('summary',langDetails).focus();}});
 $$('.lang-switch a').forEach(a=>{if(location.search||location.hash)a.href=a.getAttribute('href').split(/[?#]/)[0]+location.search+location.hash;});
 // Carrusel de reseñas: flechas, puntos, teclado y avance automático suave (se pausa al pasar el ratón o al tocar).
 $$('[data-rv]').forEach(car=>{const track=$('[data-track]',car),cards=$$('.rv-card',track),prev=$('[data-prev]',car),next=$('[data-next]',car),dotsBox=$('[data-dots]',car.parentElement);if(!track||!cards.length)return;
  const step=()=>cards[0].getBoundingClientRect().width+(parseFloat(getComputedStyle(track).columnGap)||22);
  const pages=()=>Math.max(1,Math.round((track.scrollWidth-track.clientWidth)/step())+1);
  const idx=()=>Math.round(track.scrollLeft/step());
  const reduce=()=>matchMedia('(prefers-reduced-motion: reduce)').matches;
  const go=i=>{const n=pages();i=(i+n)%n;track.scrollTo({left:i*step(),behavior:reduce()?'auto':'smooth'});};
  let dots=[],timer,stopped=false;
  const update=()=>{const i=idx();dots.forEach((d,j)=>d.setAttribute('aria-current',j===i?'true':'false'));const over=track.scrollWidth>track.clientWidth+4;prev.disabled=!over||track.scrollLeft<4;next.disabled=!over||track.scrollLeft>track.scrollWidth-track.clientWidth-4;};
  const pause=()=>{stopped=true;clearInterval(timer);};
  const auto=()=>{clearInterval(timer);if(stopped||reduce()||pages()<2)return;timer=setInterval(()=>go(idx()+1),6000);};
  const build=()=>{if(dotsBox){const n=pages();dotsBox.innerHTML=n>1?Array.from({length:n},(_,i)=>`<button type="button" aria-label="${t('Ir a la reseña')} ${i+1}"></button>`).join(''):'';dots=$$('button',dotsBox);dots.forEach((d,i)=>d.addEventListener('click',()=>{go(i);pause();}));}update();};
  prev.addEventListener('click',()=>{go(idx()-1);pause();});next.addEventListener('click',()=>{go(idx()+1);pause();});
  track.addEventListener('keydown',ev=>{if(ev.key==='ArrowRight'){ev.preventDefault();go(idx()+1);pause();}if(ev.key==='ArrowLeft'){ev.preventDefault();go(idx()-1);pause();}});
  let raf;track.addEventListener('scroll',()=>{cancelAnimationFrame(raf);raf=requestAnimationFrame(update);},{passive:true});
  car.addEventListener('mouseenter',()=>clearInterval(timer));car.addEventListener('mouseleave',auto);track.addEventListener('touchstart',pause,{passive:true});car.addEventListener('focusin',()=>clearInterval(timer));
  const ro=new ResizeObserver(build);ro.observe(track);build();auto();});

})();
(()=>{const v=[...document.querySelectorAll('video.card-video,video.reel-video')];if(!v.length)return;const m=matchMedia('(prefers-reduced-motion: reduce)');const set=()=>v.forEach(x=>{if(m.matches){x.removeAttribute('autoplay');x.pause();x.currentTime=0}else{x.play().catch(()=>{})}});set();m.addEventListener?.('change',set);})();
/* Vídeos de fondo que se alternan con fundido (bloque de cursos y cabecera del Inicio). Cada clip se carga justo antes de tocarle. */
const rotateVideos=sel=>{const vs=[...document.querySelectorAll(sel)];if(!vs.length)return;const m=matchMedia('(prefers-reduced-motion: reduce)');
if(vs.length<2){const set=()=>{if(m.matches)vs[0].pause();else vs[0].play().catch(()=>{})};set();m.addEventListener?.('change',set);return}
const FADE=1.6;let i=0,busy=false;vs[0].loop=false;vs[0].autoplay=false;vs[0].preload='auto';vs[0].pause();vs[0].currentTime=0;
const prep=k=>{const v=vs[k%vs.length];if(v.preload!=='auto'){v.preload='auto';v.load()}};prep(1);
const go=()=>{if(busy||m.matches)return;const cur=vs[i],n=(i+1)%vs.length,nx=vs[n];if(nx.readyState<3){prep(n);return}busy=true;nx.currentTime=0;
nx.play().then(()=>{cur.classList.add('is-out');nx.classList.add('is-on');cur.classList.remove('is-on');i=n;prep(n+1);setTimeout(()=>{cur.classList.remove('is-out');cur.pause();cur.currentTime=0;busy=false},FADE*1000+100)}).catch(()=>{busy=false})};
vs.forEach((v,k)=>{v.addEventListener('timeupdate',()=>{if(k===i&&v.duration&&v.duration-v.currentTime<FADE+.3)go()});v.addEventListener('ended',()=>{if(k===i){if(vs[(i+1)%vs.length].readyState<3){v.currentTime=0;v.play().catch(()=>{})}go()}})});
const set=()=>{if(m.matches)vs.forEach(v=>v.pause());else vs[i].play().catch(()=>{})};set();m.addEventListener?.('change',set)};
rotateVideos('video.promo-video');rotateVideos('video.hero-video');
// Digital: red de puntos conectados en la cabecera (canvas ligero; se para fuera de pantalla y con "reducir movimiento").
(()=>{const c=document.querySelector('.tech-net');if(!c)return;const rm=matchMedia('(prefers-reduced-motion: reduce)');if(rm.matches)return;
const x=c.getContext('2d');let w,h,dpr,pts=[],raf=0,vis=true;
const size=()=>{dpr=Math.min(devicePixelRatio||1,2);w=c.clientWidth;h=c.clientHeight;c.width=w*dpr;c.height=h*dpr;x.setTransform(dpr,0,0,dpr,0,0);const n=Math.round(Math.min(70,w*h/16000));pts=Array.from({length:n},()=>({x:Math.random()*w,y:Math.random()*h,vx:(Math.random()-.5)*.35,vy:(Math.random()-.5)*.35,r:Math.random()*1.6+.6}))};
const D=130;const draw=()=>{x.clearRect(0,0,w,h);for(const p of pts){p.x+=p.vx;p.y+=p.vy;if(p.x<0||p.x>w)p.vx*=-1;if(p.y<0||p.y>h)p.vy*=-1}
for(let i=0;i<pts.length;i++){const a=pts[i];for(let j=i+1;j<pts.length;j++){const b=pts[j],dx=a.x-b.x,dy=a.y-b.y,d=Math.hypot(dx,dy);if(d<D){x.strokeStyle=`rgba(255,90,90,${(1-d/D)*.35})`;x.lineWidth=1;x.beginPath();x.moveTo(a.x,a.y);x.lineTo(b.x,b.y);x.stroke()}}}
for(const p of pts){const fade=Math.min(1,p.x/(w*.45));x.fillStyle=`rgba(255,200,200,${.25+.6*fade})`;x.beginPath();x.arc(p.x,p.y,p.r,0,Math.PI*2);x.fill()}
raf=vis&&!document.hidden?requestAnimationFrame(draw):0};
const start=()=>{if(!raf&&vis&&!document.hidden)raf=requestAnimationFrame(draw)};
size();start();let t;addEventListener('resize',()=>{clearTimeout(t);t=setTimeout(size,200)});
new IntersectionObserver(([en])=>{vis=en.isIntersecting;start()}).observe(c);document.addEventListener('visibilitychange',start)})();
