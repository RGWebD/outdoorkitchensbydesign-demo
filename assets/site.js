(()=>{
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches, FINE=matchMedia('(pointer:fine)').matches;
const $=(s,c=document)=>c.querySelector(s), $$=(s,c=document)=>[...c.querySelectorAll(s)];
const body=document.body;
/* intro: once per session */
const intro=$('.intro');
if(intro){
  let seen=false;try{seen=sessionStorage.getItem('okbd-intro')}catch(e){}
  if(RM||seen){intro.remove()}else{
    const end=()=>{intro.classList.add('done');setTimeout(()=>intro.remove(),1000);try{sessionStorage.setItem('okbd-intro','1')}catch(e){}};
    setTimeout(end,2300);intro.addEventListener('click',end);addEventListener('keydown',e=>{if(e.key==='Escape')end()},{once:true});
  }
}
/* header */
const hdr=$('.hdr'),prog=$('.progress'),mbar=$('.mbar');
const onScroll=()=>{const y=scrollY;hdr.classList.toggle('scrolled',y>40);
  const h=document.documentElement.scrollHeight-innerHeight;prog.style.setProperty('--sp',h>0?y/h:0);
  if(mbar)mbar.classList.toggle('show',y>innerHeight*.6)};
addEventListener('scroll',onScroll,{passive:true});onScroll();
const menu=$('.menu'),nav=$('#nav');
if(menu){menu.addEventListener('click',()=>{const o=menu.getAttribute('aria-expanded')!=='true';menu.setAttribute('aria-expanded',o);menu.setAttribute('aria-label',o?'Close menu':'Open menu');nav.classList.toggle('open',o);body.style.overflow=o?'hidden':''});
  addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('open'))menu.click()});
  $$('a',nav).forEach(a=>a.addEventListener('click',()=>{if(nav.classList.contains('open'))menu.click()}))}
/* demo pill */
const demo=$('.demo');if(demo){try{if(sessionStorage.getItem('okbd-demo'))demo.classList.add('gone')}catch(e){};$('button',demo).onclick=()=>{demo.classList.add('gone');try{sessionStorage.setItem('okbd-demo','1')}catch(e){}}}
/* split text */
$$('.split').forEach(el=>{
  const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const f=document.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(t=>{if(!t)return;if(/^\s+$/.test(t)){f.appendChild(document.createTextNode(t));return}const w=document.createElement('span');w.className='w';const i=document.createElement('span');i.textContent=t;w.appendChild(i);f.appendChild(w)});c.replaceWith(f)}else if(c.nodeType===1&&!c.classList.contains('w'))walk(c)})};
  walk(el);$$('.w>span',el).forEach((s,i)=>s.style.transitionDelay=(i*0.07+(intro&&!RM?0.2:0))+'s');
});
/* reveal */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('[data-r],.split').forEach(el=>io.observe(el));
const heroSplit=$('.hero .split, .phero .split');if(heroSplit)setTimeout(()=>heroSplit.classList.add('in'),intro&&!RM?2100:150);
/* counters */
const cio=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;cio.unobserve(e.target);const el=e.target,t=parseFloat(el.dataset.count),dec=+(el.dataset.dec||0),suf=el.dataset.suffix||'',com='comma' in el.dataset;
  const fmt=v=>{let s=v.toFixed(dec);if(com)s=Number(s).toLocaleString('en-US');return s+suf};
  if(RM){el.textContent=fmt(t);return}const t0=performance.now(),d=1800;const step=n=>{const p=Math.min(1,(n-t0)/d),ez=1-Math.pow(1-p,4);el.textContent=fmt(t*ez);if(p<1)requestAnimationFrame(step);else el.textContent=fmt(t)};requestAnimationFrame(step)}),{threshold:.5});
$$('[data-count]').forEach(el=>cio.observe(el));
/* open status (America/New_York) */
const H=(window.OKBD||{}).hours;
if(H){const fmtT=m=>{let h=Math.floor(m/60),mi=m%60,ap=h>=12?'PM':'AM';h=h%12||12;return h+(mi?':'+String(mi).padStart(2,'0'):'')+' '+ap};
  const now=new Date(),parts=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'short',hour:'numeric',minute:'numeric',hour12:false}).formatToParts(now);
  const g=t=>parts.find(p=>p.type===t).value,dmap={Sun:0,Mon:1,Tue:2,Wed:3,Thu:4,Fri:5,Sat:6},d=dmap[g('weekday')],m=(+g('hour')%24)*60+(+g('minute'));
  const names=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];let txt,cls;
  const today=H[d];
  if(today&&m>=today[0]&&m<today[1]){txt='Showroom open now · until '+fmtT(today[1]);cls='open'}
  else{let k=1,nd;if(today&&m<today[0]){txt='Opens today at '+fmtT(today[0])}else{while(k<8){nd=(d+k)%7;if(H[nd])break;k++}txt='Closed now · opens '+(k===1?'tomorrow':names[nd])+' at '+fmtT(H[nd][0])}cls='closed'}
  $$('[data-status]').forEach(s=>{s.textContent=txt;s.classList.add(cls)});
  const row=$(`.hrs tr[data-day="${(d+6)%7}"]`);if(row)row.classList.add('today');
}
/* embers canvas */
$$('canvas.embers').forEach(cv=>{
  const ctx=cv.getContext('2d');let W,Hh,parts=[],run=false,raf;const N=+cv.dataset.n||50;const dpr=Math.min(devicePixelRatio||1,2);
  const spr=document.createElement('canvas');spr.width=spr.height=32;const sx=spr.getContext('2d');const gr=sx.createRadialGradient(16,16,0,16,16,16);gr.addColorStop(0,'rgba(255,220,140,1)');gr.addColorStop(.3,'rgba(255,140,40,.8)');gr.addColorStop(1,'rgba(255,80,0,0)');sx.fillStyle=gr;sx.fillRect(0,0,32,32);
  const size=()=>{const r=cv.getBoundingClientRect();W=r.width;Hh=r.height;cv.width=W*dpr;cv.height=Hh*dpr;ctx.setTransform(dpr,0,0,dpr,0,0)};
  const mk=(init)=>({x:Math.random()*W,y:init?Math.random()*Hh:Hh+10,r:.8+Math.random()*2.2,vy:.3+Math.random()*1.1,vx:(Math.random()-.5)*.4,ph:Math.random()*6.28,life:1,dec:.0015+Math.random()*.004});
  const reset=()=>{size();const n=Math.round(N*Math.min(1.4,W/1200)+8);parts=Array.from({length:n},()=>mk(true))};
  const draw=()=>{ctx.clearRect(0,0,W,Hh);ctx.globalCompositeOperation='lighter';for(const p of parts){p.y-=p.vy;p.ph+=.03;p.x+=p.vx+Math.sin(p.ph)*.35;p.life-=p.dec;if(p.y<-10||p.life<=0)Object.assign(p,mk(false));const s=p.r*6;ctx.globalAlpha=Math.max(0,p.life)*.9;ctx.drawImage(spr,p.x-s/2,p.y-s/2,s,s)}ctx.globalAlpha=1};
  const loop=()=>{draw();if(run)raf=requestAnimationFrame(loop)};
  reset();addEventListener('resize',()=>{reset();if(RM)draw()});
  if(RM){draw();return}
  new IntersectionObserver(es=>{run=es[0].isIntersecting;if(run){cancelAnimationFrame(raf);loop()}}).observe(cv);
});
/* parallax collage */
const cls=$$('.cl[data-speed]');
if(cls.length&&!RM&&matchMedia('(min-width:1001px)').matches){const col=$('.collage');const upd=()=>{const r=col.getBoundingClientRect();const p=(r.top+r.height/2-innerHeight/2);cls.forEach(c=>{c.style.setProperty('--p',p.toFixed(1));c.style.setProperty('--sp',c.dataset.speed)})};addEventListener('scroll',upd,{passive:true});upd()}
/* magnetic + tilt */
if(FINE&&!RM){
  $$('.mag').forEach(b=>{b.addEventListener('pointermove',e=>{const r=b.getBoundingClientRect();b.style.transform=`translate(${(e.clientX-r.left-r.width/2)*.18}px,${(e.clientY-r.top-r.height/2)*.28}px)`});b.addEventListener('pointerleave',()=>b.style.transform='')});
  $$('.tilt').forEach(c=>{c.addEventListener('pointermove',e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.transform=`perspective(1000px) rotateY(${x*7}deg) rotateX(${-y*7}deg) translateY(-6px)`});c.addEventListener('pointerleave',()=>c.style.transform='')});
}
/* reviews carousel */
$$('[data-car]').forEach(car=>{const tr=$('.rv-track',car),sl=$$('.rv-slide',tr),dots=$('.rv-dots',car);let i=0,t;
  sl.forEach((s,k)=>{const b=document.createElement('button');b.setAttribute('aria-label','Show review '+(k+1));b.onclick=()=>go(k);dots.appendChild(b)});
  const go=k=>{i=(k+sl.length)%sl.length;tr.style.transform=`translateX(${-i*100}%)`;$$('button',dots).forEach((b,j)=>b.setAttribute('aria-current',j===i));sl.forEach((s,j)=>s.setAttribute('aria-hidden',j!==i))};
  $('.rv-prev',car).onclick=()=>go(i-1);$('.rv-next',car).onclick=()=>go(i+1);
  const play=()=>{if(!RM){clearInterval(t);t=setInterval(()=>go(i+1),7000)}};const stop=()=>clearInterval(t);
  car.addEventListener('mouseenter',stop);car.addEventListener('mouseleave',play);car.addEventListener('focusin',stop);car.addEventListener('focusout',play);
  let sx=null;tr.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});tr.addEventListener('touchend',e=>{if(sx==null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>40)go(i+(dx<0?1:-1));sx=null});
  go(0);play()});
/* lightbox */
let lb;const openLB=(list,idx,opener)=>{
  if(!lb){lb=document.createElement('div');lb.className='tlb';lb.setAttribute('role','dialog');lb.setAttribute('aria-modal','true');lb.setAttribute('aria-label','Photo viewer');
    lb.innerHTML='<img class="tlb-img" alt=""><p class="tlb-cap"></p><button class="tlb-p" aria-label="Previous photo">‹</button><button class="tlb-n" aria-label="Next photo">›</button><button class="tlb-x" aria-label="Close">×</button>';document.body.appendChild(lb)}
  let i=idx;const im=$('.tlb-img',lb),cap=$('.tlb-cap',lb);
  const show=()=>{const b=list[i];const src=b.dataset.full;const a=$('img',b).alt;im.src=src;im.alt=a;cap.textContent=a+'  ('+(i+1)+' / '+list.length+')'};
  const close=()=>{lb.classList.remove('open');document.removeEventListener('keydown',key);body.style.overflow='';opener&&opener.focus()};
  const key=e=>{if(e.key==='Escape')close();else if(e.key==='ArrowRight'){i=(i+1)%list.length;show()}else if(e.key==='ArrowLeft'){i=(i-1+list.length)%list.length;show()}
    else if(e.key==='Tab'){const f=$$('button',lb);const k=f.indexOf(document.activeElement);e.preventDefault();f[(k+(e.shiftKey?-1:1)+f.length)%f.length].focus()}};
  $('.tlb-x',lb).onclick=close;$('.tlb-n',lb).onclick=()=>{i=(i+1)%list.length;show()};$('.tlb-p',lb).onclick=()=>{i=(i-1+list.length)%list.length;show()};
  lb.onclick=e=>{if(e.target===lb)close()};let sx=null;lb.ontouchstart=e=>sx=e.touches[0].clientX;lb.ontouchend=e=>{if(sx==null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>40){i=(i+(dx<0?1:-1)+list.length)%list.length;show()}sx=null};
  show();lb.classList.add('open');body.style.overflow='hidden';document.addEventListener('keydown',key);$('.tlb-x',lb).focus()};
document.addEventListener('click',e=>{const b=e.target.closest('[data-full]');if(!b)return;const box=b.closest('[data-lb]');if(box&&box.dataset.dragged==='1'){e.preventDefault();return}
  const list=$$('[data-full]',box||document).filter(x=>!x.closest('.hide'));openLB(list,list.indexOf(b),b)});
/* drag strip */
$$('.fstrip').forEach(s=>{let down=false,x0,sl0,moved=0;
  s.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse')return;down=true;moved=0;x0=e.clientX;sl0=s.scrollLeft;s.dataset.dragged='0'});
  addEventListener('pointermove',e=>{if(!down)return;const dx=e.clientX-x0;moved=Math.max(moved,Math.abs(dx));if(moved>6){s.classList.add('drag');s.dataset.dragged='1'}s.scrollLeft=sl0-dx});
  addEventListener('pointerup',()=>{if(!down)return;down=false;s.classList.remove('drag');setTimeout(()=>s.dataset.dragged='0',50)});
  if(!RM){let v=0;s.addEventListener('wheel',e=>{if(Math.abs(e.deltaY)>Math.abs(e.deltaX)&&e.shiftKey){s.scrollLeft+=e.deltaY;e.preventDefault()}},{passive:false})}});
/* gallery filters */
const chips=$$('.fchip');if(chips.length){const tiles=$$('.gwall .tile');chips.forEach(c=>c.onclick=()=>{chips.forEach(x=>x.setAttribute('aria-pressed',x===c));const f=c.dataset.f;tiles.forEach(t=>t.classList.toggle('hide',f!=='all'&&!t.dataset.cat.split(' ').includes(f)))})}
/* timeline draw */
const tl=$('.tl');if(tl){const steps=$$('.tl-step',tl);const upd=()=>{const r=tl.getBoundingClientRect();const p=Math.min(1,Math.max(0,(innerHeight*.65-r.top)/r.height));tl.style.setProperty('--tp',RM?1:p.toFixed(3));
  steps.forEach(s=>{const sr=s.getBoundingClientRect();if(RM||sr.top<innerHeight*.72)s.classList.add('lit')})};addEventListener('scroll',upd,{passive:true});addEventListener('resize',upd);upd()}
/* design studio */
const sf=$('#studio-form');if(sf){
  const tabs=$$('.st-tabs [role=tab]'),img=$('.st-img'),nm=$('.st-name'),ds=$('.st-desc'),panel=$('#studio-panel'),out=$('.brief-tx'),send=$('.studio-send');
  const state={style:tabs[0].textContent.replace(/^\d+/,'').trim()};
  const fills={'Level 1 Granite':'url(#gr-ctr)','Polished Granite':'#1c1a19','Leathered Granite':'#5a5047','Sandstone':'#cdb48c'};
  const fin={'Hardie Trim Board & Lap Siding':'url(#pt-siding)','Stucco':'#e9dccb','Stacked Stone':'url(#pt-stone)','Panel Stone':'url(#pt-panel)','Travertine / Porcelain':'url(#pt-trav)','Hardie Shiplap':'url(#pt-shiplap)'};
  const tile={coastal:'#3d8f9a',rustic:'#8a6a48',contemporary:'#9aa5ad',mediterranean:'#b4683f',modern:'#2f3236'};
  const pick=(g,v)=>{const grp=$(`[data-group="${g}"]`);$$('button',grp).forEach(b=>b.setAttribute('aria-checked',b.dataset.v===v))};
  const val=g=>{const b=$(`[data-group="${g}"] [aria-checked=true]`);return b?b.dataset.v:''};
  const render=()=>{const c=val('Countertop'),f=val('Exterior finish'),adds=$$('.chks input:checked').map(i=>i.value);
    $('.e-ctr').setAttribute('fill',fills[c]||'#333');$('.e-base').setAttribute('fill',fin[f]||'#ccc');$('.e-tile').setAttribute('fill',tile[state.key]||'#3d6f7a');
    $('.e-led').style.opacity=adds.includes('LED Under Counter Lighting')?1:0;$('.e-hood-g').style.opacity=adds.includes('Custom Wall Mounted Hood System')?1:0;
    $('.e-fire').style.opacity=(adds.includes('Isokern Wood Burning or Gas Fireplace')||adds.includes('Electric Fireplace Wall'))?1:0;$('.e-pit').style.opacity=adds.includes('Matching Fire Pit / Fire Table')?1:0;
    const txt=`${state.style} style · ${c} countertop · ${f} exterior · Signature Package (6" glass tile backsplash, gas safety vents)`+(adds.length?' · Add-ons: '+adds.join(', '):'');
    out.textContent=txt;
    send.href='mailto:markallen@OutdoorKitchensByDesign.com?subject='+encodeURIComponent('Outdoor kitchen wish list: '+state.style)+'&body='+encodeURIComponent('Hi Mark,\n\nHere is my outdoor kitchen wish list from your website:\n\n'+txt.split(' · ').join('\n')+'\n\nMy name:\nMy phone:\nMy town:\n\nThanks!')};
  const sel=(t,focus)=>{tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1});if(focus)t.focus();panel.setAttribute('aria-labelledby',t.id);
    state.style=t.textContent.replace(/^\d+/,'').trim();state.key=t.dataset.style;img.classList.add('swap');setTimeout(()=>{img.src=t.dataset.img;img.alt=t.dataset.alt;img.onload=()=>img.classList.remove('swap');if(img.complete)img.classList.remove('swap')},RM?0:250);
    nm.textContent=state.style;ds.textContent=t.dataset.desc;pick('Countertop',t.dataset.counter);pick('Exterior finish',t.dataset.finish);render()};
  tabs.forEach((t,k)=>{t.onclick=()=>sel(t);t.onkeydown=e=>{let n=null;if(e.key==='ArrowRight')n=k+1;if(e.key==='ArrowLeft')n=k-1;if(e.key==='Home')n=0;if(e.key==='End')n=tabs.length-1;if(n!==null){e.preventDefault();sel(tabs[(n+tabs.length)%tabs.length],true)}}});
  $$('.chips-pick').forEach(g=>{const bs=$$('button',g);bs.forEach((b,k)=>{b.onclick=()=>{pick(g.dataset.group,b.dataset.v);render()};b.onkeydown=e=>{if(e.key==='ArrowRight'||e.key==='ArrowDown'||e.key==='ArrowLeft'||e.key==='ArrowUp'){e.preventDefault();const n=bs[(k+(e.key==='ArrowRight'||e.key==='ArrowDown'?1:-1)+bs.length)%bs.length];n.click();n.focus()}}})});
  $$('.chks input').forEach(i=>i.onchange=render);sf.addEventListener('submit',e=>e.preventDefault());
  state.key=tabs[0].dataset.style;sel(tabs[0]);sf._ready=true}
/* brand search */
const bq=$('#bq');if(bq){const cards=$$('.bcard'),cnt=$('.b-count'),empty=$('.b-empty');const orig=new Map(cards.map(c=>[c,$('.b-lines',c).innerHTML]));
  bq.addEventListener('input',()=>{const q=bq.value.trim().toLowerCase();let n=0;cards.forEach(c=>{const ul=$('.b-lines',c);ul.innerHTML=orig.get(c);const hit=!q||c.dataset.text.includes(q);c.hidden=!hit;if(hit)n++;
    if(q&&hit){const d=$('details',c);d.open=true;$$('li',ul).forEach(li=>{const t=li.textContent,ix=t.toLowerCase().indexOf(q);if(ix>-1){li.innerHTML='';li.append(t.slice(0,ix));const m=document.createElement('mark');m.textContent=t.slice(ix,ix+q.length);li.append(m,t.slice(ix+q.length))}})}});
    cnt.textContent=q?n+' brand'+(n===1?'':'s')+' match':'';empty.hidden=n>0})}
/* contact form -> mailto */
const cf=$('#cform');if(cf){cf.addEventListener('submit',e=>{e.preventDefault();const f=new FormData(cf);const b=`Name: ${f.get('name')}\nPhone: ${f.get('phone')}\nTown: ${f.get('town')}\nProject: ${f.get('project')}\n\n${f.get('details')}`;
  location.href='mailto:markallen@OutdoorKitchensByDesign.com?subject='+encodeURIComponent('Project inquiry: '+f.get('project'))+'&body='+encodeURIComponent(b)})}
})();
