import {loadPyodide} from '../py/314.0.8/pyodide.mjs'
self.onmessage=async e=>{try{let output=[];const py=await loadPyodide({indexURL:new URL('../py/314.0.8/',self.location.href).href,stdout:t=>output.push(t),stderr:t=>output.push(t)});await py.runPythonAsync(e.data);self.postMessage(output.join('\n')||'Execution finished.')}catch(err){self.postMessage(String(err))}}
