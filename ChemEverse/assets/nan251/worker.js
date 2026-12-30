import {loadPyodide} from '../../py/314.0.8/pyodide.mjs';
let engine;
self.onmessage=async ({data})=>{
 let globals, output='';
 const write=line=>{if(output.length<32000)output+=line+'\n'};
 try{
  engine ||= await loadPyodide({indexURL:new URL('../../py/314.0.8/',self.location.href).href});
  engine.setStdout({batched:write});engine.setStderr({batched:write});
  globals=engine.toPy({__name__:'__main__'});
  await engine.runPythonAsync(data.source,{globals,filename:'example.py'});
  let values=data.names.map(name=>globals.get(name));
  postMessage({output:output.trimEnd().slice(0,32000),values:values.map(v=>typeof v==='number'?v:null)});
 }catch(e){
  const msg=String(e.message||e);postMessage({error:msg.includes('File "example.py"')?msg.slice(msg.lastIndexOf('File "example.py"')):msg.slice(-650)});
 }finally{globals?.destroy()}
};
