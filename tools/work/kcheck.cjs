const katex=require('/home/claude/power-prep-web/node_modules/katex');const fs=require('fs');
const macros={'\\given':'{#1}','\\find':'{#1}','\\fx':'{#1}','\\ans':'{#1}'};let bad=0;
for(const f of process.argv.slice(2)){const s=fs.readFileSync(f,'utf8');
 const re=/\$\$([\s\S]+?)\$\$|\$([^$\n]+?)\$/g;let m;
 while((m=re.exec(s))){const tex=m[1]||m[2];try{katex.renderToString(tex,{throwOnError:true,displayMode:!!m[1],macros:{...macros}})}catch(e){bad++;console.log(f.split('/').slice(-3).join('/'),'|',tex.slice(0,80),'|',e.message.slice(0,100))}}}
console.log('errors',bad);
