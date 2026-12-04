/* AI Leadership series Part 4: interactive figure (source: content/articles/ail/p4.py, written by ail_articles.py). */
(function(){
var box=document.getElementById('ail4-pol'); if(!box) return;
function g(id){return document.getElementById(id)}
function v(id){return (g(id).value||'').trim()}
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
var TXT='';
function build(){var co=v('pol_co')||'Our company',lead=v('pol_lead')||'the owner',tools=v('pol_tools')||'the AI tools listed by '+lead;
 var S=[];
 S.push(['Purpose','This policy explains how people at '+co+' may use artificial intelligence (AI) tools at work, so we get the benefits safely. It applies to everyone who works for us, including contractors.']);
 S.push(['Who is responsible',lead.charAt(0).toUpperCase()+lead.slice(1)+' is responsible for AI use, keeps the list of approved tools and the register of AI uses, and answers questions about this policy.']);
 S.push(['Approved tools','Use only '+tools+', with your company account. Do not use personal or free AI accounts for company work. Ask '+lead+' before trying a new AI tool or turning on an AI feature in existing software.']);
 S.push(['What data may go into AI','Green (public or harmless information): any approved tool. Amber (internal business information such as procedures, quotes and item data): approved business accounts only. Red (sensitive information such as passwords, banking details'+(g('pol_pi').checked?', personal information about customers or staff':'')+(g('pol_client').checked?', clients’ confidential files':'')+', health or payroll records): never, unless '+lead+' has approved a specific tool for that purpose.']);
 var chk='A person must check AI output before it is used for quotes, prices, contract terms, payments'+(g('pol_cust').checked?', messages to customers':'')+' and anything about a person’s job, pay or credit. You are responsible for any work you submit, whether or not AI helped.';
 S.push(['Human checks',chk]);
 var open='Tell colleagues when AI drafted a document they rely on.';
 if(g('pol_bot').checked)open+=' When AI answers customers directly, tell them they are dealing with an AI tool, use only approved information, and make it easy to reach a person.';
 if(g('pol_qc').checked)open+=' If a decision about a person is based only on automated processing, we tell them, explain on request the information and main factors used, and tell them of their right to have that information corrected, and give them the chance to submit observations to someone who can review the decision (Quebec privacy law).';
 if(g('pol_on').checked)open+=' Our public job postings in Ontario say whether AI is used to screen, assess or select applicants.';
 S.push(['Being open',open]);
 S.push(['When something goes wrong','If AI produces something wrong, or data goes where it should not, tell '+lead+' the same day. We log mistakes without blame so we can fix the cause.']);
 S.push(['Review','We keep a register of every AI use case with its tool, data, human check and owner. '+lead.charAt(0).toUpperCase()+lead.slice(1)+' reviews this policy and the register every three months.']);
 TXT=co+' – AI use policy\n\n'+S.map(function(x,i){return (i+1)+'. '+x[0]+'\n'+x[1]}).join('\n\n');
 g('pol_doc').innerHTML='<p class="ail-pol-h">'+esc(co)+': AI use policy</p>'+S.map(function(x,i){return '<p><b>'+(i+1)+'. '+esc(x[0])+'.</b> '+esc(x[1])+'</p>'}).join('')+'<p class="ail-pol-f">Draft generated '+new Date().toLocaleDateString('en-CA')+'. General information, not legal advice.</p>';}
box.addEventListener('input',build);box.addEventListener('change',build);
g('pol_copy').addEventListener('click',function(){var m=g('pol_msg');
 if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(TXT).then(function(){m.textContent='Copied.'},function(){m.textContent='Select the text and copy it.'})}else m.textContent='Select the text and copy it.'});
build();
})();
