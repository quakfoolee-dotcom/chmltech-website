import {loadPyodide} from '../../py/314.0.8/pyodide.mjs';
self.onmessage=async({data})=>{try{let lines=[];const py=await loadPyodide({indexURL:new URL('../../py/314.0.8/',self.location.href).href,stdout:s=>lines.push(s),stderr:s=>lines.push(s)});await py.runPythonAsync(data);self.postMessage(lines.join('\n')||'Execution finished.')}catch(e){self.postMessage(String(e))}}
