export default function run({lead,critical,hours,solar,charger,ceiling,floor}){
 const initial=(300+((0.95*charger)*lead))
 const usable=(0.95*(initial-floor))
 const first=(critical-solar)
 const required=((first*1)+(critical*(hours-1)))
 const margin=(usable-required)
 const powergap=(ceiling-critical)
 const possible=((Math.min(first,ceiling)*1)+(Math.min(critical,ceiling)*(hours-1)))
 const unmet=(required-Math.min(usable,possible))
 const startneed=(floor+(required/0.95))
 return {initial,usable,first,required,margin,powergap,possible,unmet,startneed}
}
