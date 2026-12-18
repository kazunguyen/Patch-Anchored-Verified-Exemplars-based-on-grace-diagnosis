// minimal DOM stub to run the page script and render cards
const fs=require('fs');const h=fs.readFileSync(process.argv[2],'utf8');
const blocks={};for(const id of ['data','replies']){const m=h.split('<script type="text/plain" id="'+id+'">')[1].split('</script>')[0];blocks[id]=m}
const els={};const mk=id=>els[id]||(els[id]={id,innerHTML:'',textContent:blocks[id]||'',value:'',className:'',classList:{toggle(){},add(){},remove(){},contains(){return false}},addEventListener(){},setAttribute(){},style:{},dataset:{},checked:false});
global.document={getElementById:mk,addEventListener(){},querySelectorAll:()=>[],activeElement:null};
global.localStorage={getItem:()=>null,setItem(){}};global.window={};global.matchMedia=()=>({matches:false});
const s=h.split('<script>').pop().split('</script>')[0];eval(s);
const html=els.list.innerHTML;console.log('cards',(html.match(/<article/g)||[]).length,'flip',(html.match(/class="flip/g)||[]).length,'stats',els.stats.innerHTML.length>0);
