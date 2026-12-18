/* Business Central series Part 4: calculator (source: content/articles/bc/p4.py, written by bc_articles.py). Needs econ.js. */
(function(){
const presets={coast:{inv:900,man:8,rev:2.5,exc:15,cr:110,rate:45,fx:1.44},small:{inv:150,man:6,rev:3,exc:20,cr:90,rate:40,fx:1.44},heavy:{inv:600,man:15,rev:4,exc:25,cr:220,rate:50,fx:1.44}};
function update(){const n=val('inv'),m=val('man'),r=val('rev'),e=val('exc')/100,c=val('cr'),w=val('rate'),fx=val('fx');
 const credit=n*c*0.01*fx, now=n*m/60*w, after=n*(r+e*m)/60*w, net=now-after-credit, hrs=n*(m-r-e*m)/60;
 put('o_cred',fmt.money0(credit),'');put('o_lab',fmt.money0(now-after),'');
 put('o_net',(net>=0?'+':'')+fmt.money0(net),net>=0?'good':'bad');put('o_hrs',Math.round(hrs)+' h',hrs>0?'good':'bad');}
wireCalc(update,presets);
})();
