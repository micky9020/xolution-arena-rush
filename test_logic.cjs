const fs=require('fs'),vm=require('vm'),assert=require('assert/strict');
class El{constructor(){this.children=[];this.dataset={};this.style={};this.textContent='';this.hidden=false;this.value='';this.className='';this.classList={toggle(){}}} append(...e){this.children.push(...e)} replaceChildren(){this.children=[]} addEventListener(){} setAttribute(){} querySelector(){return this.glyph??=new El()} focus(){} }
const els=new Map(),get=id=>{if(!els.has(id))els.set(id,new El());return els.get(id)};
let now=0; const store=new Map();
const ctx={document:{getElementById:get,createElement:()=>new El(),body:new El(),documentElement:new El(),addEventListener(){}},window:{addEventListener(){}},location:{hash:''},localStorage:{getItem:k=>store.get(k),setItem:(k,v)=>store.set(k,v)},performance:{now:()=>now},requestAnimationFrame:()=>1,cancelAnimationFrame(){},console};
vm.createContext(ctx);vm.runInContext(fs.readFileSync(__dirname+'/index.html','utf8').split('<script>')[1].split('</script>')[0],ctx);
const run=s=>vm.runInContext(s,ctx), checks=[],frames=[];function test(n,cond){assert.ok(cond,n);checks.push(n)};
run('start()');test('3 active choices initially',run('Object.keys(active).length===3'));
now=250;run('choose(+Object.keys(active).find(k=>active[k]===target))');test('correct selection scores and streak grows',run('score>0&&streak===1&&hits===1'));
now=400;run('choose(+Object.keys(active).find(k=>active[k]!==target))');test('wrong choice penalises score and resets streak',run('streak===0&&errors===1'));
now=16000;run('loop(16000)');test('phase 2 has 4 choices',run('Object.keys(active).length===4'));
now=31000;run('loop(31000)');test('phase 3 has 5 choices',run('Object.keys(active).length===5'));
now=45000;run('loop(45000)');test('time expires at 45 seconds',run('state==="finished"'));test('score is saved',store.size===1);
run('ready()');test('reset returns to ready',run('state==="ready"&&score===0'));test('leaderboard persists',run('readScores().length===1'));
for(let i=0;i<10;i++){run('start()');now+=45000;run('loop(performance.now())');run('ready()')}
test('10 repeated sessions reset cleanly',run('state==="ready"'));test('leaderboard capped at eight',run('board.length===8'));
run('start()');const origin=now;
for(let i=0;i<=90;i++){now=origin+i*500;run('loop(performance.now())');if(i%2===1&&i<90)run('choose(+Object.keys(active).find(k=>active[k]===target))');frames.push(run('JSON.stringify({state,score,hits,errors,misses,streak,target,active,elapsed:performance.now()-startTime,player,board})'))}
fs.writeFileSync(__dirname+'/demo_frames.json','['+frames.join(',')+']');
console.log(JSON.stringify({passed:checks.length,scope:'JavaScript logic in VM with DOM/storage stubs; not real browser rendering or browser event testing',checks},null,2));
