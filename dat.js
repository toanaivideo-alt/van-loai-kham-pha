var leafAtlas=()=>null;importScripts('three.min.js?v=1798170640','world.js?v=1798170640');GW.gyTruoc();
onmessage=e=>{const[a,b]=e.data,H=GW.HN;GW.rows(a,b);const h=GW.HM.slice(a*H,b*H),l=GW.LM.slice(a*H,b*H),c=GW.CM.slice(a*H*4,b*H*4);postMessage({a,b,h,l,c},[h.buffer,l.buffer,c.buffer])};
