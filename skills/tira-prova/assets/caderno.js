(()=>{
const T={pt:{dica:'Dica',passo:'Próximo passo',tudo:'Ver tudo',esc:'Esconder',como:'Como foi sem olhar?',ok:'Acertei',quase:'Quase',errei:'Errei',feitas:'feitas',fechar:'Fechar',ir:'Ver no caderno',lac:'? toque pra conferir',sort:'Sortear questão',hoje:'Pra revisar hoje',nada:'Nada pra revisar hoje. Sorteie uma questão nova.',todas:'Todas as questões',limpar:'Zerar progresso',conf:'Toque de novo pra zerar',claro:'Claro',escuro:'Escuro'},
en:{dica:'Hint',passo:'Next step',tudo:'Show all',esc:'Hide',como:'How did it go without looking?',ok:'Got it',quase:'Almost',errei:'Missed',feitas:'done',fechar:'Close',ir:'See in notebook',lac:'? tap to check',sort:'Random question',hoje:'Due today',nada:'Nothing due today. Draw a new question.',todas:'All questions',limpar:'Reset progress',conf:'Tap again to reset',claro:'Light',escuro:'Dark'},
es:{dica:'Pista',passo:'Siguiente paso',tudo:'Ver todo',esc:'Ocultar',como:'¿Cómo te fue sin mirar?',ok:'Acerté',quase:'Casi',errei:'Fallé',feitas:'hechas',fechar:'Cerrar',ir:'Ver en el cuaderno',lac:'? toca para comprobar',sort:'Sortear pregunta',hoje:'Para repasar hoy',nada:'Nada para repasar hoy. Sortea una pregunta nueva.',todas:'Todas las preguntas',limpar:'Borrar progreso',conf:'Toca otra vez para borrar',claro:'Claro',escuro:'Oscuro'}};
const root=document.documentElement,t=T[(root.lang||'pt').slice(0,2)]||T.en;root.classList.add('js');
const $=(s,e=document)=>e.querySelector(s),$$=(s,e=document)=>[...e.querySelectorAll(s)];
const el=(n,c,x)=>{const e=document.createElement(n);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
const bt=(x,f,c)=>{const b=el('button',c,x);b.type='button';b.onclick=f;return b};
const K='caderno:'+document.title;let S={};try{S=JSON.parse(localStorage.getItem(K))||{}}catch{}
const grava=()=>{try{localStorage.setItem(K,JSON.stringify(S))}catch{}};
const dia=(d=new Date())=>Math.floor((d-d.getTimezoneOffset()*6e4)/864e5);
const prova=document.body.dataset.prova,faltam=()=>prova?Math.floor(Date.parse(prova)/864e5)-dia():99;
// revisão espaçada: errei=1 dia, quase=2, acertei=dobra; nunca passa da metade do tempo até a prova
const agenda=(v,n)=>{const g=v=='errei'?1:v=='quase'?2:Math.min(4*2**n,30),f=faltam();return dia()+(f>0?Math.max(1,Math.min(g,Math.ceil(f/2))):g)};
// navegação
const nav=$('.barra nav'),secs=$$('main section[id]');
secs.forEach(s=>{const h=$('h2',s);if(!h)return;const a=el('a','',s.dataset.nav||h.textContent);a.href='#'+s.id;nav.append(a)});
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)$$('a',nav).forEach(a=>{const on=a.hash=='#'+e.target.id;a.classList.toggle('aqui',on);if(on)nav.scrollTo({left:a.offsetLeft-20})})}),{rootMargin:'-25% 0px -70%'});secs.forEach(s=>io.observe(s));
const tema=bt(t.escuro,()=>{const e=root.dataset.tema!='escuro';root.dataset.tema=e?'escuro':'claro';tema.textContent=e?t.claro:t.escuro;S._tema=root.dataset.tema;grava()});
if(S._tema=='escuro')tema.click();
// painel do método
const dlg=el('dialog');document.body.append(dlg);dlg.onclick=e=>{if(e.target==dlg)dlg.close()};
document.addEventListener('click',e=>{const a=e.target.closest('a.mt');if(!a||!dlg.showModal)return;const m=document.getElementById(a.hash.slice(1));if(!m)return;e.preventDefault();
const c=m.cloneNode(true);c.removeAttribute('id');$$('[id]',c).forEach(x=>{if(!x.closest('svg'))x.removeAttribute('id')});
const ir=el('a','',t.ir);ir.href=a.hash;ir.onclick=()=>dlg.close();dlg.replaceChildren(bt(t.fechar,()=>dlg.close()),c,ir);if(!dlg.open)dlg.showModal();dlg.scrollTop=0});
// lacunas
const tampa=l=>{l.classList.add('oculta');l.tabIndex=0;l.setAttribute('role','button')};
$$('.lacuna').forEach(l=>{const w=el('span');w.append(...l.childNodes);l.append(w);l.dataset.r=t.lac;tampa(l);const f=()=>{l.classList.remove('oculta');l.removeAttribute('role');l.removeAttribute('tabindex')};l.onclick=f;l.onkeydown=e=>{if(e.key=='Enter'||e.key==' '){e.preventDefault();f()}}});
// questões
const qs=$$('.q[id]'),placar=el('span','placar'),nome=q=>$('h3',q).textContent.split('·')[0].trim();
qs.forEach(q=>{
const dic=$$('.dicas>*',q),pas=$$('.passos>li',q),fim=$$('.resp,.porque',q),cab=$('.dicas',q),ol=$('.passos',q);
const ac=el('div','acoes'),no=el('div','nota');let d=0,p=0;
const pinta=()=>{dic.forEach((x,i)=>x.classList.toggle('fechado',i>=d));cab&&cab.classList.toggle('fechado',!d);
pas.forEach((x,i)=>x.classList.toggle('fechado',i>=p));ol&&ol.classList.toggle('fechado',!p);
const f=p>pas.length;fim.forEach(x=>x.classList.toggle('fechado',!f));bd.hidden=d>=dic.length||p>0;bp.hidden=f;bt2.hidden=f;be.hidden=!d&&!p;no.hidden=!f};
const bd=bt(t.dica,()=>{d++;pinta()}),bp=bt(t.passo,()=>{p++;pinta()},'forte'),bt2=bt(t.tudo,()=>{p=pas.length+1;pinta()}),be=bt(t.esc,()=>q.fecha());
q.fecha=()=>{d=p=0;$$('.lacuna',q).forEach(tampa);pinta()};ac.append(bp,bd,bt2,be);
no.append(el('span','',t.como));const vs=['ok','quase','errei'].map(v=>{const b=bt(t[v],()=>{const a=S[q.id]||{n:0},n=v=='ok'?a.n+(a.d==dia()?0:1):0;S[q.id]={v,n,d:dia(),r:agenda(v,Math.max(0,n-1))};grava();estado()});b.dataset.v=v;return b});no.append(...vs);
q.estado=()=>vs.forEach(b=>b.setAttribute('aria-pressed',String(S[q.id]?.v==b.dataset.v)));
q.append(ac,no);pinta()});
// treino misto
const tr=$('[data-treino]');let ult='';const vai=q=>{q.fecha();$$('.alvo').forEach(x=>x.classList.remove('alvo'));q.classList.add('alvo');q.scrollIntoView({block:'start'})};
const devidas=()=>qs.filter(q=>S[q.id]&&S[q.id].r<=dia());
const sorteia=()=>{const peso=q=>{const s=S[q.id];return !s?2:s.r<=dia()?3:s.v=='ok'?0:1};
let c=qs.filter(q=>q.dataset.tema!=ult);if(!c.length)c=qs;const m=Math.max(...c.map(peso));c=c.filter(q=>peso(q)==m);const q=c[Math.random()*c.length|0];ult=q.dataset.tema;vai(q)};
const lista=a=>{const u=el('ul','lista-q');a.forEach(q=>{const l=el('li'),k=el('a',S[q.id]?.v||'',nome(q));k.href='#'+q.id;k.onclick=e=>{e.preventDefault();vai(q)};l.append(k);u.append(l)});return u};
const box=el('div');if(tr&&qs.length){const z=bt(t.limpar,()=>{if(z.dataset.c){qs.forEach(q=>delete S[q.id]);grava();estado();delete z.dataset.c;z.textContent=t.limpar}else{z.dataset.c=1;z.textContent=t.conf}});
const a=el('div','acoes');a.append(bt(t.sort,sorteia,'forte'),z);tr.append(a,box)}
const estado=()=>{placar.textContent=qs.length?`${qs.filter(q=>S[q.id]).length}/${qs.length} ${t.feitas}`:'';qs.forEach(q=>q.estado());
if(tr){const d=devidas();box.replaceChildren(el('h3','',t.hoje),d.length?lista(d):el('p','',t.nada),el('h3','',t.todas),lista(qs))}};
$('.barra .folha').append(placar,tema);estado();
})();
