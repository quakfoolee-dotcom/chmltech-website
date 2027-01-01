import {loadPyodide} from '../../py/314.0.8/pyodide.mjs';
let runtime;
let pending = Promise.resolve();
self.onmessage = event => { pending = pending.then(() => runOne(event)); };
const runOne=async({data:{id,code}})=>{
 const send=(type,extra={})=>self.postMessage({id,type,...extra});
 const fresh=!runtime;
 try{
  if(fresh)send('status',{text:'Loading Python…'});
  runtime ||= await loadPyodide({indexURL:import.meta.url.startsWith('file:')?new URL('../../py/314.0.8/',import.meta.url).pathname:new URL('../../py/314.0.8/',import.meta.url).href});
  const start=performance.now();
  let length=0,error='';
  const print=s=>{const was=length;length+=s.length+1;if(length<=200000)send('out',{text:s+'\n'});else if(was<=200000)send('flood')};
  runtime.setStdout({batched:print});runtime.setStderr({batched:print});
  send('running');
  const globals=runtime.toPy({__name__:'__main__'});
  try{const result=await runtime.runPythonAsync(code,{globals,filename:'script.py'});result?.destroy?.()}
  catch(e){error=String(e)}
  finally{globals.destroy()}
  send('done',{ms:performance.now()-start,error,figs:[],fresh});
 }catch(e){send('failed',{text:String(e)})}
};
