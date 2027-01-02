'use strict';
const labs=[null];
function lab(title,help,controls,outputs,stress,model){labs.push({title,help,controls,outputs,stress,model})}
const C=(label,min,max,step,start)=>({label,min,max,step,start}),R=(v,t)=>({v,t});
lab('Follow a pixel through the camera','The dark frame reads 12 digital numbers (DN). The clear beam adds 125 DN per millisecond at unit lamp power. The converter clips at 255. Compare the inferred transmission with the known input.',
[C('Lamp power (%)',20,160,10,80),C('Exposure (ms)',0.5,4,0.25,1.5),C('True transmission (%)',10,95,5,50)],
['Clear field (DN)','Sample (DN)','Apparent transmission (%)','Error (percentage points)'],[140,3,40],([p,e,t])=>{
let q=p*1.25*e,a=Math.min(255,Math.round(12+q)),b=Math.min(255,Math.round(12+q*t/100)),u=100*(b-12)/(a-12);
return R([a,b,u,u-t],a===255?'The clear reference reaches the ceiling. Withhold the ratio even if the sample looks reasonable.':'Subtract 12 from each signal before dividing. Rounding the two readings can leave a small residual.')})
lab('Fit the channel and resolve the fines','The channel is 5 mm wide. This exercise requires at least six pixels across a particle. Count pixels across one diameter and test both constraints.',
[C('Field width (mm)',2,12,.5,6),C('Sensor columns',400,2400,100,1200),C('Particle diameter (µm)',10,100,5,40)],
['Scale (µm/px)','Diameter (px)','Field margin (mm)','Sampling margin (px)'],[10,800,30],([w,n,d])=>{let s=w*1000/n;return R([s,d/s,w-5,d/s-6],w<5?'The image cuts off the channel. A detailed view can still be unrepresentative.':d/s<6?'Coverage passes but the smallest particle is undersampled. Increase sensor columns or reduce field width within the limit.':'Both geometric tests pass. Check optical contrast with a target at the sampling plane.')})
lab('Freeze a moving edge','Use a 4 µm pixel scale. Exposure integrates a moving edge. Relative light dose scales as exposure divided by the square of the lens f-number, with 1 ms at f/4 as the reference.',
[C('Speed (mm/s)',1,30,1,6),C('Exposure (ms)',.1,3,.1,.5),C('Lens f-number',2,12,1,4)],
['Travel (µm)','Streak (px)','Relative light dose (%)','One-pixel time (ms)'],[20,2,8],([v,t,f])=>R([v*t,v*t/4,1600*t/f**2,4/v],v*t>4?'Motion alone exceeds one pixel. Shorten exposure and check the light budget.':'Motion spans at most one pixel. Focus and diffraction still need independent checks.'))
lab('Separate shared and random error','A 50-pixel object at 2 µm/px has independent edge noise between frames. Scale error is common to every frame. The half-width uses a coverage factor of two.',
[C('Independent frames',1,50,1,4),C('Scale uncertainty (µm/px)',0,.1,.005,.02),C('Width scatter (px)',0,4,.25,1)],
['Scale term (µm)','Repeat term (µm)','Combined u (µm)','Half-width (µm)'],[40,.08,.5],([n,s,r])=>{let a=50*s,b=2*r/Math.sqrt(n),u=Math.hypot(a,b);return R([a,b,u,2*u],a>b?'The calibration term dominates. Repeating frames cannot remove a common scale error.':'Repeating independent frames reduces the random component as the inverse square root of frame count.')})
// A deterministic teaching field. Every pixel has a known instance identity.
const W=120,H=80;
function field(light=100,noise=10,blur=1,cut=120,gap=8,k=1){
 const N=W*H,truth=new Uint8Array(N),raw=new Uint8ClampedArray(N),crystals=[[19,19,11,7],[48,19,9,12],[82,20,15,8],[107,13,5,5],[30,54,11,12],[52+gap,54,11,10],[93,54,14,13],[72,38,3,3]];
 let seed=151;
 for(let j=0;j<N;j++){
 let x=j%W,y=j/W|0;
 crystals.forEach(([a,b,r,s],i)=>{let u=(x-a)/r,v=(y-b)/s;if(Math.max(Math.abs(u),Math.abs(v),.71*Math.abs(u+v),.71*Math.abs(u-v))<=1)truth[j]=i+1});
 seed=(Math.imul(1664525,seed)+1013904223)>>>0;
 raw[j]=((truth[j]?55+truth[j]*4:196)+.27*x-.18*y)*light/100+noise*(2*seed/4294967296-1)
 }
 function square(src,r,kind){if(!r)return src;let out=new Uint8ClampedArray(N)
 for(let j=0;j<N;j++){let x=j%W,y=j/W|0,sum=0,count=0;
 for(let v=Math.max(0,y-r);v<=Math.min(H-1,y+r);v++)for(let u=Math.max(0,x-r);u<=Math.min(W-1,x+r);u++){sum+=src[v*W+u];count++}
 out[j]=kind==='min'?+(sum===(2*r+1)**2):kind==='max'?+(sum>0):sum/count}
 return out}
 let gray=square(raw,blur),threshold=gray.map(x=>+(x<=cut)),rad=(k-1)/2,mask=square(square(threshold,rad,'min'),rad,'max'),label=new Int32Array(N),areas=[],tp=0,fp=0,fn=0,count=0;
 for(let j=0;j<N;j++){if(mask[j]){if(truth[j])tp++;else fp++}else if(truth[j])fn++;
 if(!mask[j]||label[j])continue;
 let stack=[j],area=0;label[j]=++count;
 while(stack.length){let h=stack.pop();area++;for(let q of [h-W,h+W,h-1,h+1])if(mask[q]&&!label[q]&&(Math.abs(h-q)===W||Math.floor(h/W)===Math.floor(q/W))){label[q]=count;stack.push(q)}}areas.push(area)}
 let dice=200*tp/(2*tp+fp+fn),coverage=100*(tp+fp)/N;
 return {raw,gray,threshold,mask,label,truth,tp,fp,fn,dice,coverage,count,areas}
}
function pix(f,v,t){return {...R(v,t),f}}
lab('Move the intensity populations','Dark crystals sit in front of a light background. An 8-bit pixel ranges from 0 to 255 DN. The dark-pixel cut is 120 DN. Watch the two distributions overlap or clip.',
[C('Lamp power (%)',30,170,5,100),C('Noise amplitude (DN)',0,90,5,20)],
['Mean crystal (DN)','Mean background (DN)','Pixels at 0 or 255 (%)','Mask Dice (%)'],[55,75],([l,n])=>{
let f=field(l,n,0),a=0,b=0,c=0,k=0;f.raw.forEach((x,j)=>{if(f.truth[j]){a+=x;c++}else b+=x;if(x===255||x===0)k++});
return pix(f,[a/c,b/(W*H-c),100*k/(W*H),f.dice],k?'Some readings reach an endpoint. Quantization can put a value at 0 or 255 without clipping. Repeat at a different exposure before attributing these counts to saturation.':'Compare the separation of the means with the spread. A fixed cut can fail even for well separated groups.')})
lab('Trade noise reduction for edge detail','The normalized square mean filter uses the pixels inside the image at borders. The cut is 120 DN. Compare a 10 × 10 patch that is clear before filtering at the upper left with the whole field. Even at zero noise, uneven illumination and nearby edges can produce spatial scatter. Compare repeated frames at a fixed pixel to measure temporal noise.',
[C('Radius (px)',0,5,1,1),C('Noise amplitude (DN)',0,110,5,70)],
['Kernel width (px)','Patch scatter (DN)','Detected objects','Mask Dice (%)'],[5,105],([r,n])=>{let f=field(100,n,r),x=Array.from(f.gray).filter((v,i)=>i%W<10&&i<10*W),m=x.reduce((a,b)=>a+b)/100;
return pix(f,[2*r+1,Math.sqrt(x.reduce((a,b)=>a+(b-m)**2,0)/100),f.count,f.dice],'The patch reports population standard deviation. Smoothing also mixes boundary pixels with the background. Check whether the smallest object survives.')})
lab('Move a dark-pixel threshold','Pixels equal to or below the cut count as foreground. Each comparison uses identical synthetic crystals with fixed noise amplitude of 25 DN and a 3 × 3 mean filter.',
[C('Cut (DN)',30,240,5,125),C('Lamp power (%)',50,140,5,100)],
['Area fraction (%)','False pixels added','True pixels missed','Mask Dice (%)'],[150,65],([c,l])=>{let f=field(l,25,1,c);return pix(f,[f.coverage,f.fp,f.fn,f.dice],f.fp>f.fn?'The mask overstates projected area. False positives outnumber missed crystal pixels.':f.fn>f.fp?'More crystal pixels are lost than background pixels added. Check edge retreat.':'Pixel counts balance. Check whether the locations match.')})
lab('Separate neighbours and preserve fines','A square opening erodes then dilates by the same radius with zero exterior. Count four-connected foreground regions. For the lower pair, subtract two horizontal half-widths of 11 px from the centre spacing. Each faceted crystal includes its edge pixels, so a nominal clearance of 4 px leaves three empty columns on the centre row before filtering. Negative clearance means overlap.',
[C('Square radius (px)',0,6,1,1),C('Nominal clearance (px)',-6,10,1,5),C('Cut (DN)',90,180,5,125)],
['Kernel width (px)','Components','Foreground pixels','Mask Dice (%)'],[5,-3,160],([r,g,c])=>{let f=field(100,15,1,c,g,2*r+1);return pix(f,[2*r+1,f.count,f.tp+f.fp,f.dice],f.count===8?'The count agrees with eight source objects. Check individual boundaries as well.':'The field contains eight source objects. Inspect the lower pair for merging and the small central crystal for deletion.')})
lab('Calibrate the largest region','Measure the largest connected component using a square pixel scale. Compute the diameter of a circle with equal area. The underlying synthetic image stays fixed when you recalibrate. For the lower pair, subtract two horizontal half-widths of 11 px from the centre spacing. Each faceted crystal includes its edge pixels, so a nominal clearance of 4 px leaves three empty columns on the centre row before filtering. Negative clearance means overlap.',
[C('Scale (µm/px)',.5,5,.25,2),C('Cut (DN)',90,195,5,120),C('Nominal clearance (px)',-6,10,1,6)],
['Largest region (px count)','Area (µm²)','Diameter (µm)','Components'],[3,170,-3],([s,c,g])=>{let f=field(100,15,1,c,g),a=Math.max(0,...f.areas)*s*s;return pix(f,[Math.max(0,...f.areas),a,2*Math.sqrt(a/Math.PI),f.count],f.count!==8?'The number of components changed. Check for a merged pair before interpreting the diameter.':'Doubling scale doubles diameter and multiplies physical area by four. The component count stays fixed.')})
lab('Change the weighting basis','A two-size suspension contains 100 fines at 20 µm and a smaller group of coarse spheres. Use the first diameter at which cumulative weight reaches 50%.',
[C('Coarse count',1,40,1,6),C('Coarse diameter (µm)',30,120,5,60)],
['Coarse number (%)','Coarse volume (%)','Volume median (µm)','D₃₂ (µm)'],[2,100],([n,d])=>{let a=n*d**3,b=100*20**3;return R([100*n/(100+n),100*a/(a+b),a>b?d:20,(a+b)/(n*d*d+40000)],'The number median remains 20 µm. The volume median changes class only when coarse volume exceeds fine volume. D₃₂ is total cubed diameter divided by total squared diameter.')})
lab('Track a moving bubble','This matching exercise uses a different camera and frame interval. Use speed and unsigned travel in the image plane. A speed of 1 mm/s sustained for 1 ms gives 1 µm of travel. Adjacent candidates are 32 pixels apart. Use half that spacing as a conservative matching limit.',
[C('Speed (mm/s)',5,120,5,30),C('Frame interval (ms)',1,20,1,5),C('Scale (µm/px)',5,50,5,20)],
['Travel (µm)','Shift (px)','Match margin (px)','Critical speed (mm/s)'],[90,10,20],([v,t,s])=>R([v*t,v*t/s,16-v*t/s,16*s/t],v*t/s>=16?'The displacement reaches the ambiguity limit. Shorten the interval or add independent identity evidence.':'The ideal displacement lies within the half-spacing rule. Out-of-plane motion can still break a track.'))
lab('Follow an interface','Rows increase downward. The interface starts at row 40. The bottom datum is row 200. The cell cross section is 100 cm² and the scale is 0.5 mm per row. Downward movement is positive. A rising front gives negative velocity, swept volume and swept volume rate. Liquid flow can move the front. The swept volume alone cannot establish how much liquid or solid crosses the vessel boundary.',
[C('Final row',30,190,5,95),C('Elapsed time (s)',5,120,5,30)],
['Height (mm)','Downward velocity (mm/s)','Signed volume (mL)','Signed rate (mL/s)'],[30,15],([y,t])=>R([(200-y)*.5,(y-40)*.5/t,(y-40)*5,(y-40)*5/t],y<40?'The interface rose. Preserve the negative downward sign.':'The swept volume describes interface motion. A concentration profile is still needed to infer solids flux.'))
lab('Count independent evidence','Assume equal burst sizes, independent batches and a common nonnegative within-batch correlation. Use effective sample size for an overall mean with equal marginal variance.',
[C('Batches',2,30,1,8),C('Frames per batch',2,100,2,20),C('Correlation',0,1,.05,.65)],
['Total frames','Design effect','Effective count','Information retained (%)'],[3,100,.95],([b,n,r])=>{let d=1+(n-1)*r;return R([b*n,d,b*n/d,100/d],'Hold out entire batches before cropping. At perfect correlation each batch contributes only one independent observation.')})
lab('Update one classifier weight','Hold a learned feature x and the bias fixed. The target label is 1. Use a sigmoid probability, binary cross-entropy and a single gradient step. This is a scalar teaching model.',
[C('Feature x',.2,3,.2,2),C('Weight',-2,2,.1,.4),C('Learning rate',.05,1,.05,.2)],
['Probability (%)','Gradient','Updated weight','New loss'],[2.8,-1.6,.85],([x,w,a])=>{let p=1/(1+Math.exp(1-w*x)),g=(p-1)*x,v=w-a*g;return R([100*p,g,v,Math.log1p(Math.exp(1-v*x))],'The fixed bias is −1. With a positive feature and target 1, the gradient is negative. Subtracting it increases the weight. Check loss on other batches before accepting the change.')})
lab('Match a predicted box','Two equal rectangles are 30 pixels high. Shift the prediction horizontally. Accept equality with the minimum intersection over union (IoU).',
[C('Box width (px)',20,80,5,50),C('Shift (px)',0,60,2,10),C('Minimum IoU',.3,.9,.05,.5)],
['Intersection (px²)','Union (px²)','IoU','Shift allowance (px)'],[40,22,.7],([w,d,r])=>{let a=Math.max(0,w-d)*30,b=60*w-a;return R([a,b,a/b,w*(1-r)/(1+r)],a/b+1e-12>=r?'This pair meets the overlap requirement. A second prediction cannot reuse this same reference.':'Too little overlap. Compare the shift with the allowance for this IoU threshold.')})
lab('Compare mask and object agreement','A synthetic confidence proxy is 1 − grey level / 255. Threshold it to produce a semantic mask. Count four-connected regions as predicted instances. No trained network is used. For the lower pair, subtract two horizontal half-widths of 11 px from the centre spacing. Each faceted crystal includes its edge pixels, so a nominal clearance of 4 px leaves three empty columns on the centre row before filtering. Negative clearance means overlap.',
[C('Minimum proxy score',.1,.9,.05,.5),C('Nominal clearance (px)',-6,10,1,4),C('Smoothing radius (px)',0,4,1,1)],
['Dice (%)','Intersection over union (%)','Components','Count error'],[.4,-4,2],([t,g,r])=>{let f=field(100,14,r,Math.floor((1-t)*255+1e-9),g);return pix(f,[f.dice,100*f.tp/(f.tp+f.fp+f.fn),f.count,f.count-8],'Compare overlap with the eight source crystals. A thin bridge can change the count with little effect on Dice. The proxy is a grayscale rule, not a calibrated probability.')})
lab('Assess a bias interval','Here the target is the mean camera bias. The core equation estimates uncertainty of a corrected reading. With six independent, approximately normal paired errors, multiply their sample standard deviation by 2.570582/√6 to obtain the 95% half-width in µm. Subtract and add this half-width to the mean error. Both endpoints must lie within the tolerance.',
[C('Mean error (µm)',-4,4,.25,1),C('Sample scatter (µm)',.25,4,.25,1),C('Tolerance (µm)',1,5,.25,2.5)],
['Lower (µm)','Upper (µm)','Half-width (µm)','Margin (µm)'],[-1,2,.0+2],([b,s,l])=>{let h=2.570582*s/Math.sqrt(6),m=l-Math.abs(b)-h;return R([b-h,b+h,h,m],m>=0?'The interval fits. This criterion addresses average error only.':'Part or all of the interval lies outside the limits. Inspect spread and bias separately before collecting additional pairs.')})
lab('Count false calls per shift','Compute expected inspection counts in 10,000 opportunities. Fractional counts are long-run averages. An alert means a suspected defect.',
[C('Prevalence (%)',.1,5,.1,1),C('Sensitivity (%)',50,100,1,95),C('False positive rate (%)',0,10,.1,2)],
['True calls','False calls','Missed defects','Alert precision (%)'],[.2,98,5],([p,s,f])=>{let a=p*s,b=(100-p)*f;return R([a,b,p*(100-s),100*(a/(a+b))],b>a?'Most alerts are false even at high sensitivity when sound material is common. Review inspection capacity.':'True calls are at least as frequent as false calls. Check missed defects separately.')})
lab('Recover after a camera outage','The buffer starts empty. The worker stops while the camera continues. Use a constant-rate queue with no loss and no additional transport delay. The wait ends when service begins for a new frame arriving at restart. Measure elapsed time from restart.',
[C('Capture (frames/s)',2,20,1,10),C('Capacity (frames/s)',4,30,1,15),C('Outage (s)',5,60,5,30)],
['Initial backlog (frames)','New frame wait (s)','Clearance (s)','Queue at 60 s (frames)'],[16,12,30],([a,b,t])=>R([a*t,a*t/b,b>a?a*t/(b-a):null,Math.max(0,a*t+60*(a-b))],b>a?'Initial wait uses total capacity. Clearance uses the capacity left after new arrivals.':'No finite clearance time. The queue cannot shrink under this sustained load.'))
lab('Challenge the advisory','Replay the supplied six batches. Add a common offset to all camera results, vary the valid count of batch 5 and change the allowed mean error for sensitivity only. The original contract uses ±2 µm.',
[C('Extra offset (µm)',-4,4,.25,0),C('Valid in batch 5',170,200,1,190),C('Mean error limit (µm)',1,4,.25,2)],
['Worst endpoint (µm)','Max error (µm)','Min coverage (%)','Mean margin (µm)'],[-1,183,2],([o,v,l])=>{let b=Math.abs(1+o)+2.570582/Math.sqrt(3),e=Math.max(Math.abs(-1+o),Math.abs(3+o)),c=Math.min(v,193)/2,fail=[b>l?'mean agreement':'',e>4?'individual error':'',c<95?'coverage':''].filter(Boolean);return R([b,e,c,l-b],(fail.length?'Hold for '+fail.join(', ')+'.':'Numerical gates pass. Confirm identity, calibration and scope.')+(o!==0||l!==2||v!==190?' This is a hypothetical change. Reusing test data cannot qualify an adjusted instrument.':' Keep the original record for review.'))})
if(typeof module!=='undefined')module.exports={labs,field,W,H};
