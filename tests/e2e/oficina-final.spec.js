const { test, expect, CP, client } = require('./fixtures');
for (const [name,age,motivo,expected] of [
 // 0.3.20: «encendida» solo dentro del intervalo de la ronda (30 min por defecto) más un margen; a 1 h ya es «Falta una ronda».
 ['online',10*60000,null,'Tu oficina está encendida'],
 ['missed-round',3600000,null,'Falta una ronda'],
 ['offline',4*3600000,null,'puede que llegaste al límite de uso'],
 ['usage-limit',4*3600000,'limite_uso','La oficina informó que llegó al límite de uso'],
 ['unknown-reason',4*3600000,'<script>untrusted</script>','puede que llegaste al límite de uso'],
]) test('T4-'+name,async({page,qa})=>{
 await qa.boot({docs:{[CP]:client(),[CP+'/vivo/resumen']:{at:Date.now()-age,...(motivo?{motivo}:{})}}});
 const status=page.getByTestId('office-status');await expect(status).toContainText(expected);
 if(age>3*3600000){await expect(status).toContainText('hace 4 h');await expect(status).toContainText('Claude');}
 if(name==='unknown-reason')await expect(status).not.toContainText('untrusted');
 expect(qa.pageErrors).toEqual([]);
});
test('T4-late-heartbeat-updates',async({page,qa})=>{
 await qa.boot();await expect(page.getByTestId('office-status')).toContainText('Todavía no llega una señal');
 await qa.put(CP+'/vivo/resumen',{at:Date.now()});await expect(page.getByTestId('office-status')).toContainText('Tu oficina está encendida');
});
test('T4-demo-unchanged',async({page,qa})=>{
 await qa.boot({real:false});await expect(page.getByTestId('office-status')).toHaveCount(0);
});
