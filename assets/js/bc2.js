/* Business Central series Part 2: calculator (source: content/articles/bc/p2.py, written by bc_articles.py). Needs econ.js. */
(function(){
const OUT={
 q1:['Layer 4: Copilot features','Use analysis assist on the list, or ask Microsoft Copilot. Check totals against a standard report the first few times.'],
 q2:['Layer 5 or 6: an agent','If it is vendor invoices, customer order emails or expense receipts, use the built-in agent (Layer 5). Anything else that must read documents needs a custom agent: the agent designer (Layer 5, in preview) or your own agent (Layer 6), with a person approving the result.'],
 q3x:['Layer 2: a built-in approval workflow','Built-in workflows already email approvers, so Outlook is covered. If approvers must act from Teams or the Power Automate approvals centre, use a Power Automate approval flow (Layer 3) instead; Business Central lists it alongside its own workflows.'],
 q3:['Layer 2: a built-in approval workflow','Copy a Microsoft template (names start with MS-), set the approver on the Approval User Setup page, and make sure the job queue and email are running.'],
 q4:['Layer 1: a job queue entry','Schedule it as a job queue entry and avoid running it at the same time as posting jobs.'],
 q4x:['Layer 3: a scheduled Power Automate flow','A job queue entry cannot reach Teams or SharePoint. Use a scheduled flow with the Business Central connector, kept in the app\u2019s context for licensing.'],
 q5:['Layer 3: a Power Automate flow','Use the Business Central connector: an automated flow for events, or an instant flow from the Automate menu. Keep it in the app\u2019s context for licensing.'],
 none:['Start with standard features','Check whether a standard report, a recurring journal or a saved analysis view already does it before you automate.']};
function ans(q){const e=document.querySelector('input[name='+q+']:checked');return e&&e.value==='y';}
function upd(){let k='none';if(ans('q1')&&!ans('q2'))k='q1';else if(ans('q2'))k='q2';else if(ans('q3'))k=ans('q5')?'q3x':'q3';else if(ans('q4'))k=ans('q5')?'q4x':'q4';else if(ans('q5'))k='q5';
 document.getElementById('lc_layer').textContent=OUT[k][0];document.getElementById('lc_why').textContent=OUT[k][1];}
document.querySelectorAll('.lc input').forEach(i=>i.addEventListener('change',upd));upd();
})();
