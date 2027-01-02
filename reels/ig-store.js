// run after the same tab has moved to instagram.com/robots.txt ; must answer "<key> <bytes>"
const h=location.hash.slice(1),z=h.indexOf(':'),k=h.slice(0,z);const s=atob(h.slice(z+1));const b=new Uint8Array(s.length);for(let i=0;i<s.length;i++)b[i]=s.charCodeAt(i);await (await caches.open('cbm-posts')).put('/cbm/r-'+k,new Response(b));k+' '+b.length
