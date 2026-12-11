const { test, expect, CP, client } = require('./fixtures');
const cases=[
 {name:'youtube-complete',net:'youtube',data:{fuente:'navegador',seguidores:1234,totales:{vistas:9876},publicaciones:[{titulo:'Tutorial propio',formato:'reel',metricas:{vistas:9876},evaluacion:{estado:'ganador'}}]},source:'Leído desde tu navegador',post:true},
 {name:'instagram-followers-only',net:'instagram',data:{fuente:'navegador',seguidores:4321,totales:{publicaciones:12}},source:'Leído desde tu navegador',empty:'La oficina las lee desde Meta Business Suite'},
 {name:'instagram-business-suite',net:'instagram',data:{fuente:'navegador',origen:'business_suite',seguidores:1288,totales:{vistas:15,alcance:5}},source:'Leído desde Meta Business Suite',empty:'La oficina las lee desde Meta Business Suite'},
 {name:'null-api-values',net:'instagram',data:{fuente:'api',seguidores:null,totales:{vistas:null},publicaciones:[]},source:'Desde la API de Meta',empty:'No hay publicaciones medidas todavía'},
 {name:'older-than-24h',net:'youtube',age:25*3600000,data:{fuente:'navegador',seguidores:1234,publicaciones:[]},source:'Leído desde tu navegador',old:true},
 {name:'no-reading',net:'youtube',data:{},source:'Leyendo tus números…',empty:'Leyendo tus números…'},
];
for(const item of cases)test('T3-'+item.name,async({page,qa})=>{
 const c=client();c.redes={[item.net]:{estado:'conectada'}};
 const data=item.name==='no-reading'?{}:{...item.data,al:Date.now()-(item.age||3*3600000)};
 await qa.boot({docs:{[CP]:c,[CP+'/vivo/metricas']:{[item.net]:data}}});await qa.go('metricas');
 const metrics=page.locator('[data-sc-name="Metricas"]');await expect(metrics).toContainText(item.source);
 if(item.empty)await expect(metrics).toContainText(item.empty);
 if(item.old)await expect(metrics).toContainText('más de 24 h');
 if(item.name==='null-api-values')await expect(metrics).toContainText('—');
 if(item.post)await expect(metrics).toContainText('Tutorial propio');
 await qa.go('ganadores');const winners=page.locator('[data-sc-name="Ganadores"]');await expect(winners).toContainText(item.source);
 if(item.post)await expect(winners).toContainText('Tutorial propio');else await expect(winners).toContainText('Faltan publicaciones con métricas y la evaluación del equipo');
 expect(qa.pageErrors).toEqual([]);
});
test('T3-reading-arrives-while-screen-open',async({page,qa})=>{
 const c=client();c.redes={youtube:{estado:'conectada'}};
 await qa.boot({docs:{[CP]:c}});await qa.go('metricas');await expect(page.locator('[data-sc-name="Metricas"]')).toContainText('Leyendo tus números…');
 await qa.put(CP+'/vivo/metricas',{youtube:{al:Date.now(),fuente:'api',seguidores:333,publicaciones:[]}});
 await expect(page.locator('[data-sc-name="Metricas"]')).toContainText('Desde la API de Meta');
});