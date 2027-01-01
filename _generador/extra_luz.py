from gen import amz, ext
CNMC = ext("https://comparador.cnmc.gob.es/", "Comparador oficial de tarifas (CNMC)")
ENCH = amz("enchufe medidor consumo electrico", "Enchufe medidor de consumo")
S['aff'] = {
    "index": ENCH + CNMC,
    "consumo-electrodomesticos": ENCH + amz("regleta con interruptor", "Regletas con interruptor") + CNMC,
    "coste-aire-acondicionado": amz("aire acondicionado portatil", "Aires acondicionados") + amz("ventilador techo", "Ventiladores de techo"),
    "potencia-contratada": CNMC + ENCH,
    "calculadora-kwh": ENCH,
    "coste-calefaccion-electrica": amz("radiador bajo consumo termostato", "Radiadores con termostato") + amz("burlete puerta", "Burletes para puertas y ventanas"),
    "ahorro-led": amz("bombillas led e27", "Bombillas LED E27") + amz("bombillas led gu10", "Bombillas LED GU10"),
    "coste-cargar-coche-electrico": amz("cargador coche electrico wallbox", "Cargadores Wallbox") + CNMC,
    "calculadora-placas-solares": amz("kit placa solar autoconsumo", "Kits solares de autoconsumo") + amz("placa solar balcon", "Placas solares de balcón"),
    "coste-ducha-termo": amz("alcachofa ducha ahorro agua", "Alcachofas de ahorro") + amz("temporizador termo electrico", "Temporizadores para termo"),
}
S['tools'] += [("coste-cargar-coche-electrico", "Coste de cargar un coche eléctrico", "Cuánto cuesta una carga en casa y en la calle.", ""),
               ("calculadora-placas-solares", "Calculadora de placas solares", "Ahorro anual y amortización del autoconsumo.", ""),
               ("coste-ducha-termo", "Coste de una ducha con termo eléctrico", "Lo que pagas por cada ducha y al mes.", "")]

P.append(("coste-cargar-coche-electrico", "Cuánto cuesta cargar un coche eléctrico en casa: por carga y cada 100 km | GastoLuz",
"Cuánto cuesta cargar tu coche eléctrico en casa o en la calle: por carga, cada 100 km y al mes, con el precio de la luz de hoy y la hora más barata para enchufarlo.",
"""<p class="lead">Pon la batería, cuánto quieres cargar y la potencia de tu enchufe. Calculamos el coste en casa con el precio de la luz de hoy (y la franja horaria más barata), en un cargador público y por cada 100 km.</p>
<div class="card"><div class="row"><div><label for="b">Batería útil (kWh)</label><input id="b" inputmode="decimal" value="60"></div><div><label for="pe">Pérdidas de carga (%)</label><input id="pe" inputmode="decimal" value="10"></div>
<div><label for="d">Desde (%)</label><input id="d" inputmode="numeric" value="20"></div><div><label for="h">Hasta (%)</label><input id="h" inputmode="numeric" value="80"></div>
<div><label for="kw">Potencia de carga en casa</label><select id="kw"><option value="2.3">Enchufe normal (2,3 kW)</option><option value="3.7">Wallbox 3,7 kW</option><option value="7.4" selected>Wallbox 7,4 kW</option><option value="11">Wallbox trifásico 11 kW</option></select></div>
<div><label for="co">Consumo del coche (kWh/100 km)</label><input id="co" inputmode="decimal" value="16"></div>
<div><label for="pc">Precio kWh en casa (€, si no usas el PVPC de hoy)</label><input id="pc" inputmode="decimal" value="0,12"></div><div><label for="pp">Precio kWh cargador público (€)</label><input id="pp" inputmode="decimal" value="0,49"></div>
<div><label for="km">Kilómetros al mes</label><input id="km" inputmode="numeric" value="1000"></div></div>
<p class="note" id="pn">Cargando el precio de la luz por horas de hoy…</p>
<button onclick="calc()">Calcular</button><div class="res" id="r" aria-live="polite"></div></div>
<p class="note">Con discriminación horaria o tarifa regulada (PVPC), cargar de madrugada es lo más barato. En la calle, los cargadores rápidos suelen ser los más caros.</p>
<h2>Cómo se calcula</h2><p><b>Energía de la red</b> = batería × (hasta − desde) ÷ 100 × (1 + pérdidas). Las pérdidas en la carga van del 8 al 15 %: más con el enchufe normal y con frío. Multiplicada por el precio del kWh te da el coste. Una carga del 20 % al 80 % de una batería de 60 kWh son 36 kWh útiles, unos 40 kWh de la red: <b>4,75 €</b> en casa a 0,12 €/kWh y <b>19,40 €</b> en un cargador público a 0,49 €/kWh.</p>
<table><tr><th>Consumo del coche</th><th>Casa (0,12 €/kWh)</th><th>Casa (0,20 €/kWh)</th><th>Cargador público (0,49 €/kWh)</th></tr>
<tr><td>14 kWh/100 km (utilitario)</td><td>1,85 €</td><td>3,08 €</td><td>7,55 €</td></tr><tr><td>17 kWh/100 km (compacto)</td><td>2,24 €</td><td>3,74 €</td><td>9,16 €</td></tr><tr><td>21 kWh/100 km (SUV grande)</td><td>2,77 €</td><td>4,62 €</td><td>11,32 €</td></tr></table>
<p class="note">Coste cada 100 km con un 10 % de pérdidas de carga. Un coche de gasolina que gaste 6 l/100 km a 1,55 €/l cuesta 9,30 € cada 100 km.</p>
<p>Compara con lo que gastarías en combustible en el <a href="https://cochecuentas.es/electrico-vs-gasolina.html">comparador eléctrico vs gasolina</a> de CocheCuentas, mira el <a href="precio-luz-hoy.html">precio de la luz hoy por horas</a> y comprueba si necesitas subir tu <a href="potencia-contratada.html">potencia contratada</a> para instalar un wallbox.</p>""",
[("¿Cuánto cuesta llenar un coche eléctrico en casa?", "Con una batería de 60 kWh y el kWh a 0,12 €, una carga completa ronda los 8 €, contando pérdidas. Con la tarifa regulada (PVPC) y cargando de madrugada suele salir parecido o más barato."),
 ("¿Por qué no se carga siempre al 100 %?", "Para cuidar la batería, la mayoría de fabricantes recomiendan cargar al 80 % en el día a día y llegar al 100 % solo antes de viajes largos."),
 ("¿Cuánto tarda en cargar un coche eléctrico en un enchufe normal?", "A 2,3 kW, recuperar 40 kWh lleva unas 17 horas. Con un wallbox de 7,4 kW, unas 5,5 horas: cabe de sobra en la madrugada, cuando la luz es más barata."),
 ("¿Cuánto sube la factura de la luz con un coche eléctrico?", "Con 1.000 km al mes y un consumo de 16 kWh/100 km son unos 176 kWh con pérdidas: entre 21 y 35 € al mes según el precio del kWh. Si instalas un wallbox quizá necesites más potencia contratada.")],
None,
"""let HP=null;
function win(n){let best=null;for(let h0=0;h0<24;h0++){let s=0,rem=n,t=0;while(rem>0){const f=Math.min(1,rem);s+=HP[(h0+t)%24]*f;rem-=f;t++;}const avg=s/n;if(!best||avg<best[1])best=[h0,avg];}return best;}
function calc(){const k=v('b')*(v('h')-v('d'))/100*(1+v('pe')/100),kw=parseFloat(document.getElementById('kw').value),hr=k/kw,co=v('co'),pp=v('pp');
if(k<=0){show('r','Revisa la batería y los porcentajes de carga.');return;}
let pc=v('pc'),tx='';if(HP){const w=win(Math.min(24,Math.max(1,hr)));pc=w[1]*1.0511*1.21;tx=' (PVPC de hoy en la franja más barata: empezando a las <b>'+String(w[0]).padStart(2,'0')+':00</b>, con impuestos)';}
const ckm=co*(1+v('pe')/100)/100,mes=v('km')*ckm;
show('r','Coste de la carga en casa:<b class="big">'+eur(k*pc)+'</b>'+nf(k,1)+' kWh de la red a '+nf(pc,3)+' €/kWh'+tx+'<br>Tiempo de carga a '+nf(kw,1)+' kW: <b>'+nf(hr,1)+' h</b> · En cargador público: <b>'+eur(k*pp)+'</b> (ahorras '+eur(k*(pp-pc))+' cargando en casa)<br>Cada 100 km: <b>'+eur(ckm*100*pc)+'</b> en casa · Al mes ('+nf(v('km'),0)+' km): <b>'+eur(mes*pc)+'</b> en casa o '+eur(mes*pp)+' en la calle');}
fetch('pvpc.json',{cache:'no-store'}).then(r=>r.json()).then(j=>{const kk=Object.keys(j.dias).sort(),d=new Date(),t=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'),H=j.dias[t]||j.dias[kk[kk.length-1]];if(!H||H.length<24)throw 0;HP=[];H.forEach(x=>{HP[x[0]]=x[1];});
document.getElementById('pn').innerHTML='Precio en casa: tarifa regulada (PVPC) de Red Eléctrica hora a hora, con impuesto eléctrico e IVA. Si tienes otra tarifa, escribe tu precio y pulsa <a href="#" onclick="HP=null;calc();return false">usar mi precio</a>.';calc();}).catch(()=>{document.getElementById('pn').textContent='Usamos el precio que escribas: pon el de tu factura (término de energía con impuestos).';calc();});
calc();"""))

P.append(("calculadora-placas-solares", "Calculadora de placas solares: ahorro y amortización | GastoLuz",
"Calcula cuántas placas solares necesitas, cuánto ahorrarás al año con autoconsumo y en cuántos años se amortiza la instalación.",
"""<p class="lead">Estima la producción, el ahorro y la amortización de una instalación de autoconsumo en tu vivienda.</p>
<div class="card"><div class="row"><div><label for="c">Consumo anual (kWh)</label><input id="c" inputmode="numeric" value="4000"></div><div><label for="kp">Potencia instalada (kWp)</label><input id="kp" inputmode="decimal" value="3"></div>
<div><label for="hs">Producción por kWp (kWh/año)</label><input id="hs" inputmode="numeric" value="1500"></div><div><label for="au">Autoconsumo directo (%)</label><input id="au" inputmode="decimal" value="40"></div>
<div><label for="p">Precio kWh que pagas (€)</label><input id="p" inputmode="decimal" value="0,15"></div><div><label for="ex">Compensación excedentes (€/kWh)</label><input id="ex" inputmode="decimal" value="0,06"></div>
<div><label for="ci">Coste instalación (€/kWp)</label><input id="ci" inputmode="decimal" value="1300"></div><div><label for="wp">Potencia por placa (W)</label><input id="wp" inputmode="numeric" value="450"></div></div>
<button onclick="calc()">Calcular</button><div class="res" id="r"></div></div>
<p class="note">Producción orientativa en España: unos 1.300 kWh por kWp al año en el norte y hasta 1.700 en el sur. El autoconsumo directo sube si pones lavadora, lavavajillas o termo durante las horas de sol.</p>
<h2>Cómo dimensionar la instalación</h2><p>Una regla sencilla: divide tu consumo anual entre la producción por kWp de tu zona. Con 4.000 kWh al año y 1.500 kWh por kWp, unos 2,7 kWp bastan para cubrir el consumo, es decir, unas 6 placas de 450 W. Mira también si tu ayuntamiento bonifica el IBI o el ICIO por instalar autoconsumo.</p>""",
[("¿Cuántas placas solares necesito para una casa?", "Para un consumo típico de 3.000-4.500 kWh al año suelen bastar entre 5 y 8 placas de 400-450 W, según la zona y la orientación."),
 ("¿En cuántos años se amortizan?", "En una vivienda con buen autoconsumo suele estar entre 5 y 9 años, y las placas duran más de 25.")],
None,
"""function calc(){const kp=v('kp'),pr=kp*v('hs'),c=v('c'),au=Math.min(pr*v('au')/100,c),exd=pr-au,ah=au*v('p')+Math.min(exd*v('ex'),(c-au)*v('p')),inv=kp*v('ci');
show('r','Ahorro estimado al año:<b class="big">'+eur(ah)+'</b>Producción: '+nf(pr,0)+' kWh/año · Placas: <b>'+Math.ceil(kp*1000/v('wp'))+'</b> · Inversión: '+eur(inv)+'<br>Amortización: <b>'+(ah>0?nf(inv/ah,1)+' años':'—')+'</b> · Cubre el '+nf(Math.min(100,pr/c*100),0)+' % de tu consumo');}"""))

P.append(("coste-ducha-termo", "¿Cuánto cuesta una ducha con termo eléctrico? Luz y agua | GastoLuz",
"Calcula cuánto cuesta una ducha con termo eléctrico en luz y agua, y lo que gasta tu casa al mes. En invierno el agua llega más fría y el gasto sube: compara invierno y verano con el precio de hoy.",
"""<p class="lead">Calcula lo que pagas en luz y agua por cada ducha y al mes. Elige la época del año: en invierno el agua de la red llega más fría y el termo tiene que trabajar más.</p>
<div class="card"><div class="row"><div><label for="ep">Época del año</label><select id="ep"><option value="10">Invierno (agua fría a unos 10 °C)</option><option value="15">Primavera u otoño (unos 15 °C)</option><option value="20">Verano (unos 20 °C)</option><option value="">Escribo yo la temperatura</option></select></div>
<div><label for="tf">Agua fría (°C)</label><input id="tf" inputmode="decimal" value="10"></div>
<div><label for="m">Minutos por ducha</label><input id="m" inputmode="decimal" value="8"></div><div><label for="q">Caudal de la ducha (litros/min)</label><input id="q" inputmode="decimal" value="9"></div>
<div><label for="tc">Temperatura de la ducha (°C)</label><input id="tc" inputmode="decimal" value="38"></div><div><label for="ef">Rendimiento del termo (%)</label><input id="ef" inputmode="decimal" value="85"></div>
<div><label for="p">Precio de la luz (€/kWh con impuestos)</label><input id="p" inputmode="decimal" value="0,18"></div><div><label for="pa">Precio del agua (€/m³)</label><input id="pa" inputmode="decimal" value="2"></div>
<div><label for="n">Duchas al mes (toda la casa)</label><input id="n" inputmode="numeric" value="90"></div></div>
<p class="note" id="pnt">Pon el precio del kWh de tu factura, con impuestos.</p>
<div class="res" id="r" aria-live="polite"></div></div>
<h2>Cómo se calcula el coste de una ducha</h2><p>Calentar un litro de agua un grado necesita 1,163 Wh. Por eso: <b>kWh = litros × (temperatura de la ducha − temperatura del agua fría) × 1,163 ÷ 1.000 ÷ rendimiento</b>. Los litros son los minutos por el caudal: una ducha de 8 minutos con una alcachofa de 9 L/min gasta 72 litros. Al coste de la luz se suma el del agua (precio del m³ de tu recibo, con alcantarillado y depuración).</p>
<table><tr><th>Ducha de 8 min a 38 °C (72 L)</th><th>kWh</th><th>Luz</th><th>Luz + agua</th></tr>
<tr><td>Invierno (agua a 10 °C)</td><td>2,76</td><td>0,50 €</td><td>0,64 €</td></tr>
<tr><td>Primavera u otoño (15 °C)</td><td>2,27</td><td>0,41 €</td><td>0,55 €</td></tr>
<tr><td>Verano (20 °C)</td><td>1,77</td><td>0,32 €</td><td>0,46 €</td></tr></table>
<p class="note">Con la luz a 0,18 €/kWh, el agua a 2 €/m³ y un termo con un 85 % de rendimiento. La temperatura del agua de la red varía según la ciudad y la época; si quieres afinar, mídela con un termómetro en el grifo de agua fría.</p>
<p><b>Ejemplo:</b> en una casa de tres personas que se duchan a diario (90 duchas al mes), en invierno las duchas cuestan unos 45 € de luz y 13 € de agua al mes; en verano, la luz baja a unos 29 €. A eso hay que sumarle las pérdidas del termo, que mantiene el agua caliente todo el día: un termo de 80 litros bien aislado pierde del orden de 1 kWh al día, otros 5 € al mes.</p>
<h2>Cómo ahorrar en agua caliente</h2><ul><li>Una alcachofa de bajo caudal (6 L/min en vez de 9-12) reduce el gasto alrededor de un tercio sin notar mucho la diferencia.</li><li>Con tarifa PVPC o de discriminación horaria, programa el termo con un temporizador para que caliente en horas valle (de 0 a 8 h y fines de semana). Mira las horas más baratas en el <a href="precio-luz-hoy.html">precio de la luz hoy</a>.</li><li>Baja el termostato a unos 55-60 °C: es suficiente para la ducha y reduce pérdidas. No lo bajes mucho más de forma permanente, para evitar la proliferación de legionela.</li><li>Cada minuto menos de ducha ahorra unos 9 litros y, en invierno, unos 6 céntimos.</li></ul>
<p>Si quieres ver el peso del termo frente al resto de la casa, usa la <a href="consumo-electrodomesticos.html">calculadora de consumo de electrodomésticos</a> o <a href="calcular-factura-luz.html">calcula tu factura de la luz</a>. Para la calefacción, compara el <a href="coste-calefaccion-electrica.html">radiador eléctrico</a> con la <a href="estufa-butano-vs-electrica.html">estufa de butano</a>.</p>""",
[("¿Cuánto gasta un termo eléctrico al mes?", "Para una familia de 3-4 personas es habitual entre 25 y 55 € al mes solo en luz, contando las duchas y las pérdidas del termo. En invierno puede costar más de la mitad que en verano porque el agua entra más fría."),
 ("¿Cuánto cuesta una ducha de 10 minutos con termo eléctrico?", "Con una alcachofa de 9 L/min (90 litros) a 38 °C, unos 3,4 kWh en invierno: algo más de 60 céntimos de luz a 0,18 €/kWh, más unos 18 céntimos de agua."),
 ("¿Es mejor dejar el termo siempre encendido o apagarlo?", "Con un buen aislamiento, lo más eficiente suele ser programarlo para que caliente en las horas más baratas y que mantenga el agua el resto del día. Encenderlo y apagarlo varias veces al día no ahorra mucho porque tiene que recalentar toda el agua."),
 ("¿Por qué gasto más luz en invierno con el termo?", "Porque el agua de la red llega más fría: si entra a 10 °C en vez de a 20 °C, el termo tiene que subirla 28 grados en lugar de 18 para una ducha a 38 °C, más de un 50 % de energía extra.")],
"¿Cuánto cuesta una ducha con termo eléctrico?",
"""let HM=null;
document.getElementById('ep').addEventListener('change',()=>{const x=document.getElementById('ep').value;if(x)document.getElementById('tf').value=x;calc();});
function calc(){const l=v('m')*v('q'),dt=v('tc')-v('tf'),pr=HM||v('p');if(l<=0||dt<=0){show('r','Revisa los minutos, el caudal y que la ducha esté más caliente que el agua fría.');return;}
const kwh=l*dt*1.163/1000/((v('ef')||100)/100),cl=kwh*pr,ca=l/1000*v('pa'),t=cl+ca,n=v('n');
let h='Coste por ducha:<b class="big">'+eur(t)+'</b>Luz: '+eur(cl)+' ('+nf(kwh,2)+' kWh a '+nf(pr,3)+' €/kWh'+(HM?', PVPC de hoy':'')+') · Agua: '+eur(ca)+' ('+nf(l,0)+' L)<br>Al mes: <b>'+eur(t*n)+'</b> ('+eur(cl*n)+' de luz) · Al año: '+eur(t*n*12);
if(v('q')>6){const s6=(v('q')-6)*v('m')*(dt*1.163/1000/((v('ef')||100)/100)*pr+v('pa')/1000)*n;h+='<br>Con una alcachofa de 6 L/min ahorrarías unos <b>'+eur(s6)+' al mes</b>.';}
show('r',h);}
fetch('pvpc.json',{cache:'no-store'}).then(r=>r.json()).then(j=>{const kk=Object.keys(j.dias).sort(),d=new Date(),t=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'),H=j.dias[t]||j.dias[kk[kk.length-1]];if(!H||H.length<24)throw 0;
const pv=H.filter(x=>x[0]<8).reduce((s,x)=>s+x[1],0)/8*1.0511*1.21,pm=H.reduce((s,x)=>s+x[1],0)/H.length*1.0511*1.21;window.PV=pv;window.PM=pm;
document.getElementById('pnt').innerHTML='Tarifa regulada (PVPC) de Red Eléctrica hoy, con impuestos: media del día <b>'+nf(pm,3)+' €/kWh</b>; si el termo calienta de 0 a 8 h, <b>'+nf(pv,3)+' €/kWh</b>. <a href="#" onclick="HM=window.PV;calc();return false">Calcular con el termo de noche</a> · <a href="#" onclick="HM=window.PM;calc();return false">con la media de hoy</a> · <a href="#" onclick="HM=null;calc();return false">usar mi precio</a>';calc();}).catch(()=>{document.getElementById('pnt').textContent='Usamos el precio que escribas: pon el de tu factura con impuestos.';calc();});
document.querySelectorAll('.card input,.card select').forEach(e=>e.addEventListener(e.tagName=='SELECT'?'change':'input',()=>calc()));
calc();"""))

# --- Precio de la luz hoy (PVPC por horas desde Red Eléctrica; pvpc.json lo actualiza un workflow del repo) ---
S['tools'].insert(0, ("precio-luz-hoy", "Precio de la luz hoy por horas", "PVPC hora a hora, las horas más baratas y las más caras, actualizado a diario.", "Precio luz hoy"))
S['aff']["precio-luz-hoy"] = ENCH + amz("enchufe inteligente programable", "Enchufes programables") + CNMC
P.append(("precio-luz-hoy", "Precio de la luz hoy y mañana por horas (PVPC): horas más baratas | GastoLuz",
"Precio de la luz hoy y mañana hora a hora en la tarifa PVPC, con las horas más baratas y más caras del día y el mejor momento para poner la lavadora. Datos oficiales de Red Eléctrica.",
"""<p class="lead">Precio del kWh en la tarifa regulada PVPC para cada hora, con datos oficiales de Red Eléctrica. El precio de mañana se publica cada tarde, hacia las 20:30.</p>
<div class="card"><div id="tabs" class="share" style="margin:0 0 12px"></div><div id="pv">Cargando precios…</div></div>
<h2>Cómo leer el precio de la luz</h2><p>Si tienes la tarifa regulada (PVPC), el precio que pagas por cada kWh cambia cada hora. En verde están las horas más baratas del día, en amarillo las intermedias y en rojo las más caras. Programar la lavadora, el lavavajillas, la secadora o la carga del coche eléctrico en las horas verdes es la forma más sencilla de bajar la factura sin cambiar de hábitos.</p>
<p>El precio que mostramos es el término de energía del PVPC en €/kWh, con peajes y cargos incluidos, sin impuestos. A tu factura se suman el término de potencia, el impuesto eléctrico, el alquiler del contador y el IVA. Si tienes una tarifa del mercado libre con precio fijo, el precio por horas no te afecta: mira el precio del kWh en tu contrato.</p>
<h2>Por qué la luz suele ser más barata de madrugada y el fin de semana</h2><p>El precio del PVPC suma el mercado mayorista y los peajes y cargos, que tienen tres tramos: <b>punta</b> (de 10:00 a 14:00 y de 18:00 a 22:00), <b>llano</b> (de 8:00 a 10:00, de 14:00 a 18:00 y de 22:00 a 24:00) y <b>valle</b> (de 0:00 a 8:00). Los sábados, domingos y festivos nacionales todas las horas son valle, por eso ese día los precios suelen bajar. En invierno, las horas más caras suelen ser las de la tarde-noche, cuando se juntan calefacción, cocina e iluminación y hay menos producción solar; a mediodía, el sol suele abaratar el mercado.</p>
<h2>¿Cuánto me cuesta usar un electrodoméstico ahora?</h2><p>Con el precio de esta hora puedes calcular lo que te cuesta cada aparato en la <a href="consumo-electrodomesticos.html">calculadora de consumo de electrodomésticos</a>, el <a href="coste-aire-acondicionado.html">aire acondicionado</a> o la <a href="coste-calefaccion-electrica.html">calefacción eléctrica</a>.</p>
<p class="note">Fuente: Red Eléctrica de España (REE), precios del mercado eléctrico, PVPC. Actualización automática varias veces al día.</p>""",
[("¿A qué hora es más barata la luz hoy?", "Arriba tienes las horas ordenadas por precio: las marcadas en verde son las más baratas del día según el PVPC publicado por Red Eléctrica."),
 ("¿Cuándo se publica el precio de la luz de mañana?", "Red Eléctrica publica el precio PVPC del día siguiente cada tarde, normalmente hacia las 20:30. En cuanto está disponible, aparece aquí en la pestaña de mañana."),
 ("¿Me afecta el precio por horas si estoy en el mercado libre?", "Solo si tu contrato es indexado o tiene precios por tramos. Con un precio fijo por kWh pagas lo mismo a cualquier hora."),
 ("¿Qué es el PVPC?", "El Precio Voluntario para el Pequeño Consumidor es la tarifa regulada de la luz para potencias de hasta 10 kW. Su precio cambia cada hora según el mercado mayorista.")],
"Precio de la luz hoy por horas",
"""let D=null,dia=null;
const fmtD=new Intl.DateTimeFormat('sv-SE',{timeZone:'Europe/Madrid'});
const hNow=()=>Number(new Intl.DateTimeFormat('es-ES',{timeZone:'Europe/Madrid',hour:'2-digit',hourCycle:'h23'}).format(new Date()));
const pr=x=>x.toLocaleString('es-ES',{minimumFractionDigits:4,maximumFractionDigits:4})+' €/kWh';
const hh=h=>String(h).padStart(2,'0')+':00';
function nombre(k){const hoy=fmtD.format(new Date());const m=fmtD.format(new Date(Date.now()+864e5));return k==hoy?'Hoy':k==m?'Mañana':new Date(k+'T12:00').toLocaleDateString('es-ES',{weekday:'long',day:'numeric',month:'long'});}
function tabs(){const t=document.getElementById('tabs');const ks=Object.keys(D.dias).filter(k=>k>=fmtD.format(new Date(Date.now()-864e5)));
t.innerHTML=ks.map(k=>'<a href="#" data-k="'+k+'" onclick="dia=this.dataset.k;pinta();return false" style="'+(k==dia?'background:#0b7285;color:#fff':'')+'">'+nombre(k)+'</a>').join('');}
function pinta(){tabs();const v=D.dias[dia];const ps=v.map(x=>x[1]);const s=[...ps].sort((a,b)=>a-b);const t1=s[Math.floor(s.length/3)],t2=s[Math.floor(2*s.length/3)];
const col=p=>p<t1?'#2f9e44':p<t2?'#f59f00':'#e03131';const avg=ps.reduce((a,b)=>a+b,0)/ps.length;const mx=s[s.length-1];
const esHoy=dia==fmtD.format(new Date());const hn=hNow();const cur=esHoy?v.find(x=>x[0]==hn):null;
let best=null;for(let i=0;i+1<v.length;i++){const c=v[i][1]+v[i+1][1];if(!best||c<best[1])best=[v[i][0],c];}
const mn=v.reduce((a,b)=>b[1]<a[1]?b:a),mxh=v.reduce((a,b)=>b[1]>a[1]?b:a);
let h='';if(cur)h+='<div style="font-size:1.05rem">Ahora ('+hh(cur[0])+' a '+hh((cur[0]+1)%24)+'):<b class="big" style="font-size:2rem;display:block;color:'+col(cur[1])+'">'+pr(cur[1])+'</b></div>';
h+='<table><tr><td>Precio medio</td><td><b>'+pr(avg)+'</b></td></tr><tr><td>Hora más barata</td><td><b style="color:#2f9e44">'+hh(mn[0])+'</b> · '+pr(mn[1])+'</td></tr><tr><td>Hora más cara</td><td><b style="color:#e03131">'+hh(mxh[0])+'</b> · '+pr(mxh[1])+'</td></tr><tr><td>Mejor momento para la lavadora (2 h)</td><td><b>'+hh(best[0])+' a '+hh((best[0]+2)%24)+'</b></td></tr></table>';
h+='<div style="display:flex;align-items:flex-end;gap:2px;height:160px;margin:18px 0 4px">'+v.map(x=>'<div title="'+hh(x[0])+' '+pr(x[1])+'" style="flex:1;height:'+Math.max(6,Math.round(x[1]/mx*100))+'%;background:'+col(x[1])+';border-radius:3px 3px 0 0;'+(cur&&x[0]==cur[0]?'outline:2px solid #1d2433;':'')+'"></div>').join('')+'</div>';
h+='<div style="display:flex;justify-content:space-between;font-size:.75rem;color:#6b7185"><span>00h</span><span>06h</span><span>12h</span><span>18h</span><span>23h</span></div>';
h+='<h3 style="margin-top:20px">Todas las horas</h3><table><tr><th>Hora</th><th>€/kWh</th></tr>'+v.map(x=>'<tr'+(cur&&x[0]==cur[0]?' style="font-weight:700"':'')+'><td><span style="display:inline-block;width:10px;height:10px;border-radius:50%;background:'+col(x[1])+';margin-right:8px"></span>'+hh(x[0])+' a '+hh((x[0]+1)%24)+'</td><td>'+pr(x[1])+'</td></tr>').join('')+'</table>';
document.getElementById('pv').innerHTML=h;}
fetch('pvpc.json',{cache:'no-store'}).then(r=>r.json()).then(j=>{D=j;const ks=Object.keys(D.dias).sort();const hoy=fmtD.format(new Date());dia=ks.includes(hoy)?hoy:ks[ks.length-1];pinta();}).catch(()=>{document.getElementById('pv').textContent='No hemos podido cargar los precios. Inténtalo de nuevo en unos minutos.';});"""))

# --- Calculadora de la factura de la luz ---
S['tools'].insert(1, ("calcular-factura-luz", "Calcula tu factura de la luz", "Desglose completo: potencia, energía, impuesto eléctrico, contador e IVA.", "Factura"))
S['aff']["calcular-factura-luz"] = CNMC + ENCH
P.append(("calcular-factura-luz", "Calcular factura de la luz: simulador con impuestos 2026 | GastoLuz",
"Calcula tu factura de la luz paso a paso: término de potencia, energía, bono social, impuesto eléctrico, alquiler del contador e IVA. Comprueba si tu recibo está bien.",
"""<p class="lead">Copia los datos de tu contrato o de tu última factura y verás el recibo desglosado línea a línea, como lo calcula tu compañía.</p>
<div class="card"><div class="row"><div><label for="kw">Potencia contratada (kW)</label><input id="kw" inputmode="decimal" value="3,45"></div>
<div><label for="d">Días de la factura</label><input id="d" inputmode="numeric" value="30"></div>
<div><label for="p1">Precio potencia punta (€/kW·día)</label><input id="p1" inputmode="decimal" value="0,10"></div>
<div><label for="p2">Precio potencia valle (€/kW·día)</label><input id="p2" inputmode="decimal" value="0,04"></div>
<div><label for="e">Consumo (kWh)</label><input id="e" inputmode="decimal" value="270"></div>
<div><label for="pe">Precio medio de la energía (€/kWh)</label><input id="pe" inputmode="decimal" value="0,15"></div>
<div><label for="bs">Financiación bono social (€/día)</label><input id="bs" inputmode="decimal" value="0,02469"></div>
<div><label for="ct">Alquiler del contador (€/día)</label><input id="ct" inputmode="decimal" value="0,02663"></div></div>
<label for="iv">Impuesto indirecto</label><select id="iv"><option value="21">Península y Baleares: IVA 21 %</option><option value="10">IVA reducido 10 % (solo si el Gobierno lo activa)</option><option value="0">Canarias, vivienda hasta 10 kW: IGIC 0 %</option><option value="3">Canarias, resto: IGIC 3 %</option><option value="1">Ceuta y Melilla: IPSI 1 %</option></select>
<button onclick="calc()">Calcular factura</button><div class="res" id="r"></div></div>
<p class="note">Los precios de potencia y energía de ejemplo son orientativos: pon los de tu contrato (vienen en la factura, en «Detalle de la factura»). Si el contador es tuyo, pon 0 en el alquiler. Con tarifa PVPC, usa el precio medio del kWh que aparece en tu factura o mira el <a href="precio-luz-hoy.html">precio de la luz hoy</a>.</p>
<h2>Cómo se calcula la factura de la luz</h2><ol><li><b>Término de potencia</b> = kW × días × (precio punta + precio valle).</li><li><b>Término de energía</b> = kWh consumidos × precio del kWh.</li><li><b>Financiación del bono social</b> = importe diario × días.</li><li><b>Impuesto especial sobre la electricidad</b> = 5,11269632 % de la suma de los tres anteriores (con un mínimo de 1 € por cada 1.000 kWh).</li><li><b>Alquiler del contador</b> = importe diario × días (el regulado para un contador digital monofásico es 0,02663 €/día, unos 0,81 € al mes).</li><li><b>IVA</b> = 21 % de todo lo anterior, impuesto eléctrico incluido.</li></ol>
<p><b>Ejemplo:</b> 3,45 kW, 30 días y 270 kWh a 0,15 €/kWh. Potencia: 3,45 × 30 × 0,14 = 14,49 €. Energía: 40,50 €. Bono social: 0,74 €. Impuesto eléctrico: 2,85 €. Contador: 0,80 €. IVA: 12,47 €. <b>Total: 71,85 €</b>, es decir, unos 0,27 € por cada kWh consumido cuando se suman todos los costes.</p>
<h2>Cómo pagar menos</h2><ul><li>Si la potencia pesa mucho en tu factura, comprueba si puedes <a href="potencia-contratada.html">bajar la potencia contratada</a>: cada kW menos ahorra unos 50 € al año con estos precios.</li><li>Mira qué aparatos gastan más con la <a href="consumo-electrodomesticos.html">calculadora de consumo de electrodomésticos</a>.</li><li>Compara ofertas en el <a href="https://comparador.cnmc.gob.es/" rel="noopener" target="_blank">comparador oficial de la CNMC</a> usando tu consumo real.</li></ul>""",
[("¿Cómo se calcula la factura de la luz?", "Se suman el término de potencia (kW × días × precio), el de energía (kWh × precio) y la financiación del bono social; sobre eso se aplica el impuesto eléctrico del 5,11 %, se añade el alquiler del contador y, al total, el IVA del 21 %."),
 ("¿Qué IVA tiene la luz ahora?", "En la península y Baleares, el 21 %. En la primavera de 2026 el Real Decreto-ley 7/2026 lo bajó temporalmente al 10 % (y el impuesto eléctrico al 0,5 %) para contratos de hasta 10 kW; las facturas emitidas desde el 1 de junio de 2026 vuelven al 21 % y al 5,11 %. Canarias paga IGIC y Ceuta y Melilla, IPSI."),
 ("¿Cuánto es el impuesto eléctrico?", "El 5,11269632 % de la suma de potencia, energía y bono social, con un mínimo de 1 € por cada 1.000 kWh consumidos en viviendas."),
 ("¿Cuánto se paga por el alquiler del contador?", "El precio regulado de un contador digital monofásico de alquiler es de 0,02663 € al día, unos 0,81 € al mes más IVA. Si el contador es de tu propiedad, no pagas alquiler.")],
"Calculadora de la factura de la luz",
"""function calc(){const d=v('d'),pot=v('kw')*d*(v('p1')+v('p2')),en=v('e')*v('pe'),bs=v('bs')*d,b1=pot+en+bs,iee=Math.max(b1*0.0511269632,v('e')*0.001),ct=v('ct')*d,b2=b1+iee+ct,t=+document.getElementById('iv').value,iva=b2*t/100,tot=b2+iva;
const L=[['Término de potencia',pot],['Término de energía',en],['Financiación bono social',bs],['Impuesto eléctrico (5,11 %)',iee],['Alquiler del contador',ct],['Impuesto indirecto ('+nf(t)+' %)',iva]];
const km=v('e')>0?' · '+nf(tot/v('e'),3)+' € por kWh con todo incluido':'';
show('r','Total de la factura:<b class="big">'+eur(tot)+'</b>'+nf(d,0)+' días'+km+'<table>'+L.map(x=>'<tr><td>'+x[0]+'</td><td style="text-align:right">'+eur(x[1])+'</td><td style="text-align:right;color:#6b7185">'+nf(x[1]/tot*100,0)+' %</td></tr>').join('')+'</table>');}"""))

# --- Consumo de la freidora de aire frente al horno ---
S['tools'].insert(3, ("consumo-freidora-aire", "Freidora de aire vs horno", "Cuánto gasta la airfryer, el horno o el microondas en cada receta.", ""))
S['aff']["consumo-freidora-aire"] = amz("freidora de aire", "Freidoras de aire") + amz("papel freidora de aire", "Papel y moldes para airfryer") + ENCH
P.append(("consumo-freidora-aire", "Consumo de la freidora de aire: cuánto gasta frente al horno | GastoLuz",
"Calcula cuánto gasta tu freidora de aire en cada receta y compárala con el horno y el microondas, con el precio de la luz de hoy. Ejemplo con patatas, pollo y bizcocho.",
"""<p class="lead">Elige la receta o pon tus tiempos y verás lo que cuesta cocinarla en la freidora de aire, en el horno y en el microondas, con el precio medio de la luz de hoy.</p>
<div class="card"><label for="rc">Receta</label><select id="rc" onchange="rec()"><option value="15,20,8">Patatas fritas (400 g)</option><option value="22,35,0">Muslos de pollo</option><option value="10,15,3">Verduras asadas</option><option value="35,40,0">Bizcocho</option><option value="12,15,6">Recalentar comida</option><option value="0,0,0">Personalizado</option></select>
<div class="row"><div><label for="ta">Minutos en freidora de aire</label><input id="ta" inputmode="numeric" value="15"></div>
<div><label for="pa">Potencia de la freidora (W)</label><input id="pa" inputmode="numeric" value="1500"></div>
<div><label for="th">Minutos en el horno (sin precalentar)</label><input id="th" inputmode="numeric" value="20"></div>
<div><label for="ph">Potencia del horno (W)</label><input id="ph" inputmode="numeric" value="2200"></div>
<div><label for="tm">Minutos en microondas (0 si no sirve)</label><input id="tm" inputmode="numeric" value="8"></div>
<div><label for="pr">Precio de la luz (€/kWh)</label><input id="pr" inputmode="decimal" value="0,15"></div></div>
<label class="chk"><input type="checkbox" id="pc" checked><span>Precalentar el horno 10 minutos</span></label>
<label for="vs">Veces a la semana</label><input id="vs" inputmode="numeric" value="3">
<button onclick="calc()">Comparar consumo</button><div class="res" id="r"></div></div>
<p class="note" id="pn">El precio por defecto es orientativo. Con tarifa regulada (PVPC) usamos la media de hoy publicada por Red Eléctrica; con tarifa fija, pon el precio del kWh de tu contrato.</p>
<h2>Cómo calculamos el consumo</h2><p>Consumo (kWh) = potencia (W) × minutos ÷ 60 ÷ 1.000 × <b>factor de uso</b>. Ni la freidora ni el horno tiran de toda su potencia todo el rato: la resistencia se apaga y se enciende para mantener la temperatura. Con medidas de enchufe, una freidora de aire trabaja de media alrededor del <b>80 %</b> del tiempo y un horno ya caliente en torno al <b>60 %</b>; el precalentado sí va a plena potencia. El microondas consume prácticamente su potencia nominal de entrada (usamos 1.000 W a máxima potencia).</p>
<table><tr><th>Aparato</th><th>Potencia típica</th><th>Por qué gasta lo que gasta</th></tr>
<tr><td>Freidora de aire</td><td>1.400 – 1.800 W</td><td>Cesta pequeña: calienta poco aire y no necesita precalentar.</td></tr>
<tr><td>Horno eléctrico</td><td>2.000 – 3.000 W</td><td>Calienta 50-70 litros de cavidad y pierde calor por la puerta.</td></tr>
<tr><td>Microondas</td><td>800 – 1.200 W</td><td>Calienta el agua del alimento, no el aire: es lo más barato para recalentar.</td></tr></table>
<p><b>Ejemplo:</b> unas patatas en la freidora de 1.500 W durante 15 minutos gastan 1,5 × 0,25 × 0,8 = 0,30 kWh, unos 4,5 céntimos a 0,15 €/kWh. En un horno de 2.200 W con 10 minutos de precalentado y 20 de cocción: 0,37 + 0,44 = 0,81 kWh, unos 12 céntimos. Haciéndolo 3 veces por semana, la freidora ahorra unos 12 € al año. No es una fortuna, pero en raciones pequeñas la airfryer gasta menos de la mitad que el horno.</p>
<h2>Cuándo compensa cada uno</h2><ul><li><b>Raciones para 1-3 personas</b>: freidora de aire, siempre.</li><li><b>Mucha cantidad o bandejas grandes</b>: el horno, porque en la freidora tendrías que hacer varias tandas.</li><li><b>Recalentar</b>: el microondas, aunque la freidora deja mejor textura en rebozados y pizza.</li><li>Cocina en las <a href="precio-luz-hoy.html">horas más baratas del día</a> si tienes PVPC y mide tus aparatos reales con un enchufe medidor. Para ver el resto de la casa, usa la calculadora de <a href="consumo-electrodomesticos.html">consumo de electrodomésticos</a>.</li></ul>""",
[("¿Cuánto gasta una freidora de aire por hora?", "Una de 1.500 W gasta como máximo 1,5 kWh en una hora; como el termostato la apaga a ratos, en la práctica son unos 1,2 kWh, unos 18 céntimos a 0,15 €/kWh. Una receta normal de 15-20 minutos cuesta entre 4 y 6 céntimos."),
 ("¿Qué gasta más, el horno o la freidora de aire?", "El horno. Tiene más potencia, una cavidad mucho mayor que calentar y suele necesitar precalentado. Para la misma receta en cantidad pequeña, la freidora de aire gasta entre la mitad y un tercio."),
 ("¿Gasta mucho una freidora de aire en la factura de la luz?", "No. Usándola a diario 20 minutos son unos 0,4 kWh al día, unos 12 kWh al mes: menos de 2 € al mes a 0,15 €/kWh."),
 ("¿Es más barato el microondas que la freidora de aire?", "Para recalentar sí, porque tarda menos y calienta directamente el alimento. Para cocinar o dorar, la freidora es la opción más eficiente.")],
"Consumo de la freidora de aire frente al horno",
"""function rec(){const x=document.getElementById('rc').value.split(',').map(Number);if(x[0]){document.getElementById('ta').value=x[0];document.getElementById('th').value=x[1];document.getElementById('tm').value=x[2];}calc();}
function calc(){const p=v('pr'),w=v('vs')*52,a=v('pa')*v('ta')/60/1000*0.8,h=(document.getElementById('pc').checked?v('ph')*10/60/1000:0)+v('ph')*v('th')/60/1000*0.6,m=1000*v('tm')/60/1000;
const R=[['Freidora de aire',a],['Horno',h]];if(v('tm')>0)R.push(['Microondas',m]);const mn=Math.min(...R.map(x=>x[1]));
const c=x=>nf(x*p*100,1)+' cént.';
show('r','Freidora de aire:<b class="big">'+c(a)+' por receta</b>'+(h>0?'Gasta un <b>'+nf((1-a/h)*100,0)+' % menos</b> que el horno: ahorras <b>'+eur((h-a)*p*w)+' al año</b> cocinando '+nf(v('vs'),0)+' veces por semana.':'')+'<table><tr><th>Aparato</th><th>kWh</th><th>Por receta</th><th>Al año</th></tr>'+R.map(x=>'<tr><td>'+(x[1]==mn?'<b>'+x[0]+'</b>':x[0])+'</td><td>'+nf(x[1],2)+'</td><td>'+c(x[1])+'</td><td>'+eur(x[1]*p*w)+'</td></tr>').join('')+'</table>');}
fetch('pvpc.json',{cache:'no-store'}).then(r=>r.json()).then(j=>{const k=Object.keys(j.dias).sort(),d=new Date(),t=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'),H=j.dias[t]||j.dias[k[k.length-1]];if(!H||!H.length)return;const av=H.reduce((s,x)=>s+x[1],0)/H.length;document.getElementById('pr').value=av.toFixed(3).replace('.',',');document.getElementById('pn').innerHTML='Precio: media del PVPC de '+(j.dias[t]?'hoy':'último día disponible')+' según Red Eléctrica ('+av.toFixed(3).replace('.',',')+' €/kWh, impuestos aparte). Si tienes tarifa fija, cambia el precio por el de tu contrato. <a href="precio-luz-hoy.html">Ver precio por horas</a>.';calc();}).catch(()=>{});"""))

# --- Consumo de las luces de Navidad con el PVPC de las horas en que se encienden ---
S['tools'].insert(2, ("consumo-luces-navidad", "Consumo de las luces de Navidad", "Lo que cuestan tus guirnaldas y adornos al día y en toda la Navidad, con el precio de la luz por horas.", ""))
S['aff']["consumo-luces-navidad"] = amz("luces navidad led temporizador", "Luces LED con temporizador") + amz("enchufe temporizador programable", "Enchufes con temporizador") + ENCH
P.append(("consumo-luces-navidad", "Consumo de las luces de Navidad: cuánto gastan al día y al mes | GastoLuz",
"Calcula cuánto cuestan tus luces de Navidad LED o tradicionales con el precio de la luz de las horas en que las enciendes (PVPC de hoy), por día y en toda la temporada.",
"""<p class="lead">Pon cuántos adornos tienes, a qué hora los enciendes y cuántas horas. Calculamos el coste con el precio real de esas horas (PVPC de hoy, impuestos incluidos) y lo que ahorras con LED y temporizador.</p>
<div class="card"><b>Tus luces</b><p class="note" style="margin:2px 0 6px">Cantidad · vatios de cada uno (mira la etiqueta del transformador o la caja)</p><div id="it"></div>
<div class="row"><div><label for="hi">Hora de encendido</label><select id="hi"></select></div>
<div><label for="hh">Horas encendidas al día</label><input id="hh" inputmode="decimal" value="5"></div>
<div><label for="dd">Días de Navidad</label><input id="dd" inputmode="numeric" value="37"></div>
<div><label for="ta">Tarifa</label><select id="ta" onchange="calc()"><option value="p">PVPC (precio por horas)</option><option value="f">Precio fijo</option></select></div></div>
<label for="pf">Precio fijo del kWh si no tienes PVPC (€/kWh, sin impuestos)</label><input id="pf" inputmode="decimal" value="0,13">
<button onclick="calc()">Calcular coste</button><div class="res" id="r" aria-live="polite"></div>
<p class="note" id="pn">Precio PVPC: cargando el de hoy de Red Eléctrica…</p></div>
<h2>Cuánto consumen los adornos más habituales</h2><table><tr><th>Adorno</th><th>Potencia típica</th><th>5 h al día durante 37 días</th></tr>
<tr><td>Guirnalda LED de 100 luces</td><td>4 – 6 W</td><td>≈ 0,9 kWh</td></tr>
<tr><td>Guirnalda de bombillitas incandescentes (100)</td><td>35 – 45 W</td><td>≈ 7,4 kWh</td></tr>
<tr><td>Cortina LED de balcón o ventana</td><td>15 – 30 W</td><td>≈ 4,1 kWh</td></tr>
<tr><td>Figura o reno luminoso LED</td><td>20 – 40 W</td><td>≈ 5,6 kWh</td></tr>
<tr><td>Proyector LED o láser de fachada</td><td>5 – 10 W</td><td>≈ 1,4 kWh</td></tr></table>
<h2>Cómo se calcula</h2><p>Consumo (kWh) = vatios totales × horas ÷ 1.000. Con <b>PVPC</b> el precio cambia cada hora, así que sumamos hora a hora el precio publicado por Red Eléctrica para las horas en que tienes las luces encendidas, y añadimos el impuesto eléctrico (5,11 %) y el IVA (21 %). Las luces de Navidad suelen encenderse al anochecer, que coincide con las horas más caras del día, por eso el coste por kWh sale mayor que la media diaria.</p>
<p><b>Ejemplo:</b> un árbol con 2 guirnaldas LED (5 W cada una) y una cortina LED en el balcón (24 W) suman 34 W. Encendidas 5 horas al día son 0,17 kWh: con un precio de 0,30 €/kWh en esas horas, unos 6 céntimos al día con impuestos y <b>poco más de 2 € en toda la Navidad</b>. Si fueran guirnaldas incandescentes de 40 W, solo esas dos costarían unas cuatro veces más.</p>
<h2>Trucos para que no se note en la factura</h2><ul><li><b>Pásate al LED</b>: gasta hasta un 90 % menos que las bombillitas de toda la vida y apenas se calienta.</li><li><b>Usa temporizador</b>: dejarlas encendidas toda la noche multiplica el gasto por cuatro o cinco sin que nadie las vea.</li><li>Comprueba que las de exterior tengan protección <b>IP44</b> o superior y no conectes muchas guirnaldas en cadena a la misma regleta.</li></ul>
<p>Mira a qué horas está más cara la luz en el <a href="precio-luz-hoy.html">precio de la luz hoy por horas</a>, calcula el resto de la casa con el <a href="consumo-electrodomesticos.html">consumo de electrodomésticos</a> o compara bombillas con el <a href="ahorro-led.html">ahorro al cambiar a LED</a>. Y si este invierno usas radiadores, revisa el <a href="coste-calefaccion-electrica.html">coste de la calefacción eléctrica</a>.</p>
<p>¿Vas a usar el horno para un asado largo? Calcula lo que gasta en la calculadora de <a href="consumo-horno-electrico.html">consumo del horno eléctrico</a> según la temperatura y la hora.</p>""",
[("¿Cuánto gastan las luces de Navidad al mes?", "Muy poco si son LED: un árbol con un par de guirnaldas de 5 W encendidas 5 horas al día gasta unos 1,5 kWh al mes: alrededor de 50 céntimos con impuestos. Con guirnaldas incandescentes de 40 W el gasto se multiplica por ocho."),
 ("¿Cuánto consume una tira de luces LED de Navidad?", "Una guirnalda LED de 100 luces consume entre 4 y 6 W, es decir, unos 0,005 kWh por hora: alrededor de 2 céntimos por cada 10 horas encendida."),
 ("¿Gasta más dejar las luces de Navidad encendidas toda la noche?", "Sí: el consumo es proporcional a las horas. Pasar de 5 a 24 horas al día multiplica el gasto casi por cinco. Un enchufe con temporizador evita olvidos."),
 ("¿Las luces de Navidad suben mucho la factura de la luz?", "Con LED, normalmente menos de 3 € en toda la temporada. Lo que más sube la factura en invierno es la calefacción eléctrica y el termo, no los adornos.")],
"Calculadora del consumo de las luces de Navidad",
"""const IT=[['Guirnalda LED (100 luces)',2,5],['Guirnalda incandescente (100 luces)',0,40],['Cortina LED de balcón o ventana',1,24],['Figura luminosa LED',0,30],['Proyector LED de fachada',0,8],['Otros adornos',0,10]];
document.getElementById('it').innerHTML=IT.map((x,i)=>'<div class="chk"><input type="number" min="0" id="q'+i+'" value="'+x[1]+'" aria-label="Cantidad de '+x[0]+'" oninput="calc()"><span>'+x[0]+'</span><input type="number" min="0" id="w'+i+'" value="'+x[2]+'" aria-label="Vatios de '+x[0]+'" oninput="calc()" style="width:76px"> W</div>').join('');
const hs=document.getElementById('hi');for(let h=0;h<24;h++)hs.insertAdjacentHTML('beforeend','<option value="'+h+'"'+(h==18?' selected':'')+'>'+String(h).padStart(2,'0')+':00</option>');hs.onchange=calc;
let HP=null;const TX=1.0511269632*1.21;
function pr(ini,hrs){if(document.getElementById('ta').value=='f'||!HP)return v('pf');let s=0,n=0;for(let k=0;k<Math.ceil(hrs);k++){const w=Math.min(1,hrs-k);s+=HP[(ini+k)%24]*w;n+=w;}return n?s/n:v('pf');}
function calc(){let W=0,Wi=0;IT.forEach((x,i)=>{const q=v('q'+i),w=v('w'+i);W+=q*w;if(i==0)Wi+=q*40;else if(i==2)Wi+=q*150;else Wi+=q*w;});
const ini=+hs.value,h=Math.min(24,v('hh')),d=v('dd'),p=pr(ini,h)*TX,kd=W*h/1000,cd=kd*p,ct=cd*d;
if(W<=0){show('r','Añade al menos un adorno con sus vatios.');return;}
const p24=pr(0,24)*TX,c24=W*24/1000*p24*d,cin=Wi*h/1000*p*d;
let t='Toda la Navidad ('+nf(d,0)+' días):<b class="big">'+eur(ct)+'</b>'+nf(W,0)+' W en total · '+nf(kd,3)+' kWh al día · <b>'+eur(cd)+' al día</b> a '+nf(p,3)+' €/kWh con impuestos.';
if(c24>ct*1.05)t+='<br>Si las dejaras encendidas las 24 horas: '+eur(c24)+' (<b>'+eur(c24-ct)+' más</b>). Un temporizador lo evita.';
if(Wi>W*1.05)t+='<br>Con guirnaldas y cortinas incandescentes en vez de LED pagarías unos '+eur(cin)+': el LED te ahorra <b>'+eur(cin-ct)+'</b>.';
show('r',t);}
fetch('pvpc.json',{cache:'no-store'}).then(r=>r.json()).then(j=>{const k=Object.keys(j.dias).sort(),d=new Date(),t=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'),H=j.dias[t]||j.dias[k[k.length-1]];if(!H||H.length<24)return;HP=[];H.forEach(x=>{HP[x[0]]=x[1];});
document.getElementById('pn').innerHTML='Precio PVPC de '+(j.dias[t]?'hoy':'último día disponible')+' por horas según Red Eléctrica. Con tarifa de precio fijo, elige «Precio fijo» y pon el de tu contrato. <a href="precio-luz-hoy.html">Ver todas las horas</a>.';calc();}).catch(()=>{document.getElementById('pn').textContent='No se ha podido cargar el PVPC de hoy: usamos el precio fijo indicado.';});"""))

# --- Estufa de butano vs calefacción eléctrica vs bomba de calor (precio bombona: BOE-A-2026-23896; precio luz: pvpc.json) ---
S['tools'].insert(3, ("estufa-butano-vs-electrica", "Butano, radiador o bomba de calor", "Qué calefacción sale más barata con el precio de la bombona y de la luz de hoy.", "Butano vs luz"))
S['aff']["estufa-butano-vs-electrica"] = amz("detector monoxido de carbono", "Detectores de monóxido de carbono") + amz("radiador bajo consumo termostato", "Radiadores con termostato") + amz("termometro higrometro digital", "Termómetros de habitación")
P.append(("estufa-butano-vs-electrica", "Estufa de butano o eléctrica: ¿qué calefacción es más barata? | GastoLuz",
"Compara lo que cuesta calentarte con estufa de butano (bombona a 19,55 €), radiador eléctrico o aire acondicionado con bomba de calor, con el precio de la luz de hoy. Coste por hora, mes e invierno.",
"""<p class="lead">Indica cuánto calor necesitas y cuántas horas enciendes la calefacción. Verás lo que cuesta con <b>estufa de butano</b>, con <b>radiador o calefactor eléctrico</b> y con <b>bomba de calor</b> (aire acondicionado en modo calor), con el precio oficial de la bombona y el de la luz de hoy.</p>
<div class="card"><div class="row"><div><label for="kw">Calor necesario (kW)</label><input id="kw" inputmode="decimal" value="2,5"></div>
<div><label for="h">Horas al día</label><input id="h" inputmode="decimal" value="5"></div>
<div><label for="d">Días de calefacción en el invierno</label><input id="d" inputmode="numeric" value="120"></div>
<div><label for="bo">Precio de la bombona de 12,5 kg (€)</label><input id="bo" inputmode="decimal" value="19,55"></div>
<div><label for="p">Precio de la luz (€/kWh, con impuestos)</label><input id="p" inputmode="decimal" value="0,15"></div>
<div><label for="sc">Rendimiento de la bomba de calor (SCOP)</label><input id="sc" inputmode="decimal" value="3,5"></div></div>
<p class="note" id="pn">Como referencia, una habitación o salón de 20-25 m² necesita unos 2-2,5 kW; una estufa de butano típica da 4,2 kW al máximo y unos 1,5-2,5 kW en las posiciones intermedias.</p>
<button onclick="calc()">Comparar calefacciones</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>Cuánto cuesta cada kWh de calor</h2><p>Una bombona de butano de 12,5 kg cuesta <b>19,55 €</b> desde el 17 de noviembre de 2026 (precio máximo regulado, revisado cada dos meses por la <a href="https://www.boe.es/boe/dias/2026/11/16/pdfs/BOE-A-2026-23896.pdf" rel="noopener" target="_blank">Resolución de 12 de noviembre de 2026 publicada en el BOE</a>; la próxima revisión es el tercer martes de enero). El butano da unos <b>12,7 kWh de calor por kilo</b>, es decir, unos 159 kWh por bombona. Como la estufa suelta en la habitación todo el calor de la combustión, cada kWh de calor sale a unos <b>0,12 €</b>.</p>
<p>Un radiador, calefactor, acumulador o panel eléctrico convierte 1 kWh de luz en 1 kWh de calor, así que paga el precio del kWh tal cual: entre 0,10 y 0,40 € según la hora con la tarifa regulada (<a href="precio-luz-hoy.html">mira el precio de la luz hoy</a>). Una <b>bomba de calor</b> (el aire acondicionado en modo calor) saca de 3 a 4 kWh de calor por cada kWh de luz, por eso suele ser la opción más barata.</p>
<p><b>Fórmulas:</b> butano = kWh de calor ÷ 12,7 × precio de la bombona ÷ 12,5. Eléctrico = kWh × precio de la luz. Bomba de calor = kWh × precio de la luz ÷ SCOP.</p>
<table><tr><th>2,5 kW · 5 h al día</th><th>Al día</th><th>Al mes</th></tr>
<tr><td>Estufa de butano (19,55 €)</td><td>1,54 €</td><td>46,18 €</td></tr>
<tr><td>Radiador eléctrico (0,15 €/kWh)</td><td>1,88 €</td><td>56,25 €</td></tr>
<tr><td>Bomba de calor (SCOP 3,5)</td><td>0,54 €</td><td>16,07 €</td></tr></table>
<p>Con 12,5 kWh de calor al día gastas casi 1 kg de butano: una bombona te dura unos <b>13 días</b>. El butano compensa frente al radiador cuando la luz pasa de unos 0,12 €/kWh, sobre todo en las horas punta de la tarde; si puedes usar el radiador en las horas valle, la diferencia se reduce o se invierte.</p>
<h2>Seguridad con la estufa de butano</h2><ul><li>Ventila la habitación: deja una rendija abierta y no la uses en dormitorios mientras duermes ni en baños.</li><li>Un <b>detector de monóxido de carbono</b> cuesta menos que una bombona y avisa a tiempo.</li><li>Revisa la goma y el regulador: tienen fecha de caducidad impresa.</li><li>La combustión suelta vapor de agua: si ves condensación en los cristales, ventila más.</li></ul>
<p>Calcula también el <a href="coste-calefaccion-electrica.html">coste de tu radiador eléctrico</a>, el del <a href="coste-aire-acondicionado.html">aire acondicionado con bomba de calor</a> o la <a href="potencia-contratada.html">potencia que necesitas</a> si enciendes varios aparatos a la vez.</p>""",
[("¿Qué es más barato, una estufa de butano o un radiador eléctrico?", "Con la bombona a 19,55 €, el calor del butano sale a unos 0,12 € por kWh. Un radiador eléctrico cuesta lo que pagues por el kWh de luz: si pagas más de 0,12-0,13 €/kWh con impuestos, el butano es más barato; en horas valle, el radiador puede salir mejor."),
 ("¿Cuánto dura una bombona de butano en una estufa?", "Depende de la potencia: al máximo (unos 4,2 kW) una estufa gasta alrededor de 0,33 kg por hora y la bombona dura unas 38 horas. En potencia media (unos 2 kW) dura unas 80 horas."),
 ("¿Cuánto cuesta la bombona de butano ahora?", "19,55 € la bombona de 12,5 kg, desde el 17 de noviembre de 2026. El precio máximo lo revisa el Ministerio cada dos meses y se publica en el BOE; la próxima revisión será el tercer martes de enero de 2027."),
 ("¿Es más barato calentar con aire acondicionado?", "Casi siempre. Una bomba de calor da de 3 a 4 kWh de calor por cada kWh de luz, así que calentar con ella cuesta entre la mitad y un tercio que con butano o con radiadores eléctricos.")],
"Estufa de butano o calefacción eléctrica: ¿qué sale más barato?",
"""function calc(){const kw=v('kw'),h=v('h'),dd=v('d'),bo=v('bo'),p=v('p'),sc=v('sc')||3.5,e=kw*h;
if(e<=0){show('r','Indica la potencia de calor y las horas al día.');return;}
const kg=e/12.7,cb=kg*bo/12.5,ce=e*p,cp=e*p/sc,o=[['Estufa de butano',cb],['Radiador o calefactor eléctrico',ce],['Bomba de calor (aire acondicionado)',cp]].sort((a,b)=>a[1]-b[1]);
let t='<div style="overflow-x:auto"><table style="font-size:.9rem"><tr><th>Sistema</th><th>Hora</th><th>Mes</th><th>Invierno</th></tr>'+o.map(x=>'<tr><td>'+x[0]+'</td><td>'+eur(x[1]/h)+'</td><td>'+eur(x[1]*30)+'</td><td><b>'+eur(x[1]*dd)+'</b></td></tr>').join('')+'</table></div>';
const eq=bo/12.5/12.7;
show('r','Lo más barato: <b>'+o[0][0].toLowerCase()+'</b><b class="big">'+eur(o[0][1]*dd)+' en el invierno</b>'+t+'Necesitas '+nf(e,1)+' kWh de calor al día: '+nf(kg,2)+' kg de butano, así que una bombona te dura <b>'+nf(12.5/kg,0)+' días</b> ('+nf(dd*kg/12.5,1)+' bombonas en el invierno).<br>El butano sale más barato que el radiador cuando la luz pasa de <b>'+nf(eq,3)+' €/kWh</b>.');}
fetch('pvpc.json',{cache:'no-store'}).then(r=>r.json()).then(j=>{const k=Object.keys(j.dias).sort(),d=new Date(),t=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'),H=j.dias[t]||j.dias[k[k.length-1]];if(!H||H.length<20)return;
const m=H.reduce((a,x)=>a+x[1],0)/H.length*1.0511*1.21;document.getElementById('p').value=m.toFixed(3).replace('.',',');document.getElementById('pn').innerHTML='Precio de la luz: media de hoy de la tarifa regulada (PVPC, Red Eléctrica) con impuesto eléctrico e IVA. Si tienes tarifa de mercado libre, pon el precio de tu factura. Una habitación de 20-25 m² necesita unos 2-2,5 kW.';calc();}).catch(()=>{});
calc();"""))

# --- Consumo de la secadora (por tipo, carga y hora con el PVPC de pvpc.json) ---
S['tools'].insert(4, ("consumo-secadora", "Consumo de la secadora", "Cuánto cuesta cada secado según el tipo de secadora y la hora a la que la pones.", "Secadora"))
S['aff']["consumo-secadora"] = amz("secadora bomba de calor", "Secadoras con bomba de calor") + amz("tendedero electrico", "Tendederos eléctricos") + amz("deshumidificador", "Deshumidificadores")
P.append(("consumo-secadora", "¿Cuánto gasta una secadora? Coste por ciclo y mejor hora para ponerla | GastoLuz",
"Calcula cuánto consume tu secadora por ciclo, al mes y al año: bomba de calor, condensación o evacuación. Con el precio de la luz por horas de hoy para ver a qué hora te sale más barata.",
"""<p class="lead">Elige tu tipo de secadora y cuántas veces la pones. Te mostramos lo que cuesta cada secado y, con el precio de la luz por horas de hoy, a qué hora te sale más barato ponerla.</p>
<div class="card"><div class="row"><div><label for="ti">Tipo de secadora (8 kg)</label><select id="ti" onchange="tipo()"><option value="1.8|3">Bomba de calor</option><option value="4.5|2">Condensación</option><option value="4.8|2">Evacuación</option></select></div>
<div><label for="kw">Consumo por ciclo a carga completa (kWh)</label><input id="kw" inputmode="decimal" value="1,8"></div>
<div><label for="du">Duración del ciclo (horas)</label><input id="du" inputmode="decimal" value="3"></div>
<div><label for="ca">Carga</label><select id="ca"><option value="1">Llena</option><option value="0.6">Media carga</option></select></div>
<div><label for="cs">Secados por semana</label><input id="cs" inputmode="decimal" value="4"></div>
<div><label for="ho">Hora a la que la pones</label><select id="ho"></select></div>
<div><label for="p">Precio de la luz (€/kWh, si no usas el PVPC de hoy)</label><input id="p" inputmode="decimal" value="0,15"></div></div>
<p class="note" id="pn">Cargando el precio de la luz por horas de hoy…</p>
<button onclick="calc()">Calcular coste</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>Cuánto gasta cada tipo de secadora</h2><p>Lo que más cambia el consumo es la tecnología. Las secadoras de <b>bomba de calor</b> reaprovechan el calor del aire y gastan menos de la mitad que las de <b>condensación</b> o <b>evacuación</b>, que calientan el aire con una resistencia. A cambio tardan más en secar.</p>
<table><tr><th>Secadora 8 kg, llena</th><th>kWh/ciclo</th><th>€/ciclo*</th><th>Al año*</th></tr>
<tr><td>Bomba de calor</td><td>1,5 a 2</td><td>0,27 €</td><td>56 €</td></tr><tr><td>Condensación</td><td>4 a 5</td><td>0,68 €</td><td>140 €</td></tr><tr><td>Evacuación</td><td>4,5 a 5</td><td>0,72 €</td><td>150 €</td></tr></table>
<p class="note">* Con la luz a 0,15 €/kWh y 4 secados a la semana. Valores típicos de referencia. El dato exacto está en la etiqueta energética o el manual: si indica kWh por 100 ciclos, divide entre 100; en etiquetas antiguas que dan kWh al año, divide entre 160 ciclos.</p>
<p><b>Fórmula:</b> coste por ciclo = kWh del ciclo × carga × precio medio de la luz durante las horas que funciona. Con la tarifa regulada (PVPC), el mismo secado puede costar el doble a las 20:00 que de madrugada o a mediodía.</p>
<h2>Trucos para gastar menos</h2><ul><li>Centrifuga la ropa en la lavadora a 1.200-1.400 rpm: cuanta menos agua lleve, menos tiempo de secadora.</li><li>Limpia el filtro de pelusa en cada uso y el condensador cada mes.</li><li>Llénala sin apretar: a media carga gasta más por cada kilo de ropa.</li><li>Ponla en las horas más baratas: mira el <a href="precio-luz-hoy.html">precio de la luz hoy por horas</a>.</li></ul>
<p>¿Secas la ropa dentro de casa? Mira cuánto cuesta hacerlo con un <a href="consumo-deshumidificador.html">deshumidificador</a>. Compara con el resto de tu casa en el <a href="consumo-electrodomesticos.html">consumo de electrodomésticos</a>, comprueba si cabe en tu <a href="potencia-contratada.html">potencia contratada</a> junto con la calefacción o calcula tu <a href="calcular-factura-luz.html">factura de la luz</a>.</p>""",
[("¿Cuánto gasta una secadora por ciclo?", "Una de bomba de calor de 8 kg gasta entre 1,5 y 2 kWh por ciclo completo, unos 0,27 € con la luz a 0,15 €/kWh. Una de condensación o evacuación, entre 4 y 5 kWh: unos 0,70 € por secado."),
 ("¿Cuánto gasta una secadora al mes?", "Con 4 secados a la semana, unos 4,70 € al mes una de bomba de calor y entre 11,70 y 12,50 € una de condensación o evacuación, con el kWh a 0,15 €."),
 ("¿A qué hora es más barato poner la secadora?", "Con la tarifa regulada (PVPC), en las horas valle de madrugada (de 0 a 8 h) y, muchos días, a mediodía cuando hay mucha producción solar. Las horas más caras suelen ser de 19 a 22 h. Con tarifa de precio fijo da igual la hora.")],
"¿Cuánto gasta una secadora?",
"""let HP=null;const hs=document.getElementById('ho');for(let i=0;i<24;i++)hs.add(new Option(String(i).padStart(2,'0')+':00',i));hs.value=14;
function tipo(){const t=document.getElementById('ti').value.split('|');document.getElementById('kw').value=t[0].replace('.',',');document.getElementById('du').value=t[1];calc();}
function pm(h0,du){let s=0,w=0;for(let t=0;t<du;t+=0.25){const h=Math.floor(h0+t)%24;s+=HP[h];w++;}return s/w*1.0511*1.21;}
function calc(){const e=v('kw')*+document.getElementById('ca').value,du=Math.max(0.5,v('du')),cs=v('cs'),h0=+hs.value;
if(e<=0){show('r','Escribe el consumo por ciclo.');return;}
let pr=v('p'),txt='';if(HP){pr=pm(h0,du);let bh=0,bp=1e9,wh=0,wp=0;for(let h=0;h<24;h++){const x=pm(h,du);if(x<bp){bp=x;bh=h;}if(x>wp){wp=x;wh=h;}}
txt='<br>Hoy, la hora más barata para empezar es a las <b>'+String(bh).padStart(2,'0')+':00</b> ('+eur(e*bp)+' por secado) y la más cara a las '+String(wh).padStart(2,'0')+':00 ('+eur(e*wp)+').';}
const c=e*pr;show('r','Coste por secado:<b class="big">'+eur(c)+'</b>'+nf(e,2)+' kWh a '+nf(pr,3)+' €/kWh'+(HP?' (PVPC de hoy desde las '+String(h0).padStart(2,'0')+':00, con impuestos)':'')+'<br>Al mes: <b>'+eur(c*cs*52/12)+'</b> · Al año: <b>'+eur(c*cs*52)+'</b> ('+nf(e*cs*52,0)+' kWh)'+txt);}
fetch('pvpc.json',{cache:'no-store'}).then(r=>r.json()).then(j=>{const k=Object.keys(j.dias).sort(),d=new Date(),t=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'),H=j.dias[t]||j.dias[k[k.length-1]];if(!H||H.length<24)throw 0;HP=[];H.forEach(x=>{HP[x[0]]=x[1];});
document.getElementById('pn').innerHTML='Precio: tarifa regulada (PVPC) de Red Eléctrica hora a hora, con impuesto eléctrico e IVA. Si tienes una tarifa de precio fijo, escribe tu precio arriba y pulsa <a href="#" onclick="HP=null;calc();return false">usar mi precio fijo</a>.';calc();}).catch(()=>{document.getElementById('pn').textContent='Usamos el precio que escribas. Pon el de tu factura (término de energía con impuestos).';calc();});
calc();"""))

# --- Manta eléctrica, calientacamas, almohadilla y brasero: coste con el PVPC por horas frente a un radiador ---
S['tools'].insert(5, ("consumo-manta-electrica", "Consumo de la manta eléctrica", "Cuánto cuesta la manta, el calientacamas o el brasero frente a un radiador.", ""))
S['aff']["consumo-manta-electrica"] = amz("manta electrica sofa", "Mantas eléctricas") + amz("calientacamas electrico", "Calientacamas") + amz("brasero electrico mesa camilla", "Braseros eléctricos")
P.append(("consumo-manta-electrica", "¿Cuánto gasta una manta eléctrica? Coste por hora y al mes | GastoLuz",
"Calcula cuánto gasta tu manta eléctrica, calientacamas, almohadilla o brasero por hora, al día y al mes con el precio de la luz por horas de hoy, y cuánto ahorras frente a un radiador o calefactor.",
"""<p class="lead">Elige el aparato, cuántas horas lo usas y a qué hora lo enciendes. Calculamos lo que cuesta con el precio real de la luz de esas horas y cuánto ahorras frente a calentar la habitación con un radiador.</p>
<div class="card"><div class="row"><div><label for="ap">Aparato</label><select id="ap" onchange="pre()"><option value="100|60">Manta eléctrica de sofá (100 W)</option><option value="60|50">Calientacamas individual (60 W)</option><option value="120|50">Calientacamas de matrimonio (120 W)</option><option value="100|60">Almohadilla eléctrica (100 W)</option><option value="900|70">Brasero eléctrico de mesa camilla (900 W)</option></select></div>
<div><label for="w">Potencia (W)</label><input id="w" inputmode="decimal" value="100"></div>
<div><label for="f">Uso medio de la potencia (%)</label><input id="f" inputmode="decimal" value="60"></div>
<div><label for="hd">Horas al día</label><input id="hd" inputmode="decimal" value="3"></div>
<div><label for="ho">Hora a la que lo enciendes</label><select id="ho"></select></div>
<div><label for="dm">Días al mes</label><input id="dm" inputmode="numeric" value="30"></div>
<div><label for="rw">Radiador o calefactor para comparar (W)</label><input id="rw" inputmode="decimal" value="1500"></div>
<div><label for="p">Precio de la luz (€/kWh, si no usas el PVPC de hoy)</label><input id="p" inputmode="decimal" value="0,15"></div></div>
<p class="note" id="pn">Cargando el precio de la luz por horas de hoy…</p>
<button onclick="calc()">Calcular coste</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>Cuánto gasta cada aparato</h2><p>Las mantas y calientacamas tienen potencias muy bajas porque calientan tu cuerpo, no el aire de la habitación. Además, con el termostato no funcionan siempre al máximo: en el nivel medio, el consumo real suele quedarse en la mitad o algo más de la potencia de la etiqueta. Por eso ponemos un <b>uso medio</b> del 50-70 %.</p>
<table><tr><th>3 horas al día (0,15 €/kWh)</th><th>kWh al día</th><th>Al día</th><th>Al mes</th></tr>
<tr><td>Manta eléctrica 100 W al 60 %</td><td>0,18</td><td>0,03 €</td><td>0,81 €</td></tr>
<tr><td>Calientacamas 60 W al 50 % (1 h)</td><td>0,03</td><td>0,005 €</td><td>0,14 €</td></tr>
<tr><td>Brasero eléctrico 900 W al 70 %</td><td>1,89</td><td>0,28 €</td><td>8,51 €</td></tr>
<tr><td>Radiador eléctrico 1.500 W al 80 %</td><td>3,6</td><td>0,54 €</td><td>16,20 €</td></tr></table>
<p><b>Fórmula:</b> coste = potencia (W) × uso medio (%) × horas ÷ 1.000 × precio del kWh. Con la tarifa regulada (PVPC), el precio de las 20:00 puede triplicar el de la madrugada, así que la hora a la que la usas también cuenta.</p>
<h2>Manta y calefacción más baja: el mejor combinado</h2><p>No hace falta elegir entre una cosa y otra. Según el <a href="https://www.idae.es/" rel="noopener" target="_blank">IDAE</a>, cada grado de más en el termostato sube el consumo de calefacción alrededor de un 7 %. Si en el sofá te tapas con la manta y bajas la calefacción de 22 a 20 °C, ahorras en torno a un 14 % de lo que gastas en calentar la casa, mientras la manta cuesta menos de un euro al mes. Para la cama, el calientacamas funciona mejor encendido 15-30 minutos antes de acostarte y apagado al meterte.</p>
<h2>Seguridad con la manta eléctrica</h2><ul><li>No la dobles ni la uses arrugada o debajo del cuerpo si el fabricante no lo permite: el cable interior puede dañarse y sobrecalentarse.</li><li>Si la usas en la cama, elige una con <b>apagado automático</b> o desenchúfala antes de dormir.</li><li>No la uses con bebés, ni con personas que no puedan apagarla solas.</li><li>Revísala al empezar el invierno: si ves el cable dañado, quemaduras o zonas que calientan más, cámbiala.</li></ul>
<p>Compara con el coste del <a href="coste-calefaccion-electrica.html">radiador eléctrico</a>, de una <a href="estufa-butano-vs-electrica.html">estufa de butano o la bomba de calor</a>, o revisa el <a href="precio-luz-hoy.html">precio de la luz hoy por horas</a>.</p>""",
[("¿Cuánto gasta una manta eléctrica al mes?", "Una manta de 100 W usada 3 horas al día en nivel medio gasta unos 5,4 kWh al mes: menos de 1 € con la luz a 0,15 €/kWh. Un radiador de 1.500 W las mismas horas cuesta unos 16 €."),
 ("¿Qué gasta más, una manta eléctrica o un calefactor?", "El calefactor, de lejos. Un calefactor de 2.000 W gasta en una hora lo que una manta de 100 W en unas 20 horas o más. La manta calienta solo a quien la usa, no toda la habitación."),
 ("¿Cuánto gasta un brasero eléctrico?", "Uno de 900 W usado a un 70 % de su potencia gasta unos 0,63 kWh por hora: algo menos de 10 céntimos por hora con la luz a 0,15 €/kWh. Unos 8,50 € al mes con 3 horas al día.")],
"¿Cuánto gasta una manta eléctrica?",
"""let HP=null;const hs=document.getElementById('ho');for(let i=0;i<24;i++)hs.add(new Option(String(i).padStart(2,'0')+':00',i));hs.value=20;
function pre(){const t=document.getElementById('ap').value.split('|');document.getElementById('w').value=t[0];document.getElementById('f').value=t[1];calc();}
function pm(h0,du){let s=0,w=0;for(let t=0;t<du;t+=0.25){s+=HP[Math.floor(h0+t)%24];w++;}return s/w*1.0511*1.21;}
function calc(){const kw=v('w')/1000*v('f')/100,hd=Math.min(24,v('hd')),dm=v('dm'),h0=+hs.value,rk=v('rw')/1000*0.8;
if(kw<=0||hd<=0){show('r','Escribe la potencia y las horas de uso.');return;}
let pr=v('p'),tx='';if(HP){pr=pm(h0,hd);let bh=0,bp=1e9;for(let h=0;h<24;h++){const x=pm(h,hd);if(x<bp){bp=x;bh=h;}}tx='<br>Hoy, la franja más barata empieza a las <b>'+String(bh).padStart(2,'0')+':00</b> ('+nf(bp,3)+' €/kWh).';}
const e=kw*hd,c=e*pr,cr=rk*hd*pr,ct=x=>x<1?nf(x*100,1)+' céntimos':eur(x);
let h='Coste al mes:<b class="big">'+eur(c*dm)+'</b>Por hora: <b>'+ct(kw*pr)+'</b> · Al día: <b>'+ct(c)+'</b> · '+nf(e,2)+' kWh al día a '+nf(pr,3)+' €/kWh'+(HP?' (PVPC de hoy desde las '+String(h0).padStart(2,'0')+':00, con impuestos)':'');
h+='<table style="margin-top:10px;font-size:.9rem"><tr><th></th><th>Al día</th><th>Al mes</th><th>Invierno (5 meses)</th></tr><tr><td>Tu aparato</td><td>'+ct(c)+'</td><td><b>'+eur(c*dm)+'</b></td><td>'+eur(c*dm*5)+'</td></tr><tr><td>Radiador '+nf(v('rw'),0)+' W</td><td>'+ct(cr)+'</td><td>'+eur(cr*dm)+'</td><td>'+eur(cr*dm*5)+'</td></tr></table>';
if(cr>c)h+='Usando tu aparato en lugar del radiador ahorras <b>'+eur((cr-c)*dm)+' al mes</b> ('+nf((1-c/cr)*100,0)+' % menos).';
show('r',h+tx);}
fetch('pvpc.json',{cache:'no-store'}).then(r=>r.json()).then(j=>{const k=Object.keys(j.dias).sort(),d=new Date(),t=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'),H=j.dias[t]||j.dias[k[k.length-1]];if(!H||H.length<24)throw 0;HP=[];H.forEach(x=>{HP[x[0]]=x[1];});
document.getElementById('pn').innerHTML='Precio: tarifa regulada (PVPC) de Red Eléctrica hora a hora, con impuesto eléctrico e IVA. Si tienes una tarifa de precio fijo, escribe tu precio y pulsa <a href="#" onclick="HP=null;calc();return false">usar mi precio fijo</a>.';calc();}).catch(()=>{document.getElementById('pn').textContent='Usamos el precio que escribas. Pon el de tu factura (término de energía con impuestos).';calc();});
document.querySelectorAll('.card input,.card select').forEach(e=>e.addEventListener(e.tagName=='SELECT'||e.type=='checkbox'||e.type=='date'?'change':'input',()=>calc()));
calc();"""))

# --- Consumo del deshumidificador con PVPC por horas ---
S['tools'].insert(6, ("consumo-deshumidificador", "Consumo del deshumidificador", "Cuánto cuesta al día y al mes, y por litro de agua, con el precio de la luz de hoy.", ""))
S['aff']["consumo-deshumidificador"] = amz("deshumidificador compresor 20 litros", "Deshumidificadores de compresor") + amz("deshumidificador desecante", "Deshumidificadores desecantes") + amz("higrometro digital", "Higrómetros para medir la humedad")
P.append(("consumo-deshumidificador", "¿Cuánto gasta un deshumidificador? Coste al día y al mes | GastoLuz",
"Calcula cuánto gasta tu deshumidificador de compresor o desecante al día y al mes con el precio de la luz por horas de hoy, cuánto cuesta cada litro de agua y si sale más barato que la secadora.",
"""<p class="lead">Elige el tipo de deshumidificador, cuántas horas lo tienes encendido y a qué hora. Sabrás lo que cuesta con el precio real de la luz de esas horas y cuánto pagas por cada litro de agua que saca.</p>
<div class="card"><div class="row"><div><label for="ap">Tipo de deshumidificador</label><select id="ap"><option value="200|10|70">Compresor pequeño (200 W, 10 l/día)</option><option value="300|20|70" selected>Compresor mediano (300 W, 20 l/día)</option><option value="450|30|75">Compresor grande (450 W, 30 l/día)</option><option value="600|10|80">Desecante (600 W, 10 l/día)</option><option value="30|0.3|100">Peltier mini (30 W, 0,3 l/día)</option></select></div>
<div><label for="w">Potencia (W)</label><input id="w" inputmode="decimal" value="300"></div>
<div><label for="l">Capacidad de extracción (litros/día)</label><input id="l" inputmode="decimal" value="20"></div>
<div><label for="f">Tiempo que funciona el motor (%)</label><input id="f" inputmode="decimal" value="70"></div>
<div><label for="hd">Horas encendido al día</label><input id="hd" inputmode="decimal" value="8"></div>
<div><label for="ho">Hora a la que lo enciendes</label><select id="ho"></select></div>
<div><label for="dm">Días al mes</label><input id="dm" inputmode="numeric" value="30"></div>
<div><label for="p">Precio de la luz (€/kWh, si no usas el PVPC de hoy)</label><input id="p" inputmode="decimal" value="0,15"></div></div>
<p class="note" id="pn">Cargando el precio de la luz por horas de hoy…</p>
<div class="res" id="r" aria-live="polite"></div></div>
<h2>Cuánto gasta cada tipo</h2><p>Los deshumidificadores domésticos gastan poco comparados con un radiador: entre 200 y 600 W. Además, con el higrostato puesto (por ejemplo, en el 55 %), el motor se para cuando alcanza esa humedad, así que el consumo real queda por debajo de la potencia de la etiqueta. Por eso pedimos el <b>tiempo que funciona el motor</b>: un 60-80 % es lo habitual en una casa húmeda.</p>
<table><tr><th>8 horas al día (0,15 €/kWh)</th><th>kWh al día</th><th>Al día</th><th>Al mes</th></tr>
<tr><td>Compresor 200 W al 70 %</td><td>1,12</td><td>0,17 €</td><td>5,04 €</td></tr>
<tr><td>Compresor 300 W al 70 %</td><td>1,68</td><td>0,25 €</td><td>7,56 €</td></tr>
<tr><td>Desecante 600 W al 80 %</td><td>3,84</td><td>0,58 €</td><td>17,28 €</td></tr></table>
<p><b>Fórmula:</b> coste = potencia (W) × % de funcionamiento × horas ÷ 1.000 × precio del kWh. El coste por litro es ese importe dividido entre los litros que saca en esas horas.</p>
<h2>¿Compresor o desecante?</h2><p>La capacidad que anuncian los fabricantes de compresor (10, 20 o 30 litros al día) se mide a 30 °C y 80 % de humedad. En una casa en invierno, a 15-18 °C, sacan bastante menos agua, a veces la mitad. Por debajo de unos 15 °C (trasteros, segundas residencias, garajes), los <b>desecantes</b> rinden mejor y además sueltan aire templado, aunque gastan el doble. Para un piso con calefacción, uno de compresor de 12-20 litros suele ser lo más eficiente.</p>
<h2>¿Secar la ropa con deshumidificador o con secadora?</h2><p>Una lavadora de 7 kg centrifugada a 1.200 rpm deja en la ropa unos 3-4 litros de agua. Un deshumidificador de compresor en un cuarto cerrado la seca en unas horas gastando alrededor de 1 kWh, frente a los 2-4 kWh de una secadora de condensación. Tarda más, pero cuesta menos y evita las paredes empañadas y el moho de tender dentro de casa. Compara con el <a href="consumo-secadora.html">consumo de la secadora</a>.</p>
<p>La humedad cómoda en casa está entre el 40 y el 60 %. Por encima del 65-70 % aparecen condensaciones y moho, y la sensación de frío aumenta, así que bajar la humedad también ayuda a no subir tanto la <a href="coste-calefaccion-electrica.html">calefacción eléctrica</a>. Mira las <a href="precio-luz-hoy.html">horas más baratas de la luz hoy</a> para encenderlo.</p>""",
[("¿Cuánto gasta un deshumidificador al mes?", "Uno de compresor de 300 W encendido 8 horas al día, con el motor funcionando el 70 % del tiempo, gasta unos 50 kWh al mes: alrededor de 7,50 € con la luz a 0,15 €/kWh. Uno desecante de 600 W, más del doble."),
 ("¿Gasta mucha luz un deshumidificador?", "Poco comparado con la calefacción: un modelo de compresor gasta lo que una bombilla antigua de 200-300 W. Un radiador eléctrico de 1.500 W gasta cinco veces más en el mismo tiempo."),
 ("¿Es mejor dejar el deshumidificador encendido toda la noche?", "Si tiene higrostato, puedes dejarlo programado en el 50-55 %: se para solo al alcanzarlo. Con tarifa PVPC, la madrugada suele ser la franja más barata."),
 ("¿Qué consume más, un deshumidificador o una secadora?", "La secadora. Secar una lavadora en una secadora de condensación cuesta 2-4 kWh; con un deshumidificador de compresor en un cuarto cerrado, alrededor de 1 kWh, aunque tarda más.")],
"¿Cuánto gasta un deshumidificador?",
"""let HP=null;const hs=document.getElementById('ho');for(let i=0;i<24;i++)hs.add(new Option(String(i).padStart(2,'0')+':00',i));hs.value=22;
document.getElementById('ap').addEventListener('change',()=>{const t=document.getElementById('ap').value.split('|');document.getElementById('w').value=t[0];document.getElementById('l').value=t[1].replace('.',',');document.getElementById('f').value=t[2];calc();});
function pm(h0,du){let s=0,w=0;for(let t=0;t<du;t+=0.25){s+=HP[Math.floor(h0+t)%24];w++;}return s/w*1.0511*1.21;}
function calc(){const fr=Math.min(100,v('f'))/100,kw=v('w')/1000*fr,hd=Math.min(24,v('hd')),dm=v('dm'),h0=+hs.value,lt=v('l')/24*hd*fr;
if(kw<=0||hd<=0){show('r','Escribe la potencia y las horas de uso.');return;}
let pr=v('p'),tx='';if(HP){pr=pm(h0,hd);let bh=0,bp=1e9;for(let h=0;h<24;h++){const x=pm(h,hd);if(x<bp){bp=x;bh=h;}}tx='<br>Hoy, la franja de '+nf(hd,1)+' h más barata empieza a las <b>'+String(bh).padStart(2,'0')+':00</b> ('+nf(bp,3)+' €/kWh): al mes serían '+eur(kw*hd*bp*dm)+'.';}
const e=kw*hd,c=e*pr,ct=x=>x<1?nf(x*100,1)+' céntimos':eur(x);
let h='Coste al mes:<b class="big">'+eur(c*dm)+'</b>Al día: <b>'+ct(c)+'</b> · '+nf(e,2)+' kWh al día a '+nf(pr,3)+' €/kWh'+(HP?' (PVPC de hoy desde las '+String(h0).padStart(2,'0')+':00, con impuestos)':'');
if(lt>0)h+='<br>Saca hasta unos <b>'+nf(lt,1)+' litros al día</b> en condiciones de laboratorio: '+ct(c/lt)+' por litro. En una casa fría saca menos agua y cada litro sale más caro.';
h+='<br>En todo el invierno (5 meses): <b>'+eur(c*dm*5)+'</b>.';
show('r',h+tx);}
fetch('pvpc.json',{cache:'no-store'}).then(r=>r.json()).then(j=>{const k=Object.keys(j.dias).sort(),d=new Date(),t=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'),H=j.dias[t]||j.dias[k[k.length-1]];if(!H||H.length<24)throw 0;HP=[];H.forEach(x=>{HP[x[0]]=x[1];});
document.getElementById('pn').innerHTML='Precio: tarifa regulada (PVPC) de Red Eléctrica hora a hora, con impuesto eléctrico e IVA. Si tienes una tarifa de precio fijo, escribe tu precio y pulsa <a href="#" onclick="HP=null;calc();return false">usar mi precio fijo</a>.';calc();}).catch(()=>{document.getElementById('pn').textContent='Usamos el precio que escribas. Pon el de tu factura (término de energía con impuestos).';calc();});
document.querySelectorAll('.card input,.card select').forEach(e=>e.addEventListener(e.tagName=='SELECT'?'change':'input',()=>calc()));
calc();"""))

# --- Consumo del frigorífico: coste con la etiqueta energética y si compensa cambiarlo ---
S['tools'].insert(5, ("consumo-frigorifico", "Consumo del frigorífico", "Lo que cuesta tu nevera al año según su etiqueta energética y si compensa cambiarla por una nueva.", "Frigorífico"))
S['aff']["consumo-frigorifico"] = amz("frigorifico combi clase A", "Frigoríficos combi de clase A") + amz("termometro frigorifico", "Termómetros para nevera") + ENCH
P.append(("consumo-frigorifico", "¿Cuánto gasta un frigorífico? Consumo al año y al mes | GastoLuz",
"Calcula cuánto gasta tu frigorífico o congelador al día, al mes y al año con el kWh/año de su etiqueta energética y el precio de la luz de hoy, y en cuántos años amortizas uno nuevo.",
"""<p class="lead">Busca en la etiqueta energética de tu nevera el consumo en kWh al año (o en la ficha del modelo) y verás lo que te cuesta. Si estás pensando en cambiarla, compárala con la nueva y verás cuánto ahorras y en cuántos años se paga.</p>
<div class="card"><div class="row"><div><label for="ap">Tu frigorífico</label><select id="ap"><option value="">Escribo el dato de la etiqueta</option><option value="450">Combi antiguo, de hace 15-20 años (unos 450 kWh/año)</option><option value="300" selected>Combi de hace 10 años, clase A+ antigua (unos 300 kWh/año)</option><option value="230">Combi nuevo de clase E (unos 230 kWh/año)</option><option value="150">Combi nuevo de clase C (unos 150 kWh/año)</option><option value="400">Americano dos puertas (unos 400 kWh/año)</option><option value="200">Congelador vertical (unos 200 kWh/año)</option></select></div>
<div><label for="k">Consumo de la etiqueta (kWh/año)</label><input id="k" inputmode="decimal" value="300"></div>
<div><label for="n">Consumo del frigorífico nuevo (kWh/año, opcional)</label><input id="n" inputmode="decimal" value="150"></div>
<div><label for="pn2">Precio del frigorífico nuevo (€, opcional)</label><input id="pn2" inputmode="decimal" value="600"></div>
<div><label for="p">Precio de la luz (€/kWh con impuestos)</label><input id="p" inputmode="decimal" value="0,18"></div></div>
<p class="note" id="pnt">Pon el precio medio del kWh de tu factura, con impuestos.</p>
<div class="res" id="r" aria-live="polite"></div></div>
<h2>Cómo se calcula lo que gasta la nevera</h2><p>El frigorífico funciona las 24 horas, aunque el compresor se enciende y se apaga solo. Por eso lo más fiable no es multiplicar la potencia (W) por las horas, sino usar el <b>consumo anual de la etiqueta energética</b>, que ya tiene en cuenta esos ciclos. <b>Fórmula:</b> coste al año = kWh/año × precio del kWh con impuestos. Como funciona igual de día que de noche, el precio que cuenta es la <b>media de las 24 horas</b>: con tarifa PVPC puedes calcular con la media de hoy, aunque para un año entero es más fiable el precio medio de tu factura.</p>
<table><tr><th>Consumo de la etiqueta</th><th>Al mes</th><th>Al año (0,18 €/kWh)</th></tr>
<tr><td>150 kWh/año</td><td>2,25 €</td><td>27 €</td></tr>
<tr><td>230 kWh/año</td><td>3,45 €</td><td>41,40 €</td></tr>
<tr><td>300 kWh/año</td><td>4,50 €</td><td>54 €</td></tr>
<tr><td>450 kWh/año</td><td>6,75 €</td><td>81 €</td></tr></table>
<p><b>Ejemplo:</b> cambiar un combi de 300 kWh/año por uno de 150 kWh/año ahorra 150 kWh, unos 27 € al año a 0,18 €/kWh. Si el nuevo cuesta 600 €, el ahorro tardaría más de 20 años en pagarlo: solo compensa cambiar por ahorro cuando el viejo es muy antiguo o está estropeado. Si tienes que comprar uno de todas formas, la diferencia entre una clase alta y una baja sí se nota a lo largo de los 10-15 años que dura.</p>
<h2>¿No encuentras la etiqueta?</h2><p>Desde marzo de 2021 la etiqueta europea va de la A a la G (antes llegaba a A+++), así que un «A+» antiguo equivale hoy a una E o una F. Puedes buscar tu modelo en la base de datos europea <a href="https://eprel.ec.europa.eu/" rel="noopener" target="_blank">EPREL</a>, o medirlo tú: enchufa la nevera a un medidor de consumo 48 horas y multiplica los kWh por 182,5 para tener el dato anual.</p>
<h2>Cómo hacer que gaste menos</h2><ul><li>Pon el frigorífico a unos 4-5 °C y el congelador a -18 °C: cada grado más frío aumenta el consumo.</li><li>Déjale espacio detrás para que ventile y apártalo del horno y del sol.</li><li>Descongela cuando la escarcha pase de unos 3 mm y revisa que la goma de la puerta cierre bien.</li><li>No metas comida caliente y abre la puerta lo justo.</li></ul>
<p>Compara con otros aparatos en la <a href="consumo-electrodomesticos.html">calculadora de consumo de electrodomésticos</a>, revisa tu <a href="calcular-factura-luz.html">factura de la luz</a> o mira el <a href="precio-luz-hoy.html">precio de la luz hoy</a>.</p>""",
[("¿Cuánto gasta un frigorífico al mes?", "Un combi actual consume entre 150 y 250 kWh al año: de 2 a 4 € al mes con la luz a 0,18 €/kWh. Uno de hace 15-20 años puede gastar el doble o el triple."),
 ("¿Cuántos kWh gasta una nevera al día?", "Entre 0,4 y 1,2 kWh al día según su tamaño y antigüedad. Divide entre 365 el consumo anual de la etiqueta: 300 kWh/año son 0,82 kWh al día."),
 ("¿Compensa cambiar el frigorífico viejo por uno nuevo?", "Por ahorro de luz casi nunca, salvo que el viejo sea muy antiguo: pasar de 300 a 150 kWh/año ahorra unos 27 € al año. Si tienes que cambiarlo de todas formas, elegir una clase energética alta sí compensa a lo largo de su vida útil."),
 ("¿Qué gasta más, el frigorífico o el congelador?", "Un congelador vertical independiente gasta parecido a un combi, unos 170-250 kWh al año. Los americanos de dos puertas con dispensador de hielo son los que más gastan, a menudo más de 350 kWh al año.")],
"¿Cuánto gasta un frigorífico?",
"""let HM=null;
document.getElementById('ap').addEventListener('change',()=>{const x=document.getElementById('ap').value;if(x){document.getElementById('k').value=x;}calc();});
function calc(){const k=v('k'),n=v('n'),pn=v('pn2'),pr=HM||v('p');if(k<=0){show('r','Escribe el consumo anual de la etiqueta (kWh/año).');return;}
const y=k*pr,ct=x=>x<1?nf(x*100,1)+' céntimos':eur(x);
let h='Tu frigorífico te cuesta al año:<b class="big">'+eur(y)+'</b>Al mes: <b>'+eur(y/12)+'</b> · al día: '+ct(y/365)+' · '+nf(k/365,2)+' kWh al día a '+nf(pr,3)+' €/kWh'+(HM?' (media del PVPC de hoy con impuestos)':'');
h+='<br>En 10 años: <b>'+eur(y*10)+'</b>.';
if(n>0&&n<k){const s=(k-n)*pr;h+='<br>Con el nuevo ('+nf(n,0)+' kWh/año) pagarías '+eur(n*pr)+' al año: <b>ahorras '+eur(s)+' al año</b> ('+eur(s*10)+' en 10 años).';if(pn>0){const a=pn/s;h+=' El nuevo se pagaría solo con el ahorro en <b>'+(a>30?'más de 30 años':nf(a,1)+' años')+'</b>'+(a>12?': por ahorro no compensa; cámbialo cuando el viejo falle.':': compensa cambiarlo.');}}
else if(n>=k&&n>0)h+='<br>El frigorífico nuevo que has puesto gasta igual o más que el actual.';
show('r',h);}
fetch('pvpc.json',{cache:'no-store'}).then(r=>r.json()).then(j=>{const kk=Object.keys(j.dias).sort(),d=new Date(),t=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'),H=j.dias[t]||j.dias[kk[kk.length-1]];if(!H||H.length<24)throw 0;
const pm=H.reduce((s,x)=>s+x[1],0)/H.length*1.0511*1.21;window.PM=pm;
document.getElementById('pnt').innerHTML='Hoy, la media de las 24 horas de la tarifa regulada (PVPC) de Red Eléctrica es <b>'+nf(pm,3)+' €/kWh</b> con impuestos. Cambia mucho de un día a otro y entre invierno y verano, así que para el cálculo anual es mejor el precio medio de tu factura. <a href="#" onclick="HM=window.PM;calc();return false">Calcular con el PVPC de hoy</a> · <a href="#" onclick="HM=null;calc();return false">usar mi precio</a>';calc();}).catch(()=>{document.getElementById('pnt').textContent='Usamos el precio que escribas: pon el de tu factura con impuestos.';calc();});
document.querySelectorAll('.card input,.card select').forEach(e=>e.addEventListener(e.tagName=='SELECT'?'change':'input',()=>calc()));
calc();"""))

# --- Consumo de la placa de inducción y la vitrocerámica: coste con el PVPC de hoy y comparación ---
S['tools'].insert(6, ("consumo-induccion-vitroceramica", "Inducción o vitrocerámica: cuánto gasta", "Lo que cuesta cocinar al día y al mes con tu placa y cuánto ahorras con inducción.", "Placa"))
S['aff']["consumo-induccion-vitroceramica"] = amz("placa induccion 3 zonas", "Placas de inducción") + amz("bateria cocina induccion", "Baterías aptas para inducción") + amz("medidor consumo electrico enchufe", "Medidores de consumo")
P.append(("consumo-induccion-vitroceramica", "¿Cuánto gasta una placa de inducción o una vitrocerámica? | GastoLuz",
"Calcula cuánto gasta tu placa de inducción o vitrocerámica al día y al mes con el precio de la luz de hoy a la hora de comer y de cenar, y cuánto ahorras con inducción.",
"""<p class="lead">Dinos qué placa tienes y cuánto cocinas, y te calculamos lo que gasta al día y al mes (más abajo tienes el gasto de una comida de Navidad). También verás cuánto gastarías con el otro tipo de placa.</p>
<div class="card"><div class="row"><div><label for="ti">Tu placa</label><select id="ti"><option value="i">Inducción</option><option value="v">Vitrocerámica (radiante)</option></select></div>
<div><label for="kw">Potencia de la zona que más usas (kW)</label><input id="kw" inputmode="decimal" value="2"></div>
<div><label for="ni">Nivel medio de uso (% de la potencia)</label><input id="ni" inputmode="decimal" value="60"></div>
<div><label for="mi">Minutos de cocina al día (sumando zonas)</label><input id="mi" inputmode="decimal" value="45"></div>
<div><label for="dm">Días que cocinas al mes</label><input id="dm" inputmode="numeric" value="30"></div>
<div><label for="p">Precio de la luz (€/kWh con impuestos)</label><input id="p" inputmode="decimal" value="0,18"></div></div>
<p class="note" id="pnt">Pon el precio del kWh de tu factura, con impuestos.</p>
<div class="res" id="r" aria-live="polite"></div></div>
<h2>Cómo se calcula lo que gasta la placa</h2><p><b>Consumo (kWh) = potencia de la zona (kW) × nivel de uso × horas</b>, y el coste es ese consumo × precio del kWh. La potencia máxima de una zona va de 1,2 kW en las pequeñas a 3 kW o más en las grandes, pero casi nunca se cocina al máximo: al hervir se usa toda la potencia unos minutos y luego se baja. Por eso el nivel medio de uso suele estar entre el 50 y el 70 %.</p>
<p>La diferencia entre placas está en la <b>eficiencia</b>: la inducción calienta directamente el fondo de la olla y aprovecha aproximadamente el 85 % de la energía, mientras que la vitrocerámica radiante calienta primero el cristal y aprovecha en torno al 70-75 %. Para el mismo guiso, la vitrocerámica gasta alrededor de un 15-20 % más y tarda más en hervir.</p>
<table><tr><th>Uso diario (2 kW al 60 %)</th><th>Inducción al mes</th><th>Vitrocerámica al mes</th></tr>
<tr><td>30 min</td><td>18 kWh · 3,24 €</td><td>21,2 kWh · 3,82 €</td></tr>
<tr><td>45 min</td><td>27 kWh · 4,86 €</td><td>31,9 kWh · 5,74 €</td></tr>
<tr><td>90 min</td><td>54 kWh · 9,72 €</td><td>63,8 kWh · 11,47 €</td></tr></table>
<p class="note">Con la luz a 0,18 €/kWh y 30 días al mes; la vitrocerámica, estimada con un 85 % frente a un 72 % de eficiencia.</p>
<p><b>Ejemplo:</b> una comida de Navidad con un caldo de 2 horas a fuego medio (1,2 kW de media) y 40 minutos más de otras zonas a 1,5 kW gasta unos 3,4 kWh en inducción: algo más de 60 céntimos a 0,18 €/kWh. Cocinar es de lo que menos pesa en la factura; el horno, la calefacción eléctrica y el termo gastan mucho más.</p>
<h2>¿Compensa cambiar la vitrocerámica por inducción?</h2><p>Por ahorro de luz casi nunca: con un uso normal la diferencia es de 1 a 3 € al mes, así que una placa de inducción de 300-400 € tardaría muchos años en pagarse solo con lo que ahorra. Compensa cuando la vitro se estropea o si valoras cocinar más rápido, una limpieza más fácil y que la placa no quede ardiendo. Ten en cuenta que la inducción necesita menaje con fondo magnético (si un imán se pega al fondo, sirve).</p>
<h2>Trucos para gastar menos al cocinar</h2><ul><li>Usa una zona del tamaño de la olla y tápala: hierve antes y gasta menos.</li><li>En vitrocerámica, apaga 5 minutos antes de terminar: el calor residual acaba la cocción.</li><li>La olla exprés reduce el tiempo de legumbres y guisos a menos de la mitad.</li><li>Si tienes tarifa PVPC, la cena suele caer en horas caras; mira el <a href="precio-luz-hoy.html">precio de la luz por horas</a> para lo que puedas adelantar.</li></ul>
<p>Compara con el <a href="consumo-freidora-aire.html">consumo de la freidora de aire y el horno</a>, revisa qué <a href="potencia-contratada.html">potencia necesitas contratar</a> si usas varias zonas a la vez o mira el <a href="consumo-electrodomesticos.html">consumo de todos tus electrodomésticos</a>.</p>""",
[("¿Cuánto gasta una placa de inducción al mes?", "Con unos 45 minutos de cocina al día, entre 25 y 30 kWh al mes: unos 5 € con la luz a 0,18 €/kWh. Una familia que cocina mucho puede llegar a 10 € al mes."),
 ("¿Qué gasta más, la inducción o la vitrocerámica?", "La vitrocerámica: aprovecha en torno al 70-75 % de la energía frente a aproximadamente el 85 % de la inducción, así que para cocinar lo mismo gasta alrededor de un 15-20 % más y tarda más."),
 ("¿Cuántos kW tiene una placa de inducción?", "Cada zona tiene entre 1,2 y 3,7 kW, y la placa completa suele sumar 7 kW o más. Las placas limitan la potencia total, pero si usas varias zonas a la vez junto con el horno puede saltar el automático con 3,45 kW contratados."),
 ("¿Cuánto cuesta cocinar una hora con inducción?", "Una zona de 2 kW al 60 % consume 1,2 kWh en una hora: unos 22 céntimos con la luz a 0,18 €/kWh. A máxima potencia serían 2 kWh, unos 36 céntimos.")],
"¿Cuánto gasta una placa de inducción o una vitrocerámica?",
"""let HM=null;const EF={i:0.85,v:0.72};
function calc(){const t=document.getElementById('ti').value,o=t=='i'?'v':'i',kw=v('kw'),ni=v('ni')/100,mi=v('mi'),dm=v('dm'),pr=HM||v('p');
if(kw<=0||mi<=0){show('r','Escribe la potencia de la zona y los minutos de cocina.');return;}
const kd=kw*ni*mi/60,cd=kd*pr,km=kd*dm,cm=km*pr,ko=km*EF[t]/EF[o],co=ko*pr,N={i:'inducción',v:'vitrocerámica'};
const ct=x=>x<1?nf(x*100,1)+' céntimos':eur(x);
let h='Tu placa de '+N[t]+' gasta al mes:<b class="big">'+eur(cm)+'</b>'+nf(km,1)+' kWh al mes · al día: '+nf(kd,2)+' kWh, '+ct(cd)+' · al año: <b>'+eur(cm*12)+'</b>';
h+='<br>Precio usado: '+nf(pr,3)+' €/kWh'+(HM?' (PVPC de hoy con impuestos)':'')+'.';
h+='<br>Con '+N[o]+' gastarías unos '+eur(co)+' al mes: '+(t=='v'?'<b>ahorrarías '+eur(cm-co)+' al mes</b> ('+eur((cm-co)*12)+' al año) con inducción.':'la inducción te ahorra <b>'+eur(co-cm)+' al mes</b> frente a la vitrocerámica.');
show('r',h);}
fetch('pvpc.json',{cache:'no-store'}).then(r=>r.json()).then(j=>{const kk=Object.keys(j.dias).sort(),d=new Date(),t=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'),H=j.dias[t]||j.dias[kk[kk.length-1]];if(!H||H.length<24)throw 0;
const P={};H.forEach(x=>{P[x[0]]=x[1]*1.0511*1.21;});const pc=(P[13]+P[14])/2,pz=(P[20]+P[21])/2;window.PM=(pc+pz)/2;
document.getElementById('pnt').innerHTML='Tarifa regulada (PVPC) de Red Eléctrica hoy, con impuestos: a la hora de comer (13-15 h) <b>'+nf(pc,3)+' €/kWh</b> y a la hora de cenar (20-22 h) <b>'+nf(pz,3)+' €/kWh</b>. <a href="#" onclick="HM=window.PM;calc();return false">Calcular con el PVPC de hoy</a> · <a href="#" onclick="HM=null;calc();return false">usar mi precio</a>';calc();}).catch(()=>{document.getElementById('pnt').textContent='Usamos el precio que escribas: pon el de tu factura con impuestos.';calc();});
document.querySelectorAll('.card input,.card select').forEach(e=>e.addEventListener(e.tagName=='SELECT'?'change':'input',()=>calc()));
calc();"""))

# --- Portada: accesos a lo más buscado en temporada (Navidad e invierno) ---
S['home_intro'] += '<nav class="share" aria-label="Lo más buscado estos días"><span>Lo más buscado estos días:</span><a href="precio-luz-hoy.html">Precio de la luz hoy</a><a href="calefaccion-mas-barata.html">Calefacción más barata</a><a href="consumo-luces-navidad.html">Luces de Navidad</a><a href="coste-calefaccion-electrica.html">Radiador eléctrico</a><a href="consumo-calefaccion-gas.html">Calefacción de gas</a><a href="estufa-butano-vs-electrica.html">Butano o eléctrica</a></nav>'

# --- Cuánto consume un horno eléctrico (con el PVPC de la hora a la que lo enciendes) ---
S['tools'].insert(4, ("consumo-horno-electrico", "Cuánto consume un horno eléctrico", "kWh y euros de cada horneado según potencia, temperatura y la hora del PVPC: del asado de Navidad a una pizza.", "Horno"))
S['aff']["consumo-horno-electrico"] = amz("termometro horno cocina", "Termómetros para horno y asados") + amz("enchufe medidor consumo", "Enchufes medidores de consumo") + amz("freidora de aire grande", "Freidoras de aire grandes")
P.append(("consumo-horno-electrico", "Cuánto consume un horno eléctrico: kWh y coste con la luz de hoy | GastoLuz",
"Calcula cuánto gasta tu horno eléctrico en cada receta según potencia, temperatura y minutos, con el precio PVPC de la hora a la que cocinas. Del asado de Navidad a una pizza.",
"""<p class="lead">Elige la receta o pon la potencia de tu horno, la temperatura y el tiempo. Te mostramos los kWh que gasta y cuánto cuesta con el precio de la luz de hoy a la hora a la que vas a cocinar.</p>
<div class="card"><label for="re">Receta (opcional)</label><select id="re"><option value="">Personalizada</option><option value="150,180,1">Cordero o cochinillo asado (2 h 30 min a 180 °C)</option><option value="180,170,1">Pavo relleno de 5 kg (3 h a 170 °C)</option><option value="40,200,1">Besugo o dorada al horno (40 min a 200 °C)</option><option value="60,200,1">Pollo asado (1 h a 200 °C)</option><option value="15,230,1">Pizza (15 min a 230 °C)</option><option value="12,180,1">Galletas o polvorones (12 min a 180 °C)</option><option value="45,180,1">Bizcocho o roscón (45 min a 180 °C)</option></select>
<div class="row"><div><label for="w">Potencia del horno (W)</label><input id="w" inputmode="numeric" value="2500"></div>
<div><label for="t">Temperatura (°C)</label><select id="t"><option>150</option><option>160</option><option>170</option><option selected>180</option><option>200</option><option>220</option><option>230</option><option>250</option></select></div>
<div><label for="mi">Minutos de horneado</label><input id="mi" inputmode="numeric" value="60"></div>
<div><label for="h">Hora a la que lo enciendes</label><select id="h"></select></div>
<div><label for="pc">Precio del kWh (€, si no usas el PVPC)</label><input id="pc" inputmode="decimal" value="0,15"></div>
<div><label for="ve">Veces al mes</label><input id="ve" inputmode="numeric" value="4"></div></div>
<label class="chk"><input type="checkbox" id="pr" checked><span>Precalentar (10 minutos a plena potencia)</span></label>
<label class="chk"><input type="checkbox" id="ai"><span>Con ventilador (aire forzado): permite bajar unos 20 °C</span></label>
<button onclick="calc()">Calcular consumo</button><div class="res" id="r" aria-live="polite"></div></div>
<p class="note" id="pn">Cargando el precio de la luz de hoy por horas…</p>
<h2>Cuánto gasta un horno eléctrico por hora</h2><p>Un horno doméstico tiene entre 2.000 y 3.500 W, pero solo va a plena potencia mientras se calienta. Después el termostato enciende y apaga las resistencias para mantener la temperatura, y cuanto más alta es, más tiempo están encendidas. Por eso calculamos: <b>consumo = potencia × minutos de precalentado + potencia × minutos de horneado × % del tiempo con las resistencias encendidas</b>. Ese porcentaje va del 45 % a 150 °C al 70 % a 250 °C, que es lo que suele medirse con un enchufe medidor en un horno moderno con buen aislamiento. Con ventilador, el aire caliente se reparte mejor y la misma receta se hace con unos 20 °C menos, por lo que gasta algo menos.</p>
<table><tr><th>Receta (horno de 2.500 W, con precalentado)</th><th>Consumo</th><th>A 0,15 €/kWh</th></tr>
<tr><td>Pizza, 15 min a 230 °C</td><td>0,80 kWh</td><td>0,12 €</td></tr>
<tr><td>Pollo asado, 1 h a 200 °C</td><td>1,79 kWh</td><td>0,27 €</td></tr>
<tr><td>Cordero asado, 2 h 30 min a 180 °C</td><td>3,54 kWh</td><td>0,53 €</td></tr>
<tr><td>Pavo de 5 kg, 3 h a 170 °C</td><td>4,02 kWh</td><td>0,60 €</td></tr></table>
<p><b>Ejemplo:</b> el cordero de Nochebuena en un horno de 2.500 W: 10 minutos de precalentado son 0,42 kWh, y 150 minutos a 180 °C, con las resistencias encendidas la mitad del tiempo, otros 3,13 kWh. En total, 3,54 kWh. Con el PVPC, no es lo mismo meterlo a las 14:00 que a las 20:00: la diferencia entre la hora más barata y la más cara del día puede duplicar el coste. Mira el <a href="precio-luz-hoy.html">precio de la luz de hoy por horas</a> para elegir.</p>
<h2>Cómo gastar menos con el horno</h2><ul><li><b>No abras la puerta</b> para mirar: cada vez se escapa una parte del calor y el horno tiene que recuperarlo.</li><li><b>Precalienta solo lo necesario</b>: para asados largos y guisos no hace falta, y apaga 5-10 minutos antes del final, el calor residual termina el plato.</li><li><b>Aprovecha cada encendido</b>: hornea varias bandejas a la vez con ventilador.</li><li>Para raciones pequeñas, la <a href="consumo-freidora-aire.html">freidora de aire gasta bastante menos que el horno</a>, y para cocinar en la placa compara <a href="consumo-induccion-vitroceramica.html">inducción y vitrocerámica</a>.</li></ul>
<p>¿Quieres ver cuánto supone el horno en tu factura junto al resto de aparatos? Súmalos en la calculadora de <a href="consumo-electrodomesticos.html">consumo de electrodomésticos</a>.</p>""",
[("¿Cuánto consume un horno eléctrico en una hora?", "Un horno de 2.500 W a 180-200 °C gasta entre 1,25 y 1,4 kWh en una hora de horneado, más unos 0,4 kWh si precalientas 10 minutos. A 0,15 €/kWh son unos 20 céntimos por hora, más 6 céntimos del precalentado."),
 ("¿Cuánto cuesta hacer un asado de Navidad en el horno?", "Un cordero o un pavo de 2 h 30 min a 3 h en un horno de 2.500 W gasta entre 3,5 y 4 kWh: unos 0,55-0,60 € a 0,15 €/kWh, y algo más si coincide con las horas caras del PVPC por la tarde-noche."),
 ("¿Gasta más el horno que la vitrocerámica?", "Para el mismo plato, normalmente sí: el horno tiene que calentar todo su interior. Para asados grandes no hay alternativa, pero para raciones pequeñas una freidora de aire o el microondas gastan mucho menos."),
 ("¿El horno con ventilador gasta más?", "El ventilador consume muy poco (unos 20-40 W). Como reparte mejor el calor, permite cocinar a unos 20 °C menos y a veces en menos tiempo, así que en conjunto suele gastar menos que el calor convencional.")],
"¿Cuánto consume un horno eléctrico?",
"""let HP=null;const DU={150:.45,160:.47,170:.48,180:.5,200:.55,220:.6,230:.62,250:.7};
const hs=document.getElementById('h');for(let i=0;i<24;i++)hs.add(new Option(String(i).padStart(2,'0')+':00',i));hs.value=14;
document.getElementById('re').addEventListener('change',e=>{const x=e.target.value;if(!x)return;const [m,t,p]=x.split(',');document.getElementById('mi').value=m;document.getElementById('t').value=t;document.getElementById('pr').checked=p=='1';calc();});
function pr(h0,min){let s=0,r=min,t=0;while(r>0){const f=Math.min(60,r);s+=HP[(h0+t)%24]*f;r-=f;t++;}return s/min*1.0511*1.21;}
function calc(){const w=v('w')/1000,mi=v('mi'),T=+document.getElementById('t').value,ai=document.getElementById('ai').checked,pq=document.getElementById('pr').checked;
if(w<=0||mi<=0){show('r','Escribe la potencia y los minutos.');return;}
let Te=T;if(ai){const ks=Object.keys(DU).map(Number);Te=ks.reduce((a,b)=>Math.abs(b-(T-20))<Math.abs(a-(T-20))?b:a,ks[0]);}
const du=DU[Te]||.5,k0=pq?w*10/60:0,k1=w*mi/60*du,k=k0+k1,h0=+hs.value,tot=mi+(pq?10:0);
let p=v('pc'),tx='';if(HP){p=pr(h0,tot);let b=[0,1e9],c=[0,0];for(let i=0;i<24;i++){const q=pr(i,tot);if(q<b[1])b=[i,q];if(q>c[1])c=[i,q];}
tx='<br>Con el PVPC de hoy (impuestos incluidos): a las '+String(h0).padStart(2,'0')+':00, '+nf(p,3)+' €/kWh. Lo más barato, empezando a las <b>'+String(b[0]).padStart(2,'0')+':00</b>: '+eur(k*b[1])+'; lo más caro, a las '+String(c[0]).padStart(2,'0')+':00: '+eur(k*c[1])+'.';}
show('r','Este horneado gasta:<b class="big">'+nf(k,2)+' kWh · '+eur(k*p)+'</b>'+(pq?'Precalentado: '+nf(k0,2)+' kWh · ':'')+'Horneado: '+nf(k1,2)+' kWh (resistencias encendidas el '+Math.round(du*100)+' % del tiempo'+(ai?', con ventilador como a '+Te+' °C':'')+').'+tx+'<br>Al mes ('+nf(v('ve'),0)+' veces): <b>'+eur(k*p*v('ve'))+'</b> · Al año: '+eur(k*p*v('ve')*12));}
document.querySelectorAll('.card input,.card select').forEach(e=>{if(e.id!='re')e.addEventListener(e.tagName=='SELECT'||e.type=='checkbox'?'change':'input',()=>calc());});
fetch('pvpc.json',{cache:'no-store'}).then(r=>r.json()).then(j=>{const kk=Object.keys(j.dias).sort(),d=new Date(),t=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'),H=j.dias[t]||j.dias[kk[kk.length-1]];if(!H||H.length<24)throw 0;HP=[];H.forEach(x=>{HP[x[0]]=x[1];});
document.getElementById('pn').innerHTML='Precio: tarifa regulada (PVPC) de Red Eléctrica hora a hora'+(j.dias[t]?' de hoy':' del último día disponible')+', con impuesto eléctrico e IVA. Si tienes otra tarifa, escribe tu precio y pulsa <a href="#" onclick="HP=null;calc();return false">usar mi precio</a>.';calc();}).catch(()=>{document.getElementById('pn').textContent='Usamos el precio que escribas: pon el de tu factura (término de energía con impuestos).';calc();});
calc();"""))

# --- PVPC o tarifa fija: qué sale más barato con tu reparto de consumo y el PVPC por horas de Red Eléctrica ---
S['tools'].insert(2, ("pvpc-o-tarifa-fija", "¿PVPC o tarifa fija?", "Compara la tarifa regulada con tu oferta de precio fijo usando tu consumo por tramos y el PVPC de Red Eléctrica.", "PVPC o fija"))
S['aff']["pvpc-o-tarifa-fija"] = CNMC + ENCH + amz("enchufe inteligente programable", "Enchufes programables")
P.append(("pvpc-o-tarifa-fija", "¿PVPC o tarifa fija? Calculadora para saber qué te sale más barato | GastoLuz",
"Calcula si te conviene más la tarifa regulada PVPC o una tarifa de precio fijo del mercado libre con tu consumo por tramos (punta, llano y valle) y los precios del PVPC de Red Eléctrica.",
"""<p class="lead">Pon lo que consumes al mes y cómo se reparte entre punta, llano y valle (viene en tu factura), y el precio de la tarifa fija que te ofrecen. Comparamos el término de energía con los precios del PVPC publicados por Red Eléctrica y calculamos qué precio fijo tendría que tener la oferta para compensarte.</p>
<div class="card"><div class="row"><div><label for="e">Consumo al mes (kWh)</label><input id="e" inputmode="decimal" value="250"></div>
<div><label for="mo">Tu oferta de tarifa fija</label><select id="mo"><option value="1">Un precio único por kWh</option><option value="3">Tres precios (punta, llano y valle)</option></select></div>
<div><label for="cp">Consumo en punta (%)</label><input id="cp" inputmode="decimal" value="30"></div>
<div><label for="cl">Consumo en llano (%)</label><input id="cl" inputmode="decimal" value="30"></div>
<div><label for="f1">Precio fijo (€/kWh) <span id="f1l">único o punta</span></label><input id="f1" inputmode="decimal" value="0,13"></div>
<div class="tr3"><label for="f2">Precio fijo llano (€/kWh)</label><input id="f2" inputmode="decimal" value="0,13"></div>
<div class="tr3"><label for="f3">Precio fijo valle (€/kWh)</label><input id="f3" inputmode="decimal" value="0,13"></div></div>
<details><summary>Precios del PVPC usados (puedes cambiarlos)</summary><div class="row"><div><label for="pp">PVPC punta (€/kWh)</label><input id="pp" inputmode="decimal" value="0,30"></div>
<div><label for="pl">PVPC llano (€/kWh)</label><input id="pl" inputmode="decimal" value="0,22"></div><div><label for="pv">PVPC valle (€/kWh)</label><input id="pv" inputmode="decimal" value="0,18"></div></div></details>
<button onclick="calc()">Comparar</button><div class="res" id="r" aria-live="polite"></div></div>
<p class="note" id="pn">Precios del PVPC orientativos hasta que carguen los de Red Eléctrica.</p>
<h2>Cómo hacemos la comparación</h2><p>Coste de la energía = kWh en punta × precio punta + kWh en llano × precio llano + kWh en valle × precio valle. Para el PVPC usamos la media de las horas de cada tramo según el <b>precio por horas publicado por Red Eléctrica</b> (término de energía con peajes y cargos, sin impuestos), el mismo dato del <a href="precio-luz-hoy.html">precio de la luz hoy</a>. Para la oferta fija, el precio de tu contrato o de la oferta, también sin impuestos. La diferencia final la mostramos con el impuesto eléctrico (5,11 %) y el IVA (21 %) aplicados, porque así es como la pagarías.</p>
<p>Los tramos de la tarifa 2.0TD en días laborables son: <b>punta</b> de 10 a 14 h y de 18 a 22 h, <b>llano</b> de 8 a 10 h, de 14 a 18 h y de 22 a 24 h, y <b>valle</b> de 0 a 8 h. Sábados, domingos y festivos nacionales son valle todo el día, y por eso en la mayoría de los hogares el valle se lleva el 40 % o más del consumo. En tu factura (o en el área de clientes de tu distribuidora) aparece cuántos kWh gastaste en cada tramo.</p>
<p><b>Ejemplo:</b> 250 kWh al mes repartidos 30 % punta, 30 % llano y 40 % valle con el PVPC a 0,30, 0,22 y 0,18 €/kWh cuestan 57,00 € de energía (precio medio de 0,228 €/kWh). Una oferta fija de 0,13 €/kWh costaría 32,50 €: con impuestos, unos 31 € menos al mes. Pero si al mes siguiente el PVPC baja a una media de 0,12 €/kWh, la fija pasaría a ser más cara. Por eso conviene mirar varios días o el precio medio de tus últimas facturas.</p>
<h2>¿Qué conviene más?</h2><ul><li><b>El PVPC</b> suele salir mejor en los meses de mucho viento, sol y agua (primavera), y si puedes llevar lavadora, lavavajillas, termo o coche eléctrico a las horas baratas.</li><li><b>Una tarifa fija</b> te da tranquilidad: pagas lo mismo a cualquier hora y en cualquier mes. Compensa si su precio queda por debajo del precio medio que pagarías con el PVPC según tu forma de consumir.</li><li>Compara también el <b>término de potencia</b>: en las ofertas del mercado libre puede ser más caro que el regulado. Calcula su peso con la <a href="calcular-factura-luz.html">calculadora de la factura</a> y la <a href="potencia-contratada.html">potencia que necesitas</a>.</li><li>Para el <b>bono social</b> hay que estar en el PVPC con una comercializadora de referencia.</li></ul>
<p>Antes de firmar, revisa si hay permanencia o servicios añadidos, y compara ofertas reales en el <a href="https://comparador.cnmc.gob.es/" rel="noopener" target="_blank">comparador oficial de la CNMC</a>.</p>""",
[("¿Qué es mejor, PVPC o mercado libre?", "Depende de los precios de cada momento y de cómo consumes. El PVPC sigue el mercado mayorista hora a hora y suele ser más barato en primavera y para quien concentra el consumo en horas valle; una tarifa fija compensa cuando su precio por kWh queda por debajo del precio medio del PVPC ponderado con tu consumo."),
 ("¿Cómo sé cuánto consumo en punta, llano y valle?", "En la factura de la luz aparece el consumo de cada periodo (P1 punta, P2 llano, P3 valle). También puedes verlo hora a hora en la web de tu distribuidora con el número de CUPS."),
 ("¿Puedo volver al PVPC si me paso a una tarifa fija?", "Sí. Puedes cambiar de comercializadora cuando quieras; si el contrato del mercado libre tiene permanencia, comprueba antes si hay penalización. Para el PVPC tienes que contratar con una comercializadora de referencia."),
 ("¿Los precios del PVPC incluyen impuestos?", "No. El precio por horas de Red Eléctrica incluye la energía, los peajes y los cargos, pero no el impuesto eléctrico ni el IVA. Los precios de las ofertas fijas suelen anunciarse también sin impuestos, así que se pueden comparar directamente.")],
"¿PVPC o tarifa fija? Qué te sale más barato",
"""function per(h,we){if(we||h<8)return 2;if((h>=10&&h<14)||(h>=18&&h<22))return 0;return 1;}
function modo(){const t=document.getElementById('mo').value==='3';document.querySelectorAll('.tr3').forEach(x=>x.style.display=t?'':'none');document.getElementById('f1l').textContent=t?'punta':'único';}
function calc(){modo();const e=v('e'),cp=Math.min(100,v('cp')),cl=Math.min(100-cp,v('cl')),cv=100-cp-cl,t3=document.getElementById('mo').value==='3';
const kw=[e*cp/100,e*cl/100,e*cv/100],P=[v('pp'),v('pl'),v('pv')],F=t3?[v('f1'),v('f2'),v('f3')]:[v('f1'),v('f1'),v('f1')];
const cP=kw[0]*P[0]+kw[1]*P[1]+kw[2]*P[2],cF=kw[0]*F[0]+kw[1]*F[1]+kw[2]*F[2],tx=1.0511269632*1.21,d=(cP-cF)*tx,pm=e>0?cP/e:0;
let h=(d>0.005?'Te sale más barata la <b>tarifa fija</b>':d<-0.005?'Te sale más barato el <b>PVPC</b>':'Te cuestan prácticamente lo mismo')+':<b class="big">'+eur(Math.abs(d))+' al mes</b>';
h+='Diferencia con impuestos · unos '+eur(Math.abs(d)*12)+' al año si los precios se mantuvieran.<br>Energía al mes sin impuestos: PVPC <b>'+eur(cP)+'</b> · tarifa fija <b>'+eur(cF)+'</b>.';
h+='<br>Tu precio medio con el PVPC: <b>'+pm.toFixed(3).replace('.',',')+' €/kWh</b>. Una tarifa de precio único te compensa si cuesta menos que eso. Reparto: '+nf(cp,0)+' % punta, '+nf(cl,0)+' % llano, '+nf(cv,0)+' % valle.';
show('r',h);}
document.querySelectorAll('.card input,.card select').forEach(x=>x.addEventListener(x.tagName=='SELECT'?'change':'input',()=>calc()));
modo();calc();
fetch('pvpc.json',{cache:'no-store'}).then(r=>r.json()).then(j=>{const ks=Object.keys(j.dias).sort();let use=ks.filter(k=>{const g=new Date(k+'T12:00:00').getDay();return g>0&&g<6;});if(!use.length)use=ks;
const s=[0,0,0],n=[0,0,0];use.forEach(k=>(j.dias[k]||[]).forEach(x=>{const p=per(x[0],false);s[p]+=x[1];n[p]++;}));if(!n[0]||!n[1]||!n[2])return;
['pp','pl','pv'].forEach((id,i)=>document.getElementById(id).value=(s[i]/n[i]).toFixed(3).replace('.',','));
const f=k=>new Date(k+'T12:00:00').toLocaleDateString('es-ES',{day:'numeric',month:'long'});
document.getElementById('pn').innerHTML='PVPC: media de cada tramo en '+(use.length>1?'los días laborables '+use.map(f).join(' y '):'el '+f(use[0]))+' según Red Eléctrica (sin impuestos). El PVPC cambia cada día: si quieres comparar con un mes entero, pon el precio medio que aparece en tu última factura. <a href="precio-luz-hoy.html">Ver precio por horas</a>.';calc();}).catch(()=>{});"""))
for _k, _t in enumerate(P):
    if _t[0] in ("precio-luz-hoy", "calcular-factura-luz", "potencia-contratada"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿Dudas entre la tarifa regulada y una oferta de precio fijo? Compáralas con tu consumo en la calculadora <a href="pvpc-o-tarifa-fija.html">PVPC o tarifa fija</a>.</p>'
        P[_k] = tuple(_l)

# --- Mejora (27/11/2026): calculadora de vatios a kWh con días de uso, coste al mes, precio del PVPC de hoy, tabla y ejemplos ---
for _k, _t in enumerate(P):
    if _t[0] == "calculadora-kwh":
        _l = list(_t)
        _l[1] = "Pasar vatios a kWh y euros: calculadora de consumo eléctrico | GastoLuz"
        _l[2] = "Convierte vatios (W) a kWh y a euros: cuánto consume y cuánto cuesta cualquier aparato por hora, al día y al mes con el precio de la luz de hoy. Fórmula, tabla y ejemplos."
        _l[3] = """<p class="lead">Pon la potencia del aparato (viene en su etiqueta, en vatios) y cuánto tiempo lo usas: verás los kWh que consume y lo que cuesta por hora, al día, al mes y al año.</p>
<div class="card"><div class="row"><div><label for="w">Potencia (W)</label><input id="w" inputmode="decimal" value="1000"></div>
<div><label for="h">Horas de uso al día</label><input id="h" inputmode="decimal" value="1"></div>
<div><label for="mi">Minutos extra al día</label><input id="mi" inputmode="numeric" value="0"></div>
<div><label for="dm">Días de uso al mes</label><input id="dm" inputmode="numeric" value="30"></div></div>
<label for="p">Precio kWh (€)</label><input id="p" inputmode="decimal" value="0,15"><button onclick="calc()">Convertir</button><div class="res" id="r" aria-live="polite"></div></div>
<p class="note" id="pn">El precio por defecto es orientativo; si tienes tarifa fija, pon el de tu contrato.</p>
<h2>Fórmula: de vatios a kWh</h2><p><b>kWh = vatios × horas ÷ 1.000</b>. Y para pasarlo a dinero: <b>euros = kWh × precio del kWh</b>. Un secador de 2.000 W usado 15 minutos (0,25 h) consume 2.000 × 0,25 ÷ 1.000 = <b>0,5 kWh</b>; a 0,15 €/kWh son 7,5 céntimos. Si lo usas todos los días, son 15 kWh y 2,25 € al mes.</p>
<h2>W, kW y kWh: la diferencia</h2><p>El <b>vatio (W)</b> mide potencia: lo que «pide» un aparato en un momento. El <b>kilovatio (kW)</b> son 1.000 vatios. El <b>kilovatio hora (kWh)</b> mide energía: lo que consume un aparato de 1 kW funcionando durante una hora. En la factura pagas la <b>potencia contratada en kW</b> (lo que puedes encender a la vez) y la <b>energía en kWh</b> (lo que has gastado). Una bombilla de 10 W necesita 100 horas para gastar 1 kWh; un horno de 2.000 W lo gasta en media hora.</p>
<table><tr><th>Aparato</th><th>Potencia típica</th><th>kWh por hora</th><th>€ por hora a 0,15 €/kWh</th></tr>
<tr><td>Bombilla LED</td><td>9 W</td><td>0,009</td><td>0,001 €</td></tr><tr><td>Televisor</td><td>100 W</td><td>0,1</td><td>0,015 €</td></tr><tr><td>Ordenador de sobremesa</td><td>200 W</td><td>0,2</td><td>0,03 €</td></tr>
<tr><td>Microondas</td><td>1.000 W</td><td>1</td><td>0,15 €</td></tr><tr><td>Radiador eléctrico</td><td>1.500 W</td><td>1,5</td><td>0,23 €</td></tr><tr><td>Horno</td><td>2.000 W</td><td>2</td><td>0,30 €</td></tr><tr><td>Secadora</td><td>2.500 W</td><td>2,5</td><td>0,38 €</td></tr></table>
<p class="note">Los aparatos con termostato (horno, radiador, nevera, termo) no están a plena potencia todo el rato: su consumo real es menor que potencia × horas. Para ellos tenemos calculadoras específicas.</p>
<p>Calcula con más detalle los que más gastan: <a href="coste-calefaccion-electrica.html">radiadores</a>, <a href="consumo-horno-electrico.html">horno</a>, <a href="consumo-secadora.html">secadora</a>, <a href="consumo-frigorifico.html">frigorífico</a> o <a href="consumo-electrodomesticos.html">cualquier electrodoméstico</a>, y mira a qué horas sale más barata la luz en el <a href="precio-luz-hoy.html">precio de la luz hoy</a>.</p>"""
        _l[4] = [("¿Cuántos kWh son 1.000 W?", "1.000 W durante 1 hora son 1 kWh. Durante media hora, 0,5 kWh, y durante 3 horas, 3 kWh."),
                 ("¿Cuánto cuesta un kWh?", "Depende de tu tarifa y de la hora. Con la tarifa regulada (PVPC) cambia cada hora: la calculadora carga la media de hoy de Red Eléctrica. Con tarifa fija, mira el término de energía de tu factura."),
                 ("¿Cuánto cuesta tener encendido un aparato de 2.000 W una hora?", "Consume 2 kWh: a 0,15 €/kWh son 30 céntimos por hora, sin contar impuestos. Si tiene termostato (como un horno o un radiador), el gasto real suele ser menor."),
                 ("¿Cómo paso de kWh a vatios?", "Divide los kWh entre las horas de uso y multiplica por 1.000. Si un aparato gastó 3 kWh en 2 horas, su potencia media fue de 1.500 W.")]
        _l[6] = """function calc(){const t=v('h')+v('mi')/60,k=v('w')*t/1000,p=v('p'),dm=Math.min(31,v('dm'));
show('r','Consumo al día:<b class="big">'+nf(k,3)+' kWh · '+eur(k*p)+'</b>Por hora: '+nf(v('w')/1000,3)+' kWh ('+eur(v('w')/1000*p)+') · Al mes ('+nf(dm,0)+' días): <b>'+nf(k*dm,1)+' kWh, '+eur(k*dm*p)+'</b> · Al año: '+eur(k*dm*12*p));}
document.querySelectorAll('.card input').forEach(x=>x.addEventListener('input',()=>calc()));calc();
fetch('pvpc.json',{cache:'no-store'}).then(r=>r.json()).then(j=>{const k=Object.keys(j.dias).sort(),d=new Date(),t=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'),H=j.dias[t]||j.dias[k[k.length-1]];if(!H||!H.length)return;const av=H.reduce((s,x)=>s+x[1],0)/H.length;document.getElementById('p').value=av.toFixed(3).replace('.',',');document.getElementById('pn').innerHTML='Precio: media del PVPC de '+(j.dias[t]?'hoy':'último día disponible')+' según Red Eléctrica ('+av.toFixed(3).replace('.',',')+' €/kWh, sin impuestos). Si tienes tarifa fija, pon el precio del kWh de tu contrato. <a href="precio-luz-hoy.html">Ver horas más baratas</a>.';calc();}).catch(()=>{});"""
        P[_k] = tuple(_l)
S['aff']["calculadora-kwh"] = ENCH + amz("enchufe inteligente medidor consumo wifi", "Enchufes inteligentes con medidor")

# --- Nueva (27/11/2026, 13:23): consumo de la lavadora por programa, con agua y el PVPC por horas de pvpc.json ---
S['tools'].insert(5, ("consumo-lavadora", "Consumo de la lavadora", "Cuánto cuesta cada lavado en luz y agua según el programa y la hora a la que la pones.", "Lavadora"))
S['aff']["consumo-lavadora"] = amz("lavadora 9 kg clase A", "Lavadoras de clase A") + amz("enchufe inteligente programable", "Enchufes programables") + ENCH
P.append(("consumo-lavadora", "¿Cuánto gasta una lavadora? Coste por lavado según programa y hora | GastoLuz",
"Calcula cuánto cuesta poner la lavadora en luz y agua: programa eco, 30, 40, 60 o 90 °C y rápido, al mes y al año, con el precio de la luz por horas de hoy para saber a qué hora ponerla.",
"""<p class="lead">Elige el programa, cuántas lavadoras pones a la semana y a qué hora. Verás lo que cuesta cada lavado en luz y agua y, con el precio de la luz por horas de hoy, a qué hora te sale más barato.</p>
<div class="card"><div class="row"><div><label for="pg">Programa (lavadora de 8-9 kg)</label><select id="pg"><option value="0.6|3.5">Eco 40-60</option><option value="0.5|1.5">30 °C / sintéticos</option><option value="1.0|2.5" selected>Algodón 40 °C</option><option value="1.4|2.5">Algodón 60 °C</option><option value="2.2|2.5">Algodón 90 °C</option><option value="0.2|0.5">Rápido 15-30 min en frío</option></select></div>
<div><label for="kw">Consumo por lavado (kWh)</label><input id="kw" inputmode="decimal" value="1"></div>
<div><label for="du">Duración (horas)</label><input id="du" inputmode="decimal" value="2,5"></div>
<div><label for="ls">Lavados por semana</label><input id="ls" inputmode="decimal" value="4"></div>
<div><label for="ho">Hora a la que la pones</label><select id="ho"></select></div>
<div><label for="ag">Agua por lavado (litros)</label><input id="ag" inputmode="decimal" value="50"></div>
<div><label for="pa">Precio del agua (€/m³)</label><input id="pa" inputmode="decimal" value="2"></div>
<div><label for="p">Precio de la luz (€/kWh con impuestos, si no usas el PVPC de hoy)</label><input id="p" inputmode="decimal" value="0,18"></div></div>
<p class="note" id="pn">Cargando el precio de la luz por horas de hoy…</p>
<button onclick="calc()">Calcular coste</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>Cuánto gasta la lavadora en cada programa</h2><p>Casi toda la electricidad de un lavado (alrededor del 80-90 %) se va en <b>calentar el agua</b>; el motor del tambor y el centrifugado gastan poco. Por eso la temperatura es lo que más cambia la factura: un lavado a 60 °C gasta más o menos el doble que a 30 °C y uno en frío, una mínima parte.</p>
<table><tr><th>Programa (8-9 kg)</th><th>kWh por lavado</th><th>€ por lavado*</th><th>Al año (4 por semana)*</th></tr>
<tr><td>Rápido en frío</td><td>0,2</td><td>0,04 €</td><td>7 €</td></tr><tr><td>30 °C</td><td>0,5</td><td>0,09 €</td><td>19 €</td></tr><tr><td>Eco 40-60</td><td>0,6</td><td>0,11 €</td><td>22 €</td></tr>
<tr><td>Algodón 40 °C</td><td>1,0</td><td>0,18 €</td><td>37 €</td></tr><tr><td>Algodón 60 °C</td><td>1,4</td><td>0,25 €</td><td>52 €</td></tr><tr><td>Algodón 90 °C</td><td>2,2</td><td>0,40 €</td><td>82 €</td></tr></table>
<p class="note">* Solo luz, a 0,18 €/kWh con impuestos. Valores típicos de una lavadora moderna; el agua suma unos 10 céntimos por lavado (50 litros a 2 €/m³). El dato de tu aparato está en la etiqueta energética: el consumo que indica (kWh por cada 100 ciclos) es el del programa <b>Eco 40-60</b>, así que divide entre 100.</p>
<h2>¿Por qué el programa eco gasta menos si tarda más?</h2><p>El <b>Eco 40-60</b> lava ropa de algodón que normalmente lavarías a 40 o 60 °C, pero calienta el agua a menos temperatura y lo compensa con más tiempo de remojo y movimiento. Tarda tres horas o más, pero gasta bastante menos que un programa de algodón a 40 °C. Es el programa con el que se mide la etiqueta energética.</p>
<p><b>Fórmula:</b> coste del lavado = kWh del programa × precio de la luz durante las horas que funciona + litros de agua ÷ 1.000 × precio del m³. Con PVPC, como la lavadora calienta el agua al principio del ciclo, contamos el 60 % del consumo en la primera media hora y el resto repartido en lo que queda.</p>
<p><b>Ejemplo:</b> 4 lavados a la semana en algodón a 40 °C (1 kWh) puestos a las 20:00 con el kWh a 0,28 € cuestan 0,28 € de luz y 0,10 € de agua: 0,38 € por lavado y unos 79 € al año. Cambiando al programa eco y poniéndola a las 14:00 con el kWh a 0,14 €, el lavado baja a 0,18 € y el año a unos 38 €.</p>
<h2>Trucos para gastar menos</h2><ul><li>Lava a <b>30 °C o en frío</b> la ropa del día a día: con los detergentes actuales queda limpia. Reserva 60 °C para toallas, sábanas o ropa de bebé.</li><li>Llénala: media carga gasta casi lo mismo que una completa.</li><li>Si tienes PVPC, prográmala para las <a href="precio-luz-hoy.html">horas más baratas</a>: de madrugada, el fin de semana o, muchos días, a mediodía.</li><li>Centrifuga bien si después usas <a href="consumo-secadora.html">secadora</a>: cada minuto de centrifugado ahorra varios de secado.</li></ul>
<p>Compara con el resto de la casa en el <a href="consumo-electrodomesticos.html">consumo de electrodomésticos</a> o mira cuánto cuesta el agua caliente de la <a href="coste-ducha-termo.html">ducha con termo</a>.</p>""",
[("¿Cuánto gasta una lavadora por lavado?", "Entre 0,5 y 1,4 kWh en los programas de 30 a 60 °C de una lavadora moderna de 8-9 kg: entre 9 y 25 céntimos de luz a 0,18 €/kWh, más unos 10 céntimos de agua. Un programa a 90 °C puede gastar más de 2 kWh."),
 ("¿Qué programa de lavadora gasta menos luz?", "Los programas en frío y a 20-30 °C son los que menos gastan. Entre los programas para algodón, el Eco 40-60 gasta mucho menos que el de algodón a 40 °C aunque dure más, porque calienta el agua a menos temperatura."),
 ("¿A qué hora es más barato poner la lavadora?", "Con la tarifa regulada (PVPC), en las horas valle de madrugada (de 0 a 8 h), los fines de semana y muchos días a mediodía. Las horas más caras suelen ser de 19 a 22 h. Con tarifa de precio fijo da igual la hora."),
 ("¿Cuánto gasta una lavadora al mes?", "Con 4 lavados a la semana a 40 °C, unos 17 kWh al mes: unos 3 € de luz a 0,18 €/kWh, más unos 1,70 € de agua. Con el programa eco o a 30 °C, la luz baja a la mitad.")],
"¿Cuánto gasta una lavadora?",
"""let HP=null;const hs=document.getElementById('ho');for(let i=0;i<24;i++)hs.add(new Option(String(i).padStart(2,'0')+':00',i));hs.value=20;
function prog(){const t=document.getElementById('pg').value.split('|');document.getElementById('kw').value=t[0].replace('.',',');document.getElementById('du').value=t[1].replace('.',',');calc();}
document.getElementById('pg').addEventListener('change',prog);
function pm(h0,du){const ph=t=>HP[Math.floor(h0+t)%24];let a=(ph(0)+ph(0.25))/2,s=0,w=0;for(let t=0.5;t<du;t+=0.25){s+=ph(t);w++;}const b=w?s/w:a;return (du<=0.5?a:0.6*a+0.4*b)*1.0511269632*1.21;}
function calc(){const e=v('kw'),du=Math.max(0.25,v('du')),ls=v('ls'),h0=+hs.value,ca=v('ag')/1000*v('pa');
if(e<=0){show('r','Escribe el consumo por lavado.');return;}
let pr=v('p'),txt='';if(HP){pr=pm(h0,du);let bh=0,bp=1e9,wh=0,wp=0;for(let h=0;h<24;h++){const x=pm(h,du);if(x<bp){bp=x;bh=h;}if(x>wp){wp=x;wh=h;}}
txt='<br>Hoy, la hora más barata para ponerla es a las <b>'+String(bh).padStart(2,'0')+':00</b> ('+eur(e*bp)+' de luz) y la más cara a las '+String(wh).padStart(2,'0')+':00 ('+eur(e*wp)+').';}
const cl=e*pr,c=cl+ca;show('r','Coste por lavado:<b class="big">'+eur(c)+'</b>Luz: '+eur(cl)+' ('+nf(e,2)+' kWh a '+nf(pr,3)+' €/kWh'+(HP?', PVPC de hoy desde las '+String(h0).padStart(2,'0')+':00 con impuestos':'')+') · Agua: '+eur(ca)+'<br>Al mes: <b>'+eur(c*ls*52/12)+'</b> · Al año: <b>'+eur(c*ls*52)+'</b> ('+nf(e*ls*52,0)+' kWh y '+nf(v('ag')*ls*52/1000,1)+' m³ de agua)'+txt);}
document.querySelectorAll('.card input,#ho').forEach(x=>x.addEventListener(x.tagName=='SELECT'?'change':'input',()=>calc()));
fetch('pvpc.json',{cache:'no-store'}).then(r=>r.json()).then(j=>{const k=Object.keys(j.dias).sort(),d=new Date(),t=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'),H=j.dias[t]||j.dias[k[k.length-1]];if(!H||H.length<24)throw 0;HP=[];H.forEach(x=>{HP[x[0]]=x[1];});
document.getElementById('pn').innerHTML='Precio: tarifa regulada (PVPC) de Red Eléctrica hora a hora'+(j.dias[t]?' de hoy':' del último día disponible')+', con impuesto eléctrico e IVA. Si tienes una tarifa de precio fijo, escribe tu precio arriba y pulsa <a href="#" onclick="HP=null;calc();return false">usar mi precio fijo</a>.';calc();}).catch(()=>{document.getElementById('pn').textContent='Usamos el precio que escribas: pon el de tu factura (término de energía con impuestos).';calc();});
calc();"""))
for _k, _t in enumerate(P):
    if _t[0] in ("consumo-secadora", "consumo-electrodomesticos", "coste-ducha-termo"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿Y la lavadora? Mira <a href="consumo-lavadora.html">cuánto cuesta cada lavado</a> según el programa (eco, 30, 40 o 60 °C) y la hora a la que la pones.</p>'
        P[_k] = tuple(_l)

# --- Mejora (27/11/2026, 13:23): placas solares con zona, orientación, tabla por tamaño, compensación de excedentes y más FAQ ---
for _k, _t in enumerate(P):
    if _t[0] == "calculadora-placas-solares":
        _l = list(_t)
        _l[1] = "Calculadora de placas solares: cuántas necesito, ahorro y amortización | GastoLuz"
        _l[2] = "Calcula cuántas placas solares necesitas para tu casa según tu consumo y tu zona de España, cuánto ahorrarás al año con autoconsumo y compensación de excedentes y en cuántos años se amortiza."
        _l[3] = """<p class="lead">Pon tu consumo anual (viene en tus facturas), tu zona y cómo está orientado el tejado. Te mostramos cuántas placas necesitas, cuánto producen, cuánto ahorras al año y en cuántos años recuperas la inversión.</p>
<div class="card"><div class="row"><div><label for="c">Consumo anual (kWh)</label><input id="c" inputmode="numeric" value="4000"></div>
<div><label for="zo">Zona</label><select id="zo"><option value="1175">Cornisa cantábrica y Galicia</option><option value="1425">Cataluña, Aragón, Navarra, La Rioja y Castilla y León</option><option value="1550" selected>Madrid, Castilla-La Mancha, C. Valenciana y Baleares</option><option value="1650">Andalucía, Murcia y Extremadura</option><option value="1725">Canarias</option></select></div>
<div><label for="or">Orientación del tejado</label><select id="or"><option value="1">Sur</option><option value="0.95">Sureste o suroeste</option><option value="0.85">Este u oeste</option><option value="0.88">Cubierta plana con soportes</option></select></div>
<div><label for="kp">Potencia instalada (kWp)</label><input id="kp" inputmode="decimal" value="3"></div>
<div><label for="hs">Producción por kWp (kWh/año)</label><input id="hs" inputmode="numeric" value="1550"></div><div><label for="au">Autoconsumo directo (%)</label><input id="au" inputmode="decimal" value="40"></div>
<div><label for="p">Precio kWh que pagas (€, con impuestos)</label><input id="p" inputmode="decimal" value="0,18"></div><div><label for="ex">Compensación excedentes (€/kWh)</label><input id="ex" inputmode="decimal" value="0,06"></div>
<div><label for="ci">Coste instalación (€/kWp, con IVA)</label><input id="ci" inputmode="decimal" value="1300"></div><div><label for="wp">Potencia por placa (W)</label><input id="wp" inputmode="numeric" value="450"></div></div>
<button onclick="calc()">Calcular</button><div class="res" id="r" aria-live="polite"></div></div>
<p class="note">Producción orientativa con orientación sur e inclinación óptima. Para el dato exacto de tu tejado, usa la herramienta oficial <a href="https://re.jrc.ec.europa.eu/pvg_tools/es/" rel="noopener" target="_blank">PVGIS de la Comisión Europea</a> y escribe aquí su producción por kWp.</p>
<h2>Cuántas placas solares necesito</h2><p>Divide tu consumo anual entre lo que produce cada kWp en tu zona y tendrás la potencia que cubre tu consumo en el balance del año. Con 4.000 kWh al año en Madrid (unos 1.550 kWh por kWp), salen 2,6 kWp: <b>6 placas de 450 W</b>. Pero no conviene pasarse: lo que no consumes en el momento se vierte a la red y se paga mucho más barato de lo que cuesta comprarlo.</p>
<table><tr><th>Consumo anual</th><th>Potencia orientativa</th><th>Placas de 450 W</th><th>Inversión aprox.</th></tr>
<tr><td>2.500 kWh (piso pequeño)</td><td>1,8 kWp</td><td>4</td><td>2.300 €</td></tr><tr><td>4.000 kWh (vivienda media)</td><td>2,7 kWp</td><td>6</td><td>3.500 €</td></tr>
<tr><td>6.000 kWh (con aire o bomba de calor)</td><td>4 kWp</td><td>9</td><td>5.200 €</td></tr><tr><td>9.000 kWh (con coche eléctrico)</td><td>6 kWp</td><td>14</td><td>7.800 €</td></tr></table>
<p class="note">Zona centro, orientación sur y 1.300 €/kWp con IVA. Las instalaciones pequeñas suelen costar más por kWp.</p>
<h2>Cómo calculamos el ahorro</h2><p>De lo que producen las placas, una parte la usas en el momento (<b>autoconsumo directo</b>) y te ahorras el precio completo del kWh con impuestos. El resto son <b>excedentes</b>: con la compensación simplificada, tu comercializadora te los descuenta a un precio mucho menor (en torno a 0,04-0,08 €/kWh) y nunca por encima de lo que pagas de energía en el mes. Sin baterías, una vivienda que trabaja fuera de casa aprovecha al momento un 30-40 % de la producción; si teletrabajas o pones lavadora, lavavajillas y termo en horas de sol, puedes llegar al 50-60 %.</p>
<p><b>Ejemplo:</b> 3 kWp en Madrid producen unos 4.650 kWh al año. Con un 40 % de autoconsumo usas 1.860 kWh (ahorras 335 € a 0,18 €/kWh) y viertes 2.790 kWh, compensados a 0,06 € (167 €): unos <b>500 € al año</b>. La instalación de 3.900 € se amortiza en unos 8 años, y las placas duran 25-30.</p>
<h2>Antes de instalar</h2><ul><li>Pide <b>al menos tres presupuestos</b> que incluyan legalización, inversor y la gestión de la compensación de excedentes.</li><li>Pregunta en tu ayuntamiento por bonificaciones del <b>IBI</b> y del <b>ICIO</b> para autoconsumo: en muchos municipios son importantes.</li><li>Revisa tu <a href="potencia-contratada.html">potencia contratada</a>: las placas no la reducen, porque por la noche sigues tirando de la red.</li><li>Lleva el consumo a las horas de sol: mira cuánto gastan la <a href="consumo-lavadora.html">lavadora</a>, la <a href="consumo-secadora.html">secadora</a> o el <a href="coste-cargar-coche-electrico.html">coche eléctrico</a>, y calcula tu <a href="calcular-factura-luz.html">factura de la luz</a>.</li></ul>"""
        _l[4] = [("¿Cuántas placas solares necesito para una casa?", "Para un consumo típico de 3.000-4.500 kWh al año suelen bastar entre 5 y 8 placas de 400-450 W (2-3,5 kWp), según la zona y la orientación. En el norte hacen falta más placas que en el sur para producir lo mismo."),
                 ("¿En cuántos años se amortizan las placas solares?", "En una vivienda con buen autoconsumo suele estar entre 6 y 10 años, y menos si tu ayuntamiento bonifica el IBI. Las placas duran más de 25 años; el inversor suele cambiarse una vez en ese tiempo."),
                 ("¿Cuánto produce una placa solar de 450 W al año?", "Entre unos 530 kWh en el Cantábrico y unos 780 kWh en Canarias, con orientación sur. En la zona centro, alrededor de 700 kWh al año."),
                 ("¿Merece la pena poner batería?", "Con la compensación de excedentes, la batería suele tardar más en amortizarse que las placas, porque cuesta varios miles de euros y solo aprovecha lo que te sobra de día. Compensa más si tu consumo es sobre todo de noche y los excedentes se pagan muy baratos.")]
        _l[6] = """function calc(){const kp=v('kp'),pr=kp*v('hs')*(+document.getElementById('or').value),c=v('c'),au=Math.min(pr*v('au')/100,c),exd=pr-au,ah=au*v('p')+Math.min(exd*v('ex'),(c-au)*v('p')),inv=kp*v('ci'),need=c/(v('hs')*(+document.getElementById('or').value)||1);
show('r','Ahorro estimado al año:<b class="big">'+eur(ah)+'</b>Producción: '+nf(pr,0)+' kWh/año · Placas: <b>'+Math.ceil(kp*1000/v('wp'))+'</b> de '+nf(v('wp'),0)+' W · Inversión: '+eur(inv)+'<br>Amortización: <b>'+(ah>0?nf(inv/ah,1)+' años':'—')+'</b> · Cubre el '+nf(Math.min(100,pr/c*100),0)+' % de tu consumo anual<br>Autoconsumo: '+nf(au,0)+' kWh ('+eur(au*v('p'))+') · Excedentes: '+nf(exd,0)+' kWh ('+eur(ah-au*v('p'))+')<br>Para cubrir todo tu consumo en el año harían falta unos <b>'+nf(need,1)+' kWp</b> ('+Math.ceil(need*1000/v('wp'))+' placas).');}
document.getElementById('zo').addEventListener('change',()=>{document.getElementById('hs').value=document.getElementById('zo').value;calc();});
document.querySelectorAll('.card input,.card select').forEach(x=>x.addEventListener(x.tagName=='SELECT'?'change':'input',()=>calc()));calc();"""
        P[_k] = tuple(_l)

# --- Nueva (27/11/2026, 21:23): consumo de consolas y PC gaming (PS5, Xbox, Switch, PC) con pantalla, reposo y el PVPC por horas de pvpc.json ---
S['tools'].insert(6, ("consumo-consola-ordenador", "Consumo de la PS5, Xbox o PC gaming", "Cuánto cuesta jugar cada hora y al mes, con la tele y el modo reposo.", "Consolas y PC"))
S['aff']["consumo-consola-ordenador"] = ENCH + amz("regleta con interruptor individual", "Regletas con interruptor") + amz("enchufe inteligente programable", "Enchufes programables")
P.append(("consumo-consola-ordenador", "¿Cuánto gasta una PS5, una Xbox o un PC gaming? Consumo y coste al mes | GastoLuz",
"Calcula cuánto consume tu consola o tu PC gaming y cuánto cuesta jugar: por hora, al mes y al año, con la tele o el monitor, el modo reposo y el precio de la luz por horas de hoy. PS5, PS5 Pro, Xbox Series X y S, Switch y PC.",
"""<p class="lead">Elige tu consola u ordenador, cuántas horas juegas y a qué hora. Calculamos lo que cuesta cada hora de juego, al mes y al año, sumando la tele o el monitor y lo que gasta en reposo, con el precio de la luz por horas de hoy.</p>
<div class="card"><div class="row"><div><label for="ap">Aparato</label><select id="ap"><option value="200|2|100" selected>PS5 o PS5 Slim (unos 200 W jugando)</option><option value="230|2|100">PS5 Pro (unos 230 W)</option><option value="170|1|100">Xbox Series X (unos 170 W)</option><option value="80|1|100">Xbox Series S (unos 80 W)</option><option value="15|1|100">Nintendo Switch en la base (unos 15 W)</option><option value="350|3|30">PC gaming de gama media (unos 350 W)</option><option value="550|3|30">PC gaming de gama alta (unos 550 W)</option><option value="150|1|0">Portátil gaming (unos 150 W)</option></select></div>
<div><label for="w">Consumo jugando (W)</label><input id="w" inputmode="decimal" value="200"></div>
<div><label for="tv">Tele o monitor (W, 0 si no usas)</label><input id="tv" inputmode="decimal" value="100"></div>
<div><label for="rp">Consumo en reposo (W)</label><input id="rp" inputmode="decimal" value="2"></div>
<div><label for="h">Horas de juego al día</label><input id="h" inputmode="decimal" value="3"></div>
<div><label for="ds">Días de juego a la semana</label><input id="ds" inputmode="decimal" value="7"></div>
<div><label for="ho">Hora a la que empiezas a jugar</label><select id="ho"></select></div>
<div><label for="p">Precio de la luz (€/kWh con impuestos, si no usas el PVPC de hoy)</label><input id="p" inputmode="decimal" value="0,18"></div></div>
<p class="note" id="pn">Cargando el precio de la luz por horas de hoy…</p>
<button onclick="calc()">Calcular coste</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>Cuánto consume cada consola y ordenador</h2><p>Una consola no gasta siempre lo mismo: en los menús o viendo una serie gasta mucho menos que en un juego exigente. Los valores de la tabla son consumos típicos <b>jugando</b>, medidos en el enchufe; el de tu equipo puede variar un 10-20 % según el juego. En un PC lo que más pesa es la tarjeta gráfica.</p>
<table><tr><th>Aparato (jugando)</th><th>Por hora*</th><th>Al mes (3 h al día)*</th></tr>
<tr><td>Nintendo Switch en la base, 15 W</td><td>0,003 €</td><td>0,25 €</td></tr><tr><td>Xbox Series S, 80 W</td><td>0,014 €</td><td>1,31 €</td></tr>
<tr><td>Xbox Series X, 170 W</td><td>0,031 €</td><td>2,79 €</td></tr><tr><td>PS5 / PS5 Slim, 200 W</td><td>0,036 €</td><td>3,28 €</td></tr><tr><td>PS5 Pro, 230 W</td><td>0,041 €</td><td>3,78 €</td></tr>
<tr><td>PC gaming gama media, 350 W</td><td>0,063 €</td><td>5,75 €</td></tr><tr><td>PC gaming gama alta, 550 W</td><td>0,099 €</td><td>9,03 €</td></tr><tr><td>Televisor de 55" LED, 100 W</td><td>0,018 €</td><td>1,64 €</td></tr></table>
<p class="note">* Solo el aparato, sin la pantalla, a 0,18 €/kWh con impuestos. Suma la tele o el monitor: la calculadora lo hace por ti.</p>
<p><b>Fórmula:</b> kWh = vatios × horas ÷ 1.000. <b>Ejemplo:</b> una PS5 (200 W) con una tele de 100 W, 3 horas al día, gasta 0,9 kWh diarios: unos 16 céntimos al día a 0,18 €/kWh y unos <b>5 € al mes</b>. Si juegas de 20:00 a 23:00 con el PVPC, puedes pagar bastante más que jugando por la tarde un fin de semana, porque esas horas suelen ser de las más caras.</p>
<h2>El modo reposo</h2><p>En reposo las consolas actuales gastan poco, unos 1-3 W, pero si las dejas con descargas automáticas o cargando mandos por USB, o con el arranque rápido activado, pueden gastar bastante más. Con 2 W las 21 horas que no juegas son unos 15 kWh al año, menos de 3 €. Si la apagas del todo con una regleta, recuerda que no se actualizará sola por la noche.</p>
<h2>Trucos para que jugar salga más barato</h2><ul><li>Activa el modo de ahorro de energía de la consola y el apagado automático de la tele.</li><li>Baja el brillo de la pantalla: en la tele es lo que más cambia el consumo.</li><li>En el PC, limita los FPS a la frecuencia de tu monitor: la gráfica trabaja menos y gasta menos.</li><li>Si tienes PVPC, juega en las horas baratas cuando puedas: mira el <a href="precio-luz-hoy.html">precio de la luz hoy por horas</a>.</li></ul>
<p>Compara con el resto de la casa en el <a href="consumo-electrodomesticos.html">consumo de electrodomésticos</a>, pasa cualquier potencia a euros con la <a href="calculadora-kwh.html">calculadora de vatios a kWh</a> o, si este año decoras, calcula las <a href="consumo-luces-navidad.html">luces de Navidad</a>.</p>""",
[("¿Cuánto gasta una PS5 al mes?", "Jugando 3 horas al día, una PS5 de unos 200 W gasta unos 18 kWh al mes: unos 3,30 € a 0,18 €/kWh. Con la tele de 100 W, unos 5 € al mes. En reposo añade menos de 0,25 € al mes."),
 ("¿Qué gasta más, una consola o un PC gaming?", "El PC gaming. Uno de gama media gasta unos 350 W jugando y uno de gama alta, 500-600 W, frente a los 170-230 W de una PS5 o una Xbox Series X. Una Switch gasta muy poco: unos 15 W en la base."),
 ("¿Cuánto cuesta una hora de jugar a la PS5?", "Unos 3,6 céntimos solo la consola a 0,18 €/kWh, y unos 5,4 céntimos con una tele de 100 W. Con el PVPC depende de la hora: en las horas punta puede costar el doble que en las baratas."),
 ("¿Gasta mucho dejar la consola en reposo?", "Poco: 1-3 W en las consolas actuales, menos de 3 € al año. Gasta más si se queda descargando juegos, cargando mandos por USB o con el encendido rápido activado.")],
"¿Cuánto gasta una PS5, una Xbox o un PC gaming?",
"""let HP=null;const hs=document.getElementById('ho');for(let i=0;i<24;i++)hs.add(new Option(String(i).padStart(2,'0')+':00',i));hs.value=18;
const TX=1.0511269632*1.21;
function pre(){const t=document.getElementById('ap').value.split('|');document.getElementById('w').value=t[0];document.getElementById('rp').value=t[1];document.getElementById('tv').value=t[2];calc();}
document.getElementById('ap').addEventListener('change',pre);
function pw(h0,du){let s=0,n=0;for(let t=0;t<du;t+=0.25){s+=HP[Math.floor(h0+t)%24];n++;}return (n?s/n:HP[h0%24])*TX;}
function calc(){const w=v('w')+v('tv'),rp=v('rp'),h=Math.min(24,Math.max(0,v('h'))),ds=Math.min(7,Math.max(0,v('ds'))),h0=+hs.value;
if(w<=0||h<=0){show('r','Escribe el consumo y las horas de juego.');return;}
let pj=v('p'),pd=v('p'),tx='';if(HP){pj=pw(h0,h);pd=HP.reduce((a,b)=>a+b,0)/24*TX;let bh=0,bp=1e9;for(let x=0;x<24;x++){const y=pw(x,h);if(y<bp){bp=y;bh=x;}}
tx='<br>Hoy, empezar a las <b>'+String(bh).padStart(2,'0')+':00</b> sería lo más barato: '+eur(w*h/1000*bp)+' por sesión.';}
const kj=w*h/1000,kr=rp*(24-h)/1000,dj=ds/7,cd=kj*pj*dj+kr*pd,mes=cd*30.4;
show('r','Coste al mes:<b class="big">'+eur(mes)+'</b>Por hora de juego: <b>'+eur(w/1000*pj)+'</b> ('+nf(w,0)+' W con la pantalla, a '+nf(pj,3)+' €/kWh'+(HP?', PVPC de hoy desde las '+String(h0).padStart(2,'0')+':00 con impuestos':'')+')<br>Por sesión de '+nf(h,1)+' h: '+eur(kj*pj)+' · Al año: <b>'+eur(cd*365)+'</b> ('+nf((kj*dj+kr)*365,0)+' kWh)<br>Del total, el reposo supone '+eur(kr*pd*30.4)+' al mes'+tx);}
document.querySelectorAll('.card input,#ho').forEach(x=>x.addEventListener(x.tagName=='SELECT'?'change':'input',()=>calc()));
fetch('pvpc.json',{cache:'no-store'}).then(r=>r.json()).then(j=>{const k=Object.keys(j.dias).sort(),d=new Date(),t=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'),H=j.dias[t]||j.dias[k[k.length-1]];if(!H||H.length<24)throw 0;HP=[];H.forEach(x=>{HP[x[0]]=x[1];});
document.getElementById('pn').innerHTML='Precio: tarifa regulada (PVPC) de Red Eléctrica hora a hora'+(j.dias[t]?' de hoy':' del último día disponible')+', con impuesto eléctrico e IVA. Si tienes una tarifa de precio fijo, escribe tu precio arriba y pulsa <a href="#" onclick="HP=null;calc();return false">usar mi precio fijo</a>.';calc();}).catch(()=>{document.getElementById('pn').textContent='Usamos el precio que escribas: pon el de tu factura (término de energía con impuestos).';calc();});
calc();"""))
for _k, _t in enumerate(P):
    if _t[0] in ("calculadora-kwh", "consumo-luces-navidad"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿Te van a regalar una consola? Mira <a href="consumo-consola-ordenador.html">cuánto gasta una PS5, una Xbox o un PC gaming</a> por hora y al mes, con la tele y el modo reposo.</p>'
        P[_k] = tuple(_l)

# --- Mejora (27/11/2026, 21:23): consumo de electrodomésticos con resultado al cargar, cálculo al escribir, precio PVPC medio de hoy, tabla ampliada y más FAQ ---
for _k, _t in enumerate(P):
    if _t[0] == "consumo-electrodomesticos":
        _l = list(_t)
        _l[1] = "Consumo de electrodomésticos: cuánto gasta cada aparato al mes en euros | GastoLuz"
        _l[2] = "Calcula cuánto gasta cada electrodoméstico al día, al mes y al año en kWh y euros con el precio de la luz de hoy: frigorífico, horno, lavadora, termo, secadora, televisor, ordenador o consola. Con tabla de consumos típicos."
        _l[3] = _l[3].replace('<p class="lead">Elige un aparato (o pon su potencia en vatios), las horas de uso y el precio del kWh.</p>',
            '<p class="lead">Elige un aparato (o pon su potencia en vatios) y las horas que lo usas. Sabrás lo que gasta al día, al mes y al año en kWh y en euros, con el precio medio de la luz de hoy.</p>', 1)
        _l[3] = _l[3].replace('<input id="p" inputmode="decimal" value="0,15">', '<input id="p" inputmode="decimal" value="0,18">', 1)
        _l[3] = _l[3].replace('<button onclick="calc()">Calcular consumo</button><div class="res" id="r"></div></div>',
            '<p class="note" id="pn">Precio del kWh: pon el de tu factura, con impuestos.</p><button onclick="calc()">Calcular consumo</button><div class="res" id="r" aria-live="polite"></div></div>', 1)
        _l[3] = _l[3].replace('<tr><td>Horno, 30 min al día</td><td>30</td><td>4,50 €</td></tr><tr><td>Termo de 80 l, una familia</td><td>120-180</td><td>18-27 €</td></tr></table>',
            '<tr><td>Horno, 30 min al día</td><td>30</td><td>4,50 €</td></tr><tr><td>Termo de 80 l, una familia</td><td>120-180</td><td>18-27 €</td></tr><tr><td>Lavavajillas, programa eco, 5 a la semana</td><td>16-20</td><td>2,40-3 €</td></tr><tr><td>Televisor LED de 55", 4 h al día</td><td>12</td><td>1,80 €</td></tr><tr><td>Ordenador de sobremesa, 4 h al día</td><td>24</td><td>3,60 €</td></tr><tr><td>PS5 jugando, 2 h al día</td><td>12</td><td>1,80 €</td></tr><tr><td>Microondas, 10 min al día</td><td>5</td><td>0,75 €</td></tr></table>', 1)
        _l[3] = _l[3] + '<p>¿Juegas a la consola o al ordenador? Calcula lo que cuesta cada hora de juego con la tele y el modo reposo en <a href="consumo-consola-ordenador.html">cuánto gasta una PS5, una Xbox o un PC gaming</a>, y lo que cuesta cada lavado en la <a href="consumo-lavadora.html">calculadora de la lavadora</a>.</p>'
        _l[4] = list(_l[4]) + [("¿Cuánto gasta una televisión al mes?", "Un televisor LED de 55 pulgadas gasta unos 100 W: 4 horas al día son unos 12 kWh al mes, alrededor de 2 € a 0,18 €/kWh. Los OLED y los de más pulgadas gastan más, y el brillo alto puede subir el consumo bastante."),
                               ("¿Cuánto cuesta tener un aparato en stand-by?", "Cada vatio encendido todo el año son 8,8 kWh, unos 1,60 € a 0,18 €/kWh. Los aparatos actuales gastan menos de 1 W en reposo, pero los descodificadores, equipos de sonido o aparatos antiguos pueden gastar 5-15 W cada uno.")]
        _l[6] = _l[6].replace('}pre();', '}', 1) + """
function pre2(){pre();calc();}document.getElementById('ap').setAttribute('onchange','pre2()');
document.querySelectorAll('.card input').forEach(x=>x.addEventListener('input',()=>calc()));
fetch('pvpc.json',{cache:'no-store'}).then(r=>r.json()).then(j=>{const k=Object.keys(j.dias).sort(),d=new Date(),t=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'),H=j.dias[t]||j.dias[k[k.length-1]];if(!H||!H.length)return;const av=H.reduce((s,x)=>s+x[1],0)/H.length*1.0511269632*1.21;document.getElementById('p').value=av.toFixed(3).replace('.',',');document.getElementById('pn').innerHTML='Precio: media del PVPC de '+(j.dias[t]?'hoy':'último día disponible')+' según Red Eléctrica, con impuesto eléctrico e IVA ('+av.toFixed(3).replace('.',',')+' €/kWh). Si tienes tarifa fija, escribe tu precio.';calc();}).catch(()=>{});
pre();calc();"""
        P[_k] = tuple(_l)

# --- Nueva (28/11/2026, 6:23): consumo de la aerotermia al mes y al año frente a caldera de gas (TUR del BOE-A-2026-20389, desde 1/10/2026) y radiadores eléctricos; precio de la luz: PVPC de pvpc.json ---
S['tools'].insert(5, ("consumo-aerotermia", "¿Cuánto gasta la aerotermia?", "Consumo y coste al mes y al año de calefacción y agua caliente con aerotermia, comparado con una caldera de gas.", "Aerotermia"))
S['aff']["consumo-aerotermia"] = amz("termostato inteligente wifi calefaccion", "Termostatos inteligentes") + amz("termometro higrometro digital", "Termómetros de interior") + amz("burlete puerta", "Burletes para puertas y ventanas") + CNMC
P.append(("consumo-aerotermia", "¿Cuánto gasta la aerotermia al mes? Consumo y coste frente al gas | GastoLuz",
"Calcula cuánto consume y cuánto cuesta la aerotermia al mes y al año en calefacción y agua caliente según tu casa, tu zona y tus radiadores, con el precio de la luz de hoy, y compárala con una caldera de gas a la tarifa TUR vigente.",
"""<p class="lead">Pon los metros de tu casa, la zona y el tipo de radiadores. Verás cuántos kWh de luz gasta la aerotermia en calefacción y agua caliente, cuánto cuesta al mes y al año con el precio de la luz de hoy y cuánto pagarías por lo mismo con una caldera de gas o con radiadores eléctricos.</p>
<div class="card"><div class="row"><div><label for="m2">Superficie a calentar (m²)</label><input id="m2" inputmode="numeric" value="90"></div>
<div><label for="zo">Zona climática</label><select id="zo"><option value="0.6">Cálida: Málaga, Cádiz, Sevilla, Valencia, Alicante, Murcia</option><option value="1" selected>Media: Barcelona, Bilbao, A Coruña, Granada, Badajoz</option><option value="1.4">Fría: Madrid, Zaragoza, Valladolid, Pamplona</option><option value="1.8">Muy fría: Burgos, León, Soria, Ávila</option></select></div>
<div><label for="ai">Aislamiento de la vivienda</label><select id="ai"><option value="40">Bueno (construida desde 2007 o reformada)</option><option value="80" selected>Medio (años 80 a 2006)</option><option value="120">Malo (anterior a 1980, sin reformar)</option></select></div>
<div><label for="pe">Personas en casa (agua caliente)</label><input id="pe" inputmode="numeric" value="3"></div>
<div><label for="em">Emisores de calor</label><select id="em"><option value="4">Suelo radiante (SCOP 4)</option><option value="3.5" selected>Radiadores de baja temperatura o fancoils (SCOP 3,5)</option><option value="2.8">Radiadores convencionales a 55-60 °C (SCOP 2,8)</option></select></div>
<div><label for="sc">SCOP de tu equipo (si lo sabes)</label><input id="sc" inputmode="decimal" value="3,5"></div>
<div><label for="p">Precio de la luz (€/kWh con impuestos)</label><input id="p" inputmode="decimal" value="0,20"></div>
<div><label for="gk">O tu consumo de gas al año, si lo sabes (kWh)</label><input id="gk" inputmode="numeric" value="0"></div>
<div><label for="ca">Tu caldera de gas</label><select id="ca"><option value="0.95">De condensación</option><option value="0.88" selected>Estándar moderna</option><option value="0.8">Antigua (más de 15 años)</option></select></div>
<div><label for="dc">La aerotermia cuesta de más que una caldera (€, opcional)</label><input id="dc" inputmode="numeric" value="7000"></div></div>
<p class="note" id="pn">Precio de la luz: pon el de tu factura con impuestos.</p>
<button onclick="calc()">Calcular consumo</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>Cómo se calcula el consumo de la aerotermia</h2><p>La aerotermia es una bomba de calor: toma calor del aire de fuera y lo lleva al agua de los radiadores, del suelo radiante y del depósito de agua caliente. Por cada kWh de luz que gasta entrega varios kWh de calor; esa relación a lo largo de todo el invierno es el <b>SCOP</b>. Por eso:</p>
<p><b>kWh de luz al año</b> = calor de calefacción ÷ SCOP de calefacción + calor del agua caliente ÷ SCOP del agua caliente.</p>
<p>El calor que necesita tu casa depende de los metros, del clima y del aislamiento: una vivienda media en clima templado necesita unos 80 kWh por m² y año, una bien aislada la mitad y una antigua sin reformar bastante más. El agua caliente sanitaria se calcula con los 28 litros por persona y día a 60 °C que usa el Código Técnico de la Edificación, unos 570 kWh de calor por persona al año. Como el agua del depósito se calienta a más temperatura que la de la calefacción, para ella usamos un SCOP más bajo (2,8). Si sabes cuánto gas gastas ahora (viene en tus facturas), escríbelo y calculamos el calor real de tu casa a partir de él.</p>
<p><b>Ejemplo:</b> un piso de 90 m² en zona media con aislamiento medio necesita unos 7.200 kWh de calor para calefacción y, con 3 personas, unos 1.710 kWh para agua caliente. Con radiadores de baja temperatura (SCOP 3,5), la aerotermia gasta unos <b>2.670 kWh de luz al año</b>: a 0,20 €/kWh son <b>534 € al año</b>, unos 92 € en un mes de invierno. Con una caldera de gas estándar a la tarifa TUR serían unos 765 € (con el término fijo) y con radiadores eléctricos, unos 1.780 €.</p>
<table><tr><th>Vivienda (zona media, 3 personas)</th><th>Calor al año</th><th>Luz con aerotermia (SCOP 3,5)</th><th>Coste al año a 0,20 €/kWh</th></tr>
<tr><td>70 m², bien aislada</td><td>4.510 kWh</td><td>1.410 kWh</td><td>282 €</td></tr>
<tr><td>90 m², aislamiento medio</td><td>8.910 kWh</td><td>2.670 kWh</td><td>534 €</td></tr>
<tr><td>120 m², aislamiento medio</td><td>11.310 kWh</td><td>3.350 kWh</td><td>671 €</td></tr>
<tr><td>150 m², poco aislamiento</td><td>19.710 kWh</td><td>5.750 kWh</td><td>1.151 €</td></tr></table>
<h2>Aerotermia o caldera de gas: cuál sale más barata</h2><p>La caldera de gas convierte casi todo el gas en calor (80-95 %), mientras que la aerotermia da 3-4 kWh de calor por cada kWh de luz. Pero el kWh de luz es bastante más caro que el de gas: la tarifa regulada de gas (TUR) desde el 1 de enero de 2027 cuesta entre 5,2 y 5,8 céntimos por kWh sin impuestos, más un término fijo de 3,82 a 19,28 € al mes según el consumo (BOE-A-2026-27477). Con estos precios, la aerotermia ahorra algo cada año, más cuanto más frío haga y peor aislada esté la casa, pero la diferencia de precio de la instalación tarda muchos años en recuperarse.</p>
<p>Donde la aerotermia gana claramente es <b>frente a los radiadores eléctricos o el gasóleo</b>, en casas con suelo radiante o radiadores de baja temperatura y cuando se combina con <a href="calculadora-placas-solares.html">placas solares</a>, que abaratan mucho el kWh de luz. Con radiadores convencionales a alta temperatura el SCOP baja y el ahorro también.</p>
<h2>Consejos para que la aerotermia gaste menos</h2><ul><li>Mantén una temperatura constante (19-21 °C) en vez de apagar y encender: la bomba de calor rinde mejor trabajando suave muchas horas.</li><li>Baja la temperatura de impulsión del agua lo máximo que permita tu casa: cada grado menos sube el rendimiento.</li><li>Programa el agua caliente en las horas más baratas y más templadas del día, a mediodía. Míralas en el <a href="precio-luz-hoy.html">precio de la luz hoy por horas</a>.</li><li>Revisa tu <a href="potencia-contratada.html">potencia contratada</a>: con aerotermia suele hacer falta algo más, sobre todo si también cocinas con inducción.</li></ul>
<p>¿Calientas solo una habitación? Compara un radiador, una estufa de butano y el aire acondicionado en <a href="estufa-butano-vs-electrica.html">butano o eléctrica</a> o calcula el <a href="coste-calefaccion-electrica.html">coste de la calefacción eléctrica</a>.</p>""",
[("¿Cuánto gasta la aerotermia al mes?", "En un piso de 90 m² con aislamiento medio en clima templado, unos 2.670 kWh de luz al año para calefacción y agua caliente: alrededor de 90 € en un mes de invierno y unos 10 € en verano (solo agua caliente), con la luz a 0,20 €/kWh. En una zona fría o una casa mal aislada puede ser el doble."),
 ("¿Qué es el SCOP de la aerotermia?", "Es el rendimiento medio de la bomba de calor a lo largo de toda la temporada: un SCOP de 3,5 significa que, de media, da 3,5 kWh de calor por cada kWh de luz que consume. Viene en la etiqueta energética del equipo y baja con radiadores a alta temperatura o en climas muy fríos."),
 ("¿Qué sale más barato, la aerotermia o el gas natural?", "Con la tarifa regulada de gas de octubre de 2026 y la luz a unos 0,20 €/kWh, la aerotermia suele gastar algo menos al año que una caldera de gas, sobre todo frente a calderas antiguas, pero el ahorro anual es moderado y la instalación cuesta bastante más. Frente a radiadores eléctricos o gasóleo, la aerotermia ahorra mucho más."),
 ("¿Cuánta potencia necesito contratar con aerotermia?", "Una aerotermia doméstica consume, trabajando, entre 1,5 y 3 kW eléctricos según su tamaño. Súmalo a lo que ya usas a la vez (horno, inducción, lavadora): muchas casas con aerotermia contratan entre 5 y 7 kW.")],
"¿Cuánto gasta la aerotermia?",
"""const TUR=[[5000,3.82,0.05792174],[15000,8.15,0.05582347],[50000,19.28,0.05238384]],IEH=0.00234;
function gas(k){const t=TUR.find(x=>k<=x[0])||TUR[2];return (t[1]*12+k*(t[2]+IEH))*1.21;}
function hm(x){return nf(Math.round(x/10)*10,0)+' kWh';}
document.getElementById('em').addEventListener('change',()=>{document.getElementById('sc').value=document.getElementById('em').value.replace('.',',');calc();});
function calc(){const m2=v('m2'),pe=Math.max(0,v('pe')),sc=v('sc')||3.5,p=v('p'),gk=v('gk'),rd=+document.getElementById('ca').value,dc=v('dc');
const acs=pe*570;let cal=m2*v('zo')*v('ai'),fu='según los metros, la zona y el aislamiento';
if(gk>0){const t=gk*rd;cal=Math.max(0,t-acs);fu='a partir de tu consumo de gas ('+hm(gk)+' al año con una caldera al '+Math.round(rd*100)+' %)';}
if(cal+acs<=0||p<=0){show('r','Escribe la superficie (o tu consumo de gas) y el precio de la luz.');return;}
const ka=cal/sc+acs/2.8,ca=ka*p,gq=(cal+acs)/rd,cg=gas(gq),ce=(cal+acs)*p,inv=(cal/sc/5+acs/2.8/12)*p,ver=acs/2.8/12*p;
let h='Con aerotermia gastas al año:<b class="big">'+eur(ca)+'</b>'+hm(ka)+' de luz para '+hm(cal+acs)+' de calor ('+hm(cal)+' de calefacción y '+hm(acs)+' de agua caliente), calculado '+fu+'.<br>En un mes de invierno: <b>'+eur(inv)+'</b> · En un mes de verano (solo agua caliente): '+eur(ver);
h+='<table><tr><th>Sistema</th><th>Al año</th><th>Mes de invierno</th></tr><tr><td><b>Aerotermia</b> (SCOP '+nf(sc,1)+')</td><td><b>'+eur(ca)+'</b></td><td>'+eur(inv)+'</td></tr><tr><td>Caldera de gas, TUR con impuestos y término fijo</td><td>'+eur(cg)+'</td><td>'+eur(cg*(cal/5+acs/12)/(cal+acs))+'</td></tr><tr><td>Radiadores eléctricos y termo</td><td>'+eur(ce)+'</td><td>'+eur((cal/5+acs/12)*p)+'</td></tr></table>';
const ah=cg-ca;h+=ah>0?'Frente al gas, la aerotermia te ahorra <b>'+eur(ah)+' al año</b>'+(dc>0?(dc/ah>30?'; a ese ritmo, los '+eur(dc)+' de más de la instalación tardarían más de 30 años en recuperarse, así que solo por el ahorro no compensa cambiar una caldera que funciona':' y tardas unos <b>'+nf(dc/ah,0)+' años</b> en recuperar los '+eur(dc)+' de más de la instalación'):'')+'. Frente a radiadores eléctricos ahorras '+eur(ce-ca)+' al año.':'Con estos precios la caldera de gas te sale más barata que la aerotermia ('+eur(-ah)+' menos al año). Frente a radiadores eléctricos, la aerotermia ahorra '+eur(ce-ca)+' al año.';
show('r',h);}
document.querySelectorAll('.card input,.card select').forEach(x=>{if(x.id!='em')x.addEventListener(x.tagName=='SELECT'?'change':'input',()=>calc());});
fetch('pvpc.json',{cache:'no-store'}).then(r=>r.json()).then(j=>{const k=Object.keys(j.dias).sort(),d=new Date(),t=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'),H=j.dias[t]||j.dias[k[k.length-1]];if(!H||H.length<20)return;
const m=H.reduce((a,x)=>a+x[1],0)/H.length*1.0511*1.21;document.getElementById('p').value=m.toFixed(3).replace('.',',');document.getElementById('pn').innerHTML='Precio de la luz: media de '+(j.dias[t]?'hoy':'el último día disponible')+' de la tarifa regulada (PVPC, Red Eléctrica) con impuesto eléctrico e IVA. El PVPC cambia cada día: si tienes una tarifa fija, pon el precio de tu factura. Gas: tarifa TUR desde el 1/1/2027 (BOE-A-2026-27477) con impuesto de hidrocarburos e IVA, sin alquiler del contador.';calc();}).catch(()=>{});
calc();"""))
for _k, _t in enumerate(P):
    if _t[0] in ("coste-calefaccion-electrica", "estufa-butano-vs-electrica", "calculadora-placas-solares"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿Piensas en calentar toda la casa con bomba de calor? Calcula <a href="consumo-aerotermia.html">cuánto gasta la aerotermia al mes</a> en calefacción y agua caliente y compárala con una caldera de gas.</p>'
        P[_k] = tuple(_l)

# --- Mejora (28/11/2026, 6:23): precio de la luz hoy con precio con impuestos, cuánto cuesta cada tarea en hora barata o cara, consejos de invierno y más FAQ (sin tocar la carga de pvpc.json) ---
for _k, _t in enumerate(P):
    if _t[0] == "precio-luz-hoy":
        _l = list(_t)
        _l[2] = "Precio de la luz hoy y mañana hora a hora en la tarifa regulada PVPC: horas más baratas y más caras, precio medio, cuánto cuesta poner la lavadora o cargar el coche ahora y el precio con impuestos. Datos oficiales de Red Eléctrica."
        _l[3] = _l[3].replace('<p class="note">Fuente: Red Eléctrica de España (REE), precios del mercado eléctrico, PVPC. Actualización automática varias veces al día.</p>', '', 1)
        _l[3] = _l[3] + """<h2>Precio de la luz con impuestos</h2><p>Los precios de arriba no llevan impuestos. Para saber lo que pagas por cada kWh, súmale el <b>impuesto eléctrico</b> (5,11 %) y después el <b>IVA</b> (21 %): en la práctica, multiplica por 1,27. Una hora a 0,1500 €/kWh te cuesta unos 0,19 € con impuestos, y una a 0,2800 €/kWh, unos 0,36 €. A eso se suma, aparte, el término de potencia, que pagas aunque no enciendas nada.</p>
<h2>Cuánto cuesta cada tarea en una hora barata y en una cara</h2><table><tr><th>Tarea</th><th>Consumo aprox.</th><th>Hora barata (0,12 €/kWh)</th><th>Hora cara (0,28 €/kWh)</th></tr>
<tr><td>Lavadora a 40 °C</td><td>0,8 kWh</td><td>0,12 €</td><td>0,28 €</td></tr><tr><td>Lavavajillas, programa eco</td><td>0,9 kWh</td><td>0,14 €</td><td>0,32 €</td></tr><tr><td>Secadora de bomba de calor</td><td>1,5 kWh</td><td>0,23 €</td><td>0,53 €</td></tr><tr><td>Horno, 1 hora</td><td>1,2 kWh</td><td>0,18 €</td><td>0,43 €</td></tr><tr><td>Radiador de 2.000 W, 3 horas</td><td>4,5 kWh</td><td>0,69 €</td><td>1,60 €</td></tr><tr><td>Cargar 40 kWh en un coche eléctrico</td><td>40 kWh</td><td>6,10 €</td><td>14,24 €</td></tr></table>
<p class="note">Con impuesto eléctrico e IVA. Una familia que pasa la lavadora, el lavavajillas y la secadora a las horas baratas puede ahorrar 5-8 € al mes solo con eso.</p>
<h2>Cómo pagar menos luz en invierno</h2><ul><li>Programa el termo, la lavadora y el lavavajillas para la madrugada, el mediodía o el fin de semana: con el temporizador del aparato o con un enchufe programable.</li><li>Evita encender a la vez horno, radiadores y secadora entre las 18:00 y las 22:00, que suele ser la franja más cara del día y en la que más se acerca el consumo a la potencia contratada.</li><li>Si usas radiadores, mira cuánto te cuestan con la <a href="coste-calefaccion-electrica.html">calculadora de calefacción eléctrica</a>; para dormir, una <a href="consumo-manta-electrica.html">manta eléctrica</a> gasta muchísimo menos.</li><li>Comprueba cuánto pagas al mes con la <a href="calcular-factura-luz.html">calculadora de la factura de la luz</a>.</li></ul>
<p class="note">Fuente: Red Eléctrica de España (REE), precios del mercado eléctrico, PVPC. Actualización automática varias veces al día.</p>"""
        _l[4] = list(_l[4]) + [("¿Cuánto cuesta el kWh de luz con impuestos?", "En el PVPC, multiplica el precio de cada hora por 1,27 para sumar el impuesto eléctrico (5,11 %) y el IVA (21 %). Si el precio medio de hoy es 0,20 €/kWh sin impuestos, con impuestos son unos 0,25 €/kWh, sin contar el término de potencia."),
                               ("¿Por qué la luz está más cara unos días que otros?", "Porque el PVPC sigue al mercado mayorista, que cambia con la demanda y con cuánta electricidad llega de renovables. Los días con mucho viento o sol y los fines de semana suelen ser más baratos; los días fríos, sin viento y laborables, más caros, sobre todo por la tarde-noche.")]
        P[_k] = tuple(_l)

# --- Estufa de pellets: sacos, coste y luz que gasta frente a radiador, bomba de calor y butano (pellet: índice AVEBIOM 3T 2026, 5,92 €/saco y 4,76 kWh/kg; butano: BOE-A-2026-23896) ---
S['tools'].insert(4, ("consumo-estufa-pellets", "¿Cuánto gasta una estufa de pellets?", "Sacos al mes, coste y luz que gasta, frente a un radiador, la bomba de calor y el butano.", "Estufa de pellets"))
S['aff']["consumo-estufa-pellets"] = amz("pellets saco 15 kg enplus a1", "Pellets ENplus A1") + amz("aspirador cenizas chimenea", "Aspiradores de cenizas") + amz("detector monoxido de carbono", "Detectores de monóxido de carbono") + amz("termometro higrometro digital", "Termómetros de interior")
P.append(("consumo-estufa-pellets", "¿Cuánto gasta una estufa de pellets al mes? Sacos y coste frente a la luz | GastoLuz",
"Calcula cuántos sacos de pellet gasta tu estufa al día y al mes, cuánto cuesta (saco de 15 kg a 5,92 € de media según AVEBIOM), la luz que consume y si sale más barata que un radiador, la bomba de calor o el butano.",
"""<p class="lead">Pon la potencia a la que suele funcionar tu estufa y las horas que la enciendes. Te mostramos cuántos kilos y sacos de pellet gasta, cuánto te cuesta al día, al mes y en todo el invierno, la luz que consume la propia estufa y qué pagarías por el mismo calor con radiadores, con aire acondicionado (bomba de calor) o con butano.</p>
<div class="card"><div class="row"><div><label for="kw">Potencia de calor a la que funciona (kW)</label><input id="kw" inputmode="decimal" value="5"></div>
<div><label for="h">Horas al día encendida</label><input id="h" inputmode="decimal" value="5"></div>
<div><label for="d">Días de calefacción en el invierno</label><input id="d" inputmode="numeric" value="150"></div>
<div><label for="ps">Precio del saco (€)</label><input id="ps" inputmode="decimal" value="5,92"></div>
<div><label for="kg">Kilos por saco</label><input id="kg" inputmode="decimal" value="15"></div>
<div><label for="re">Rendimiento de la estufa (%)</label><input id="re" inputmode="decimal" value="90"></div>
<div><label for="we">Luz que gasta la estufa en marcha (W)</label><input id="we" inputmode="decimal" value="60"></div>
<div><label for="p">Precio de la luz (€/kWh, con impuestos)</label><input id="p" inputmode="decimal" value="0,15"></div></div>
<p class="note" id="pn">Precio de la luz: pon el de tu factura.</p>
<button onclick="calc()">Calcular el gasto</button><div class="res" id="r" aria-live="polite"></div></div>
<p class="note">La potencia nominal (la que anuncia el fabricante, por ejemplo 9 kW) es la del máximo; en el día a día la estufa modula y suele trabajar a media potencia. Si sabes cuántos kilos gastas por hora, pon una potencia que dé ese consumo: con un rendimiento del 90 %, cada kW de calor son unos 0,23 kg de pellet por hora. El rendimiento y el consumo eléctrico vienen en la ficha técnica de tu estufa.</p>
<h2>Cuánto cuesta el pellet en 2026</h2><p>Según el índice de precios de la biomasa de <b>AVEBIOM</b> (asociación española de la bioenergía), el saco de 15 kg costó de media <b>5,92 € con IVA</b> entre julio y septiembre de 2026, casi un 16 % más que un año antes (5,12 €). Cada kilo de pellet da unos <b>4,76 kWh</b>, así que un saco tiene unos 71 kWh de energía y el kWh sale a unos <b>8,3 céntimos</b>; con una estufa del 90 % de rendimiento, cada kWh de calor útil cuesta unos <b>9,2 céntimos</b>. Comprar por palés antes del invierno o a granel suele salir más barato que el saco suelto en temporada.</p>
<h2>Cómo se calcula</h2><p><b>Kilos al día</b> = potencia de calor (kW) × horas ÷ (4,76 kWh/kg × rendimiento). <b>Coste del pellet</b> = kilos × precio del saco ÷ kilos por saco. A eso se suma la <b>luz de la estufa</b>: el ventilador, el sinfín que mueve el pellet y la resistencia de encendido, que solo funciona unos minutos en cada arranque pero gasta bastante más que el resto. Por eso conviene no apagar y encender la estufa muchas veces al día.</p>
<p><b>Ejemplo:</b> una estufa trabajando a 5 kW durante 5 horas da 25 kWh de calor. Con un 90 % de rendimiento quema unos <b>5,8 kg de pellet al día</b>: un saco de 15 kg dura unos 2,6 días y al mes se gastan unos <b>12 sacos (70 €)</b>, más unos 1,35 € de luz. El mismo calor con radiadores eléctricos a 0,15 €/kWh costaría unos 113 € al mes; con una bomba de calor de SCOP 3,5, unos 32 €; y con butano a 19,55 € la bombona, unos 92 €.</p>
<table><tr><th>25 kWh de calor al día</th><th>Al día</th><th>Al mes</th></tr>
<tr><td>Estufa de pellets (5,92 € el saco)</td><td>2,35 €</td><td>70,45 €</td></tr>
<tr><td>Radiador eléctrico (0,15 €/kWh)</td><td>3,75 €</td><td>112,50 €</td></tr>
<tr><td>Bomba de calor (SCOP 3,5)</td><td>1,07 €</td><td>32,14 €</td></tr>
<tr><td>Estufa de butano (19,55 € la bombona)</td><td>3,08 €</td><td>92,36 €</td></tr></table>
<h2>Consejos para gastar menos pellet</h2><ul><li>Usa el <b>termostato o el cronotermostato</b> de la estufa: que module la llama en vez de ir al máximo y apagarse.</li><li><b>Limpia el brasero y el cenicero</b> cada día o cada dos y el intercambiador cada semana: la ceniza acumulada baja el rendimiento y hace que gaste más.</li><li>Compra pellet con sello <b>ENplus A1</b>: menos ceniza y mejor poder calorífico. Guárdalo en un sitio seco, porque la humedad lo deshace.</li><li>Una estufa de pellets calienta muy bien la estancia donde está, pero llega poco a las habitaciones lejanas: para ellas, compara con un <a href="coste-calefaccion-electrica.html">radiador eléctrico</a> o una <a href="consumo-manta-electrica.html">manta eléctrica</a>.</li></ul>
<p>Compara también la <a href="estufa-butano-vs-electrica.html">estufa de butano con la calefacción eléctrica</a>, lo que gasta la <a href="consumo-aerotermia.html">aerotermia</a> en toda la casa o el <a href="coste-aire-acondicionado.html">aire acondicionado en modo calor</a>, y mira a qué horas está más barata la luz en el <a href="precio-luz-hoy.html">precio de la luz hoy</a>.</p>""",
[("¿Cuántos sacos de pellets se gastan al mes?", "Depende de la potencia y las horas: una estufa que trabaja a 5 kW durante 5 horas al día gasta unos 5,8 kg diarios, unos 12 sacos de 15 kg al mes. Si funciona 10 horas al día, unos 23 sacos."),
 ("¿Cuánto cuesta un saco de pellets en 2026?", "Según el índice de AVEBIOM, el saco de 15 kg costó de media 5,92 € con IVA entre julio y septiembre de 2026, un 16 % más que un año antes. En temporada alta y en saco suelto puede costar más; por palés o a granel, menos."),
 ("¿Qué es más barato, la estufa de pellets o un radiador eléctrico?", "La estufa de pellets: cada kWh de calor sale a unos 0,09 €, frente a los 0,10-0,40 € que cuesta con un radiador eléctrico según la hora de la tarifa regulada. La bomba de calor (aire acondicionado) es aún más barata, unos 0,04 € por kWh de calor."),
 ("¿Cuánta luz gasta una estufa de pellets?", "Poca en marcha: el ventilador y el motor del sinfín consumen unas decenas de vatios. Lo que más gasta es la resistencia de encendido, durante los minutos que tarda en prender el pellet. Mira la potencia eléctrica en la ficha técnica de tu estufa.")],
"¿Cuánto gasta una estufa de pellets?",
"""function calc(){const kw=v('kw'),h=v('h'),dd=v('d'),ps=v('ps'),kg=v('kg')||15,re=(v('re')||90)/100,we=v('we'),p=v('p'),e=kw*h;
if(e<=0||ps<=0){show('r','Escribe la potencia, las horas al día y el precio del saco.');return;}
const kd=e/(4.76*re),cp=kd*ps/kg,el=we/1000*h*p,tot=cp+el,cr=e*p,cb=e*p/3.5,cbu=e/12.7*19.55/12.5;
const o=[['Estufa de pellets (con su luz)',tot],['Radiador o calefactor eléctrico',cr],['Bomba de calor (SCOP 3,5)',cb],['Estufa de butano (19,55 € la bombona)',cbu]];
let t='<div style="overflow-x:auto"><table style="font-size:.9rem"><tr><th>Mismo calor con…</th><th>Día</th><th>Mes</th><th>Invierno</th></tr>'+o.map(x=>'<tr><td>'+x[0]+'</td><td>'+eur(x[1])+'</td><td>'+eur(x[1]*30)+'</td><td><b>'+eur(x[1]*dd)+'</b></td></tr>').join('')+'</table></div>';
show('r','Tu estufa de pellets te cuesta:<b class="big">'+eur(tot*30)+' al mes</b>Gasta <b>'+nf(kd,1)+' kg de pellet al día</b> ('+nf(kd/h,2)+' kg/h): un saco de '+nf(kg,0)+' kg te dura <b>'+nf(kg/kd,1)+' días</b> · '+nf(kd*30/kg,1)+' sacos al mes · <b>'+nf(Math.ceil(kd*dd/kg),0)+' sacos en el invierno</b> ('+eur(cp*dd)+').<br>Luz de la estufa: '+nf(we/1000*h,2)+' kWh al día, '+eur(el*30)+' al mes.<br>Cada kWh de calor te sale a <b>'+nf(tot/e,3)+' €</b>.'+t+(cr>tot?'<br>Frente a los radiadores eléctricos ahorras <b>'+eur((cr-tot)*dd)+'</b> en el invierno.':''));}
document.querySelectorAll('.card input').forEach(x=>x.addEventListener('input',()=>calc()));
fetch('pvpc.json',{cache:'no-store'}).then(r=>r.json()).then(j=>{const k=Object.keys(j.dias).sort(),d=new Date(),t=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'),H=j.dias[t]||j.dias[k[k.length-1]];if(!H||H.length<20)return;
const m=H.reduce((a,x)=>a+x[1],0)/H.length*1.0511*1.21;document.getElementById('p').value=m.toFixed(3).replace('.',',');document.getElementById('pn').innerHTML='Precio de la luz: media de hoy de la tarifa regulada (PVPC, Red Eléctrica) con impuesto eléctrico e IVA. Si tienes tarifa de mercado libre, pon el precio de tu factura.';calc();}).catch(()=>{});
calc();"""))
for _k, _t in enumerate(P):
    if _t[0] in ("estufa-butano-vs-electrica", "consumo-aerotermia"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿Tienes o piensas comprar una estufa de pellets? Calcula cuántos sacos gasta al mes y si te sale más barata que la luz en <a href="consumo-estufa-pellets.html">¿cuánto gasta una estufa de pellets?</a></p>'
        P[_k] = tuple(_l)

# --- Mejora (28/11/2026, 13:23): calefacción eléctrica con la búsqueda principal al principio del título, comparativa del coste del kWh de calor de cada sistema y más FAQ ---
for _k, _t in enumerate(P):
    if _t[0] == "coste-calefaccion-electrica":
        _l = list(_t)
        _l[1] = "¿Cuánto gasta un radiador eléctrico al mes? Coste de la calefacción eléctrica | GastoLuz"
        _l[2] = "¿Cuánto gasta un radiador eléctrico, de aceite, un calefactor o un emisor térmico? Calcula el coste por hora, al mes y en el invierno con el precio de la luz de hoy, y compáralo con la bomba de calor, el butano y los pellets."
        _l[3] = _l[3] + """<h2>¿Qué calefacción es más barata?</h2><p>Lo que más importa es cuánto te cuesta cada <b>kWh de calor</b> que llega a la habitación. Todos los radiadores, calefactores, emisores y estufas eléctricas dan 1 kWh de calor por cada kWh de luz, así que gastan lo mismo para el mismo calor: lo que cambia es lo rápido que calientan y si tienen buen termostato.</p>
<table><tr><th>Sistema</th><th>Coste por kWh de calor</th></tr>
<tr><td>Bomba de calor o aire acondicionado (SCOP 3,5, luz a 0,15 €)</td><td>unos 0,04 €</td></tr>
<tr><td>Estufa de pellets (saco de 15 kg a 5,92 €, rendimiento 90 %)</td><td>unos 0,09 €</td></tr>
<tr><td>Estufa de butano (bombona a 19,55 €)</td><td>unos 0,12 €</td></tr>
<tr><td>Radiador, calefactor o emisor eléctrico (luz a 0,15 €)</td><td>0,15 € (de 0,10 a 0,40 € según la hora en la tarifa regulada)</td></tr></table>
<p class="note">Precio del pellet: índice de AVEBIOM del tercer trimestre de 2026. Precio de la bombona: precio máximo regulado desde el 17 de noviembre de 2026 (BOE). Calcula cada caso en <a href="consumo-estufa-pellets.html">¿cuánto gasta una estufa de pellets?</a> y <a href="estufa-butano-vs-electrica.html">butano o calefacción eléctrica</a>.</p>"""
        _l[4] = list(_l[4]) + [("¿Qué calefacción gasta menos luz?", "La bomba de calor (el aire acondicionado en modo calor): da de 3 a 4 kWh de calor por cada kWh de luz. Todos los radiadores, calefactores y emisores eléctricos gastan lo mismo para dar el mismo calor, 1 kWh de luz por cada kWh de calor; un radiador de bajo consumo no consume menos, solo reparte mejor el calor con su termostato.")]
        P[_k] = tuple(_l)
S['home_intro'] = S['home_intro'].replace('<a href="consumo-horno-electrico.html">Horno en Navidad</a>', '<a href="consumo-estufa-pellets.html">Estufa de pellets</a>', 1)

# --- Bono social eléctrico (28/11/2026, 21:23): descuento en la factura (42,5 % / 57,5 % hasta el 31/12/2026, RDL 7/2026), topes de kWh y umbrales de renta orientativos ---
S['tools'].insert(3, ("bono-social-luz", "Calculadora del bono social de la luz", "Cuánto te descuentan en la factura y si podrías cumplir los requisitos de renta.", "Ahorro"))
S['aff']["bono-social-luz"] = amz("enchufe medidor consumo", "Enchufes que miden el consumo") + amz("regleta con interruptor", "Regletas con interruptor para evitar el stand-by")
P.append(("bono-social-luz", "Bono social de la luz 2026: calculadora del descuento y requisitos | GastoLuz",
"Calcula cuánto te descuenta el bono social eléctrico en tu factura (42,5 % o 57,5 % hasta el 31 de diciembre de 2026), los kWh con descuento según tu hogar y si tu renta podría entrar en el límite.",
"""<p class="lead">Pon los datos de una factura tuya y el tipo de hogar. Calculamos cuántos kWh tienen descuento en ese periodo, cuánto te rebaja el bono social con impuestos incluidos y cuánto ahorrarías en un año. Abajo puedes comprobar de forma orientativa si tu renta entra en el límite.</p>
<div class="card"><div class="row"><div><label for="ho">Tu hogar</label><select id="ho"><option value="1587">1 o 2 personas</option><option value="2222">3 personas, 2 con un menor o pensionistas con pensión mínima</option><option value="2698">4 personas o 3 con dos menores</option><option value="4761">5 o más, 4 con tres menores o familia numerosa</option></select></div>
<div><label for="ti">Tipo de consumidor</label><select id="ti"><option value="v">Vulnerable</option><option value="s">Vulnerable severo o en riesgo de exclusión</option></select></div>
<div><label for="di">Días de la factura</label><input id="di" inputmode="numeric" value="30"></div>
<div><label for="kw">kWh consumidos en esa factura</label><input id="kw" inputmode="decimal" value="250"></div>
<div><label for="tp">Término de potencia de la factura (€)</label><input id="tp" inputmode="decimal" value="9,50"></div>
<div><label for="te">Término de energía de la factura (€)</label><input id="te" inputmode="decimal" value="37,50"></div></div>
<p class="note">Los importes de potencia y energía vienen en el detalle de tu factura, antes de impuestos. Si aún no tienes factura del PVPC, los del ejemplo corresponden a 3,45 kW y 250 kWh a 0,15 €/kWh.</p>
<button onclick="calc()">Calcular el descuento</button><div class="res" id="r" aria-live="polite"></div></div>
<div class="card"><b>¿Entraría mi renta en el límite? (orientativo)</b>
<div class="row"><div><label for="ad">Adultos en el hogar</label><input id="ad" inputmode="numeric" value="2"></div>
<div><label for="me">Menores de edad</label><input id="me" inputmode="numeric" value="1"></div>
<div><label for="re">Renta anual de todo el hogar (€)</label><input id="re" inputmode="decimal" value="18000"></div>
<div><label for="cs">Circunstancias especiales</label><select id="cs"><option value="0">Ninguna</option><option value="1">Discapacidad ≥ 33 %, dependencia II o III, electrodependencia, violencia de género o terrorismo, o familia monoparental</option></select></div></div>
<button onclick="ren()">Comprobar la renta</button><div class="res" id="r2" aria-live="polite"></div></div>
<h2>Cuánto descuenta el bono social en 2026</h2><p>El bono social es un descuento en la factura de la luz para hogares vulnerables. Hasta el <b>31 de diciembre de 2026</b> es del <b>42,5 %</b> para los consumidores vulnerables y del <b>57,5 %</b> para los vulnerables severos (Real Decreto-ley 7/2026). La norma base (Real Decreto 897/2017) fija un 35 % y un 50 %, que son los porcentajes que volverían a aplicarse si el Gobierno no prorroga los actuales. Si tu hogar está en riesgo de exclusión social, los servicios sociales pagan al menos la mitad de la factura y no se te puede cortar la luz.</p>
<p>El descuento se aplica al <b>término de potencia entero</b> y al <b>término de energía hasta un tope de kWh al año</b> que depende del hogar. El consumo que pase de ese tope se paga al precio normal. Solo se puede tener con la tarifa regulada (<a href="precio-luz-hoy.html">PVPC</a>), contratada con una comercializadora de referencia, en la vivienda habitual.</p>
<table><tr><th>Tipo de hogar</th><th>kWh al año con descuento</th><th>Al mes, aprox.</th></tr>
<tr><td>1 o 2 personas</td><td>1.587 kWh</td><td>130 kWh</td></tr>
<tr><td>3 personas, 2 con un menor o pensionistas con pensión mínima</td><td>2.222 kWh</td><td>183 kWh</td></tr>
<tr><td>4 personas o 3 con dos menores</td><td>2.698 kWh</td><td>222 kWh</td></tr>
<tr><td>5 o más, 4 con tres menores o familia numerosa</td><td>4.761 kWh</td><td>391 kWh</td></tr></table>
<h2>Cómo se calcula</h2><p>Primero se reparte el tope anual entre los días de la factura: <b>kWh con descuento = tope anual × días ÷ 365</b>. Después, <b>descuento = (término de potencia + término de energía × kWh con descuento ÷ kWh consumidos) × porcentaje</b>. Como el impuesto eléctrico (5,11 %) y el IVA (21 %) se calculan sobre la factura ya rebajada, el ahorro real es el descuento × 1,0511 × 1,21.</p>
<p><b>Ejemplo:</b> pareja con 250 kWh en 30 días. Tienen descuento 1.587 × 30 ÷ 365 = 130,4 kWh, algo más de la mitad de lo consumido. Con 9,50 € de potencia y 37,50 € de energía, la base con descuento es 9,50 + 37,50 × 130,4 ÷ 250 = 29,07 €. Siendo vulnerables, el 42,5 % son 12,35 €, que con impuestos son <b>15,71 € menos en la factura</b>, unos 190 € al año. Si consumieran solo 130 kWh, todo el consumo tendría descuento.</p>
<h2>Requisitos de renta</h2><p>Además de estar en el PVPC, hay que cumplir una de estas condiciones: tener una renta anual de todo el hogar por debajo del límite, tener el título de <b>familia numerosa</b>, que todos los que tienen ingresos sean <b>pensionistas</b> con la pensión mínima de jubilación o incapacidad permanente, o que alguien del hogar cobre el <b>Ingreso Mínimo Vital</b>. El límite de renta parte de <b>1,5 veces el IPREM de 14 pagas</b> (8.400 € en 2026, es decir 12.600 €) y sube 0,3 veces por cada adulto más y 0,5 por cada menor; si alguien del hogar tiene una discapacidad de al menos el 33 %, dependencia de grado II o III o es electrodependiente, o si sois familia monoparental o víctimas de violencia de género o terrorismo, sube un punto más. Para ser vulnerable severo la renta tiene que ser como mucho la mitad de esos límites; las familias numerosas lo son con una renta de hasta 2 veces el IPREM (16.800 €) y los pensionistas con pensión mínima, hasta 1 vez (8.400 €). Estos umbrales están en el artículo 3 del Real Decreto 897/2017.</p>
<p>El bono se pide a una comercializadora de referencia con el formulario oficial, el DNI o NIE de todos, el certificado de empadronamiento y, si procede, el libro de familia o el título de familia numerosa. Dura dos años y se puede renovar. Los requisitos completos y las comercializadoras de referencia están en la web oficial del <a href="https://www.bonosocial.gob.es/" rel="noopener" target="_blank">bono social</a> del Ministerio para la Transición Ecológica.</p>
<p>Si tienes bono social, saca más partido a las horas baratas con el <a href="precio-luz-hoy.html">precio de la luz hoy por horas</a>, revisa si te sobra potencia con la <a href="potencia-contratada.html">calculadora de potencia</a> y comprueba tu recibo con la <a href="calcular-factura-luz.html">calculadora de la factura</a>.</p>""",
[("¿Cuánto descuenta el bono social de la luz en 2026?", "Hasta el 31 de diciembre de 2026, un 42,5 % para los consumidores vulnerables y un 57,5 % para los vulnerables severos, sobre el término de potencia y sobre la energía hasta el tope de kWh de cada tipo de hogar. Si no se prorroga, volvería al 35 % y el 50 % de la norma base."),
 ("¿Cuántos kWh entran en el bono social?", "Al año, 1.587 kWh para hogares de 1 o 2 personas, 2.222 kWh para 3 personas o pensionistas con pensión mínima, 2.698 kWh para 4 personas y 4.761 kWh para 5 o más o familias numerosas. Lo que consumas por encima se paga sin descuento."),
 ("¿Qué renta hay que tener para el bono social?", "El límite parte de 1,5 veces el IPREM de 14 pagas (12.600 € al año en 2026 para una persona) y sube 0,3 veces por cada adulto más y 0,5 por cada menor. Las familias numerosas, los pensionistas con pensión mínima y los hogares con Ingreso Mínimo Vital también pueden pedirlo. La comercializadora de referencia comprueba los datos."),
 ("¿Se puede tener el bono social con cualquier compañía?", "No. Solo con la tarifa regulada (PVPC) de una comercializadora de referencia. Si estás en el mercado libre, tendrías que cambiarte al PVPC al pedir el bono.")],
"Calculadora del bono social de la luz",
"""function pc(){const d=new Date(),f=d.getFullYear()>2026;return f?[35,50]:[42.5,57.5];}
function calc(){const t=+document.getElementById('ho').value,sv=document.getElementById('ti').value=='s',P=pc(),pct=sv?P[1]:P[0],d=v('di'),k=v('kw'),tp=v('tp'),te=v('te');
if(d<=0||tp<0||te<0){show('r','Escribe los días y los importes de tu factura.');return;}
const kd=t*d/365,fr=k>0?Math.min(1,kd/k):1,base=tp+te*fr,ds=base*pct/100,ah=ds*1.0511*1.21;
show('r','Te descuentan en esta factura:<b class="big">'+eur(ah)+'</b>Descuento del <b>'+nf(pct,1)+' %</b> sobre '+eur(base)+' (potencia '+eur(tp)+' + energía '+eur(te*fr)+'), es decir '+eur(ds)+' antes de impuestos.<br>kWh con descuento en estos '+nf(d,0)+' días: <b>'+nf(kd,0)+' kWh</b>'+(k>kd?' de los '+nf(k,0)+' que has gastado; los otros '+nf(k-kd,0)+' kWh se pagan sin descuento.':': todo tu consumo tiene descuento.')+'<br>En un año, con un consumo parecido: <b>unos '+eur(ah*365/d)+' de ahorro</b>.'+(P[0]==35?'':'<br><span class="note">Porcentajes vigentes hasta el 31/12/2026. Si no se prorrogan, desde 2027 serían el 35 % y el 50 %.</span>'));}
function ren(){const a=Math.max(1,Math.round(v('ad'))),m=Math.max(0,Math.round(v('me'))),r=v('re'),c=+document.getElementById('cs').value,I=8400;
const mul=1.5+0.3*(a-1)+0.5*m+c,lim=mul*I,ls=lim/2;
let h='Límite de renta de tu hogar:<b class="big">'+eur(lim)+' al año</b>'+nf(mul,1)+' veces el IPREM de 14 pagas ('+eur(I)+') · Vulnerable severo: menos de '+eur(ls)+'.<br>';
h+=r<=ls?'Con '+eur(r)+' de renta podrías ser <b>vulnerable severo</b> (descuento del '+nf(pc()[1],1)+' %).':r<=lim?'Con '+eur(r)+' de renta podrías ser <b>consumidor vulnerable</b> (descuento del '+nf(pc()[0],1)+' %).':'Con '+eur(r)+' de renta <b>superas el límite</b>. Aun así, podrías tenerlo si sois familia numerosa, pensionistas con pensión mínima o cobráis el Ingreso Mínimo Vital.';
show('r2',h+'<br><span class="note">Orientativo: la comercializadora de referencia comprueba la renta con Hacienda y el resto de requisitos.</span>');}
document.querySelectorAll('.card input,.card select').forEach(x=>x.addEventListener('input',()=>{calc();ren();}));
calc();ren();"""))
for _k, _t in enumerate(P):
    if _t[0] in ("calcular-factura-luz", "pvpc-o-tarifa-fija", "potencia-contratada"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿Tu hogar tiene pocos ingresos, es familia numerosa o sois pensionistas? Calcula cuánto te rebajaría la factura el <a href="bono-social-luz.html">bono social de la luz</a> y si podrías cumplir los requisitos.</p>'
        P[_k] = tuple(_l)
S['home_intro'] = S['home_intro'].replace('<a href="consumo-manta-electrica.html">Manta eléctrica</a>', '<a href="bono-social-luz.html">Bono social</a>', 1)

# --- Mejora (28/11/2026, 21:23): luces de Navidad con la pregunta al principio del título, figuras hinchables y proyectores, y FAQ ---
for _k, _t in enumerate(P):
    if _t[0] == "consumo-luces-navidad":
        _l = list(_t)
        _l[1] = "¿Cuánto gastan las luces de Navidad? Consumo al día y al mes con el precio de hoy | GastoLuz"
        _l[2] = "¿Cuánto gastan las luces de Navidad LED, el árbol, un proyector o un muñeco hinchable? Calcula el coste por día y en toda la temporada con el precio de la luz de las horas en que las enciendes."
        _l[3] = _l[3] + """<h2>Figuras hinchables, proyectores y luces de exterior</h2><p>Lo que más gasta de la decoración navideña no son las guirnaldas LED sino lo que lleva <b>motor o mucha potencia</b>: las figuras hinchables tienen un ventilador funcionando todo el tiempo que están encendidas, y los proyectores y focos de exterior usan LED más potentes. Mira los vatios en la etiqueta o en la caja y súmalos en la calculadora como un adorno más.</p>
<table><tr><th>Adorno (potencia orientativa)</th><th>6 h al día durante 40 días</th><th>Coste a 0,15 €/kWh</th></tr>
<tr><td>Guirnalda LED de 100 luces (5 W)</td><td>1,2 kWh</td><td>0,18 €</td></tr>
<tr><td>Proyector LED de exterior (10 W)</td><td>2,4 kWh</td><td>0,36 €</td></tr>
<tr><td>Cortina LED de fachada (30 W)</td><td>7,2 kWh</td><td>1,08 €</td></tr>
<tr><td>Figura hinchable con ventilador (60 W)</td><td>14,4 kWh</td><td>2,16 €</td></tr>
<tr><td>Guirnalda de bombillas incandescentes antiguas (40 W)</td><td>9,6 kWh</td><td>1,44 €</td></tr></table>
<p class="note">Potencias de ejemplo: la de tus adornos viene en su etiqueta. Si tienes figuras hinchables grandes o varias, ponles un enchufe con temporizador para que no se queden encendidas de madrugada.</p>"""
        _l[4] = list(_l[4]) + [("¿Cuánto gasta un muñeco hinchable de Navidad?", "Lo que gasta su ventilador, que funciona mientras esté encendido: con 60 W, unos 0,36 kWh en 6 horas, algo más de 5 céntimos al día con la luz a 0,15 €/kWh y unos 2 € en toda la temporada. Mira la potencia en su etiqueta y calcúlalo arriba.")]
        P[_k] = tuple(_l)

# --- Nueva (29/11/2026, 6:23): calcular la factura del gas con la TUR vigente del 1/10 al 31/12/2026 (BOE-A-2026-20389), impuesto de hidrocarburos (0,00234 €/kWh) e IVA; m³ a kWh ---
# OJO: la TUR se revisa cada trimestre. Desde el 1/1/2027 hay que poner los precios de la nueva resolución en TURG (y en consumo-aerotermia) en cuanto la publique el BOE.
S['tools'].insert(2, ("calcular-factura-gas", "Calcula tu factura del gas", "Simulador con la tarifa regulada TUR o el precio de tu compañía: término fijo, consumo, impuesto e IVA.", ""))
S['aff']["calcular-factura-gas"] = ext("https://comparador.cnmc.gob.es/", "Comparador oficial de tarifas de gas y luz (CNMC)") + amz("termostato inteligente caldera", "Termostatos programables para la caldera") + amz("valvula termostatica radiador", "Válvulas termostáticas para radiadores")
P.append(("calcular-factura-gas", "Calcular factura del gas: simulador con la tarifa TUR de enero de 2027 | GastoLuz",
"Calcula tu factura del gas natural con la tarifa regulada TUR vigente (enero-marzo de 2027, +10,7 % en la TUR 2) o el precio de tu compañía: término fijo, consumo en kWh o m³, impuesto de hidrocarburos, alquiler del contador e IVA.",
"""<p class="lead">Pon los kWh (o los m³) de tu factura y los días que abarca. Calculamos lo que pagas con la <b>tarifa regulada de gas (TUR)</b> vigente y, si pones el precio de tu compañía, cuánto te ahorrarías o pagarías de más con cada una.</p>
<div class="card"><div class="row"><div><label for="kw">Consumo de la factura (kWh)</label><input id="kw" inputmode="decimal" value="900"></div>
<div><label for="di">Días de la factura</label><input id="di" inputmode="numeric" value="60"></div>
<div><label for="m3">O consumo en m³ (opcional)</label><input id="m3" inputmode="decimal" placeholder="p. ej. 80"></div>
<div><label for="fc">Factor de conversión (kWh/m³, viene en la factura)</label><input id="fc" inputmode="decimal" value="11,5"></div>
<div><label for="tu">Tarifa TUR</label><select id="tu"><option value="0">TUR 1: hasta 5.000 kWh al año (agua caliente y cocina)</option><option value="1" selected>TUR 2: de 5.000 a 15.000 kWh (calefacción de piso)</option><option value="2">TUR 3: de 15.000 a 50.000 kWh (casa grande)</option></select></div>
<div><label for="al">Alquiler del contador (€/mes, en tu factura)</label><input id="al" inputmode="decimal" value="0"></div>
<div><label for="pf">Tu compañía: término fijo (€/mes, opcional)</label><input id="pf" inputmode="decimal" placeholder="p. ej. 9,50"></div>
<div><label for="pv">Tu compañía: precio del kWh (€, opcional)</label><input id="pv" inputmode="decimal" placeholder="p. ej. 0,075"></div></div>
<p class="note">Si escribes los m³, los pasamos a kWh con el factor de conversión de tu factura (suele estar entre 10,5 y 12 kWh/m³). Los precios de la TUR ya están puestos: son los del BOE para el 1 de enero al 31 de marzo de 2027.</p>
<button onclick="calc()">Calcular factura</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>Precio del gas con la tarifa regulada (TUR)</h2><p>La TUR es el precio del gas que fija el Gobierno cada tres meses y que solo ofrecen las comercializadoras de último recurso. Del <b>1 de enero al 31 de marzo de 2027</b> estos son sus precios sin impuestos, según la <a href="https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-27477" rel="noopener" target="_blank">Resolución de la Dirección General de Política Energética y Minas publicada el 30 de diciembre de 2026 (BOE-A-2026-27477)</a>:</p>
<table><tr><th>Tarifa</th><th>Consumo al año</th><th>Término fijo</th><th>Término variable</th></tr>
<tr><td>TUR 1</td><td>Hasta 5.000 kWh</td><td>3,82 € al mes</td><td>0,0579217 €/kWh</td></tr>
<tr><td>TUR 2</td><td>5.000 a 15.000 kWh</td><td>8,15 € al mes</td><td>0,0558235 €/kWh</td></tr>
<tr><td>TUR 3</td><td>15.000 a 50.000 kWh</td><td>19,28 € al mes</td><td>0,0523838 €/kWh</td></tr></table>
<p>Sobre esos importes se suman el <b>impuesto especial sobre hidrocarburos</b> (0,00234 € por kWh), el <b>alquiler del contador</b> si es de la distribuidora y el <b>IVA del 21 %</b>, que se aplica a todo lo anterior.</p>
<h2>Cómo se calcula la factura del gas</h2><p><b>Factura = (término fijo × meses + kWh × (precio del kWh + 0,00234) + alquiler del contador) × 1,21.</b> Los meses son los días de la factura ÷ 365 × 12. Si tu factura viene en m³, multiplícalos por el factor de conversión que aparece en ella para tener los kWh.</p>
<p><b>Ejemplo:</b> una factura de 60 días de invierno con 900 kWh en la TUR 2. Término fijo: 8,15 € × 1,97 meses = 16,08 €. Consumo: 900 × 0,0558235 = 50,24 €. Impuesto de hidrocarburos: 2,11 €. Con el IVA, la factura sale por unos <b>82,79 €</b> (con los precios de octubre a diciembre de 2026 habrían sido 76,96 €), sin contar el alquiler del contador. Esos 900 kWh equivalen a unos 78 m³ con un factor de 11,5.</p>
<h2>¿Me conviene la TUR o el mercado libre?</h2><p>Para comparar, mira en tu factura el término fijo al mes y el precio del kWh de tu compañía y escríbelos arriba: la calculadora te da las dos facturas con los mismos impuestos. Muchas ofertas del mercado libre tienen el kWh más caro o añaden servicios de mantenimiento que suben el recibo. Para pasarte a la TUR tienes que contratarla con una comercializadora de último recurso; puedes ver todas las ofertas en el <a href="https://comparador.cnmc.gob.es/" rel="noopener" target="_blank">comparador oficial de la CNMC</a>.</p>
<p>¿Dudas entre calentar con gas o con electricidad? Compara la caldera con la <a href="consumo-aerotermia.html">aerotermia</a>, la <a href="estufa-butano-vs-electrica.html">estufa de butano, el radiador y la bomba de calor</a> o la <a href="consumo-estufa-pellets.html">estufa de pellets</a>. Y para tu recibo de la luz, usa la <a href="calcular-factura-luz.html">calculadora de la factura de la luz</a>.</p>""",
[("¿Cuánto cuesta el kWh de gas en la tarifa TUR?", "Del 1 de enero al 31 de marzo de 2027, 0,0579 €/kWh en la TUR 1, 0,0558 €/kWh en la TUR 2 y 0,0524 €/kWh en la TUR 3, sin impuestos (entre un 10 % y un 11,5 % más que en el trimestre anterior). Hay que sumar el término fijo (3,82, 8,15 o 19,28 € al mes), el impuesto de hidrocarburos (0,00234 €/kWh) y el 21 % de IVA."),
 ("¿Cómo paso los m³ de gas a kWh?", "Multiplica los m³ por el factor de conversión que viene en tu factura, que depende del poder calorífico del gas y de la altitud de tu zona. Suele estar entre 10,5 y 12 kWh por m³: 80 m³ con un factor de 11,5 son 920 kWh."),
 ("¿Qué tarifa TUR me corresponde?", "Depende de lo que gastas en un año: hasta 5.000 kWh, la TUR 1 (agua caliente y cocina); de 5.000 a 15.000 kWh, la TUR 2 (un piso con calefacción de gas); de 15.000 a 50.000 kWh, la TUR 3. Suma los kWh de tus facturas de los últimos 12 meses."),
 ("¿Cuánto paga de gas al mes un piso con calefacción?", "Un piso de 80-90 m² con calefacción y agua caliente de gas puede gastar de 400 a 700 kWh al mes en invierno: con la TUR 2, entre unos 35 y 55 € al mes con impuestos. En verano, solo con agua caliente, suele quedar por debajo de 20 €.")],
"Calcula tu factura del gas",
"""const TURG=[[3.82,0.0579217],[8.15,0.0558235],[19.28,0.0523838]],IEH=0.00234;
document.getElementById('m3').addEventListener('input',()=>{const m=v('m3'),f=v('fc');if(m>0&&f>0)document.getElementById('kw').value=String(Math.round(m*f)).replace('.',',');});
document.getElementById('fc').addEventListener('input',()=>{const m=v('m3'),f=v('fc');if(m>0&&f>0)document.getElementById('kw').value=String(Math.round(m*f)).replace('.',',');});
function fac(tf,pk,k,me,al){const fi=tf*me,co=k*pk,ie=k*IEH,a=al*me,b=fi+co+ie+a;return {fi,co,ie,a,b,iva:b*0.21,t:b*1.21};}
function calc(){const k=v('kw'),d=v('di'),al=v('al'),T=TURG[+document.getElementById('tu').value],pf=v('pf'),pv=v('pv');
if(k<0||d<=0){show('r','Escribe el consumo en kWh y los días de la factura.');return;}
const me=d/365*12,a=fac(T[0],T[1],k,me,al),an=k/d*365;
let h='Con la tarifa regulada (TUR) pagarías:<b class="big">'+eur(a.t)+'</b>Término fijo: '+eur(a.fi)+' · Consumo: '+eur(a.co)+' · Impuesto de hidrocarburos: '+eur(a.ie)+(a.a>0?' · Contador: '+eur(a.a):'')+' · IVA: '+eur(a.iva)+'<br>Precio final del kWh con todo: <b>'+(k>0?nf(a.t/k,4)+' €':'—')+'</b> · Al día: '+eur(a.t/d);
const ti=an<=5000?0:an<=15000?1:2;if(ti!=+document.getElementById('tu').value)h+='<br><span class="note">Si gastaras así todo el año ('+nf(an,0)+' kWh) te correspondería la TUR '+(ti+1)+'. Comprueba tu consumo anual en la factura: en invierno se gasta mucho más que en verano.</span>';
if(pv>0){const b=fac(pf,pv,k,me,al),df=b.t-a.t;h+='<br>Con el precio de tu compañía: <b>'+eur(b.t)+'</b> · '+(df>0?'la TUR te saldría <b>'+eur(df)+' más barata</b> en esta factura (unos '+eur(df/d*365)+' al año si gastaras igual).':df<0?'tu compañía te sale <b>'+eur(-df)+' más barata</b> que la TUR en esta factura.':'cuesta lo mismo que la TUR.');}
show('r',h);}
document.querySelectorAll('.card input,.card select').forEach(x=>x.addEventListener(x.tagName=='SELECT'?'change':'input',()=>calc()));
calc();"""))
for _k, _t in enumerate(P):
    if _t[0] in ("consumo-aerotermia", "estufa-butano-vs-electrica", "calcular-factura-luz"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿Tienes caldera o cocina de gas natural? Calcula tu recibo con la tarifa regulada TUR vigente o con el precio de tu compañía en la <a href="calcular-factura-gas.html">calculadora de la factura del gas</a>.</p>'
        P[_k] = tuple(_l)

# --- Mejora (29/11/2026, 6:23), por Search Console («calculadora de luz», «calcular gasto luz», «consumo electrico»): portada con esas búsquedas en título, H1 y primer párrafo; consumo de electrodomésticos con calculadora del gasto de toda la casa ---
S['home_title'] = "Calculadora de luz: calcula tu gasto de luz y el precio de hoy | GastoLuz"
S['home_desc'] = "Calculadora de luz gratis: calcula el gasto de luz de tu casa y el consumo eléctrico de cada aparato, simula tu factura con el precio de la luz de hoy por horas (PVPC) y descubre cómo pagar menos."
S['home_h1'] = "Calculadora de luz: calcula tu gasto y tu consumo eléctrico"
S['home_intro'] = S['home_intro'].replace('<p class="lead">Descubre qué aparatos disparan tu factura, qué potencia necesitas contratar y cuánto puedes ahorrar. Cambia el precio del kWh por el de tu factura para un resultado exacto.</p>',
    '<p class="lead">Con estas calculadoras de luz puedes <b>calcular el gasto de luz</b> de tu casa y el <b>consumo eléctrico</b> de cada aparato, simular tu factura y saber a qué hora está más barata la luz hoy. Empieza por la que necesites: <a href="calcular-factura-luz.html">calcular la factura de la luz</a>, <a href="consumo-electrodomesticos.html">calcular el consumo de tus electrodomésticos y de toda la casa</a> o ver el <a href="precio-luz-hoy.html">precio de la luz hoy por horas</a>. Cambia el precio del kWh por el de tu factura para un resultado exacto.</p>', 1)
S['home_faq'] = [("¿Cómo calculo el gasto de luz de un aparato?", "Multiplica su potencia en vatios por las horas que lo usas y divide entre 1.000: son los kWh. Multiplica los kWh por el precio del kWh de tu factura. Un radiador de 1.500 W durante 4 horas gasta 6 kWh, unos 0,90 € a 0,15 €/kWh."),
                 ("¿Cuánto consumo eléctrico es normal en una casa?", "Un hogar medio en España gasta entre 250 y 300 kWh al mes, algo más en invierno si se calienta con electricidad. Con la calculadora de consumo de toda la casa puedes ver qué aparatos se llevan la mayor parte."),
                 ("¿Cómo sé cuánto voy a pagar de luz este mes?", "Usa la calculadora de la factura: pon tu potencia contratada, los kWh del mes y el precio del kWh, y te da el total con el impuesto eléctrico, el alquiler del contador y el IVA.")]
S['tools'] = [(t[0], "Consumo eléctrico de electrodomésticos", "Cuánto gasta al mes cada aparato y toda tu casa.", t[3]) if t[0] == "consumo-electrodomesticos" else t for t in S['tools']]
_CASA = [("Frigorífico (consumo real)", 50, 24), ("Iluminación LED de la casa", 80, 5), ("Televisor", 100, 4), ("Router wifi", 10, 24), ("Ordenador o portátil", 60, 4),
         ("Lavadora (1 lavado al día de media)", 900, 0.6), ("Lavavajillas", 1500, 0.7), ("Horno", 2000, 0.3), ("Vitrocerámica o inducción", 1500, 1), ("Microondas", 1000, 0.2),
         ("Termo eléctrico", 1500, 2.5), ("Secadora", 2500, 0), ("Radiador o calefactor", 1500, 0), ("Aire acondicionado", 1000, 0)]
_casa = "".join(f'<label class="chk"><span>{n}</span><input type="number" class="cw" style="width:74px" value="{w}" aria-label="Vatios de {n}"> W <input type="number" class="ch" style="width:62px" value="{h}" step="0.1" aria-label="Horas al día de {n}"> h</label>' for n, w, h in _CASA)
for _k, _t in enumerate(P):
    if _t[0] == "consumo-electrodomesticos":
        _l = list(_t)
        _l[1] = "Consumo eléctrico de electrodomésticos: calcular el gasto de luz de cada aparato y de tu casa | GastoLuz"
        _l[2] = "Calcula el consumo eléctrico y el gasto de luz de cada electrodoméstico y de toda tu casa: kWh y euros al día, al mes y al año del frigorífico, horno, lavadora, termo, secadora o radiador."
        _l[3] = _l[3].replace('<p>Para los que más gastan tenemos', '<h2>Calcula el gasto de luz de toda tu casa</h2><p>Escribe la potencia y las horas al día de cada aparato (pon 0 horas en los que no tengas). Sumamos el consumo eléctrico de todos y sabrás cuánto pagas al mes en energía y qué aparatos se llevan la mayor parte.</p><div class="card">' + _casa + '<div class="row"><div><label for="pc">Precio kWh (€)</label><input id="pc" inputmode="decimal" value="0,15"></div></div><button onclick="casa()">Calcular el gasto de la casa</button><div class="res" id="r2" aria-live="polite"></div></div><p class="note">El frigorífico ya va con su consumo real (unos 50 W de media encendido todo el día). Para comparar con tu factura, suma también el término de potencia y los impuestos en la <a href="calcular-factura-luz.html">calculadora de la factura de la luz</a>.</p><p>Para los que más gastan tenemos', 1)
        _l[4] = list(_l[4]) + [("¿Cuánto consumo eléctrico tiene una casa al mes?", "Un piso con frigorífico, luces, televisor, lavadora, lavavajillas, cocina eléctrica y termo gasta unos 250-350 kWh al mes, de 40 a 55 € solo en energía con el kWh a 0,15 €. Si se calienta con radiadores eléctricos, en invierno puede duplicarse.")]
        _l[6] = _l[6] + """
function casa(){const W=[...document.querySelectorAll('.cw')],Hh=[...document.querySelectorAll('.ch')],p=v('pc');const it=[];let t=0;
W.forEach((w,i)=>{const k=(parseFloat(String(w.value).replace(',','.'))||0)*(parseFloat(String(Hh[i].value).replace(',','.'))||0)/1000*30.4;if(k>0){it.push([w.closest('label').querySelector('span').textContent,k]);t+=k;}});
if(t<=0){show('r2','Escribe la potencia y las horas de al menos un aparato.');return;}it.sort((a,b)=>b[1]-a[1]);
show('r2','Tu casa gasta en energía:<b class="big">'+eur(t*p)+' al mes</b>'+nf(t,0)+' kWh al mes · '+nf(t*12,0)+' kWh y <b>'+eur(t*p*12)+'</b> al año<br>Los que más gastan: '+it.slice(0,3).map(x=>x[0]+' ('+nf(x[1],0)+' kWh, '+nf(x[1]/t*100,0)+' %)').join(' · '));}
document.querySelectorAll('.cw,.ch,#pc').forEach(x=>x.addEventListener('input',()=>casa()));casa();"""
        P[_k] = tuple(_l)
S['home_intro'] = S['home_intro'].replace('<a href="estufa-butano-vs-electrica.html">Butano o eléctrica</a>', '<a href="calcular-factura-gas.html">Factura del gas</a>', 1)

# --- Nueva (29/11/2026, 13:23): consumo del lavavajillas por programa (eco, auto, intensivo, rápido), agua, comparación con fregar a mano y el PVPC por horas de pvpc.json ---
S['tools'].insert(6, ("consumo-lavavajillas", "¿Cuánto gasta un lavavajillas?", "Coste de cada lavado en luz y agua según el programa y la hora, y si sale más barato que fregar a mano.", "Lavavajillas"))
S['aff']["consumo-lavavajillas"] = amz("lavavajillas 60 cm clase B", "Lavavajillas eficientes") + amz("pastillas lavavajillas todo en 1", "Pastillas para lavavajillas") + amz("enchufe inteligente programable", "Enchufes programables")
P.append(("consumo-lavavajillas", "¿Cuánto gasta un lavavajillas? Coste por lavado, programa eco y fregar a mano | GastoLuz",
"Calcula cuánto cuesta poner el lavavajillas en luz y agua según el programa (eco, auto, intensivo o rápido) y la hora, al mes y al año, y si sale más barato que fregar a mano.",
"""<p class="lead">Elige el programa, cuántas veces lo pones a la semana y a qué hora. Verás lo que cuesta cada lavado en luz y agua, a qué hora sale más barato hoy con la tarifa regulada y cuánto te costaría fregar lo mismo a mano.</p>
<div class="card"><div class="row"><div><label for="pg">Programa (lavavajillas de 12-14 servicios)</label><select id="pg"><option value="0.75|9.5|3.5" selected>Eco 45-50 °C</option><option value="1.0|11|2.5">Automático 45-65 °C</option><option value="1.5|14|2.5">Intensivo 65-70 °C</option><option value="0.9|10|1">Rápido 1 hora a 45 °C</option><option value="0.7|9|0.5">Express 30 minutos</option><option value="0.65|8|1.5">Media carga</option></select></div>
<div><label for="kw">Consumo por lavado (kWh)</label><input id="kw" inputmode="decimal" value="0,75"></div>
<div><label for="ag">Agua por lavado (litros)</label><input id="ag" inputmode="decimal" value="9,5"></div>
<div><label for="du">Duración (horas)</label><input id="du" inputmode="decimal" value="3,5"></div>
<div><label for="ls">Lavados por semana</label><input id="ls" inputmode="decimal" value="5"></div>
<div><label for="ho">Hora a la que lo pones</label><select id="ho"></select></div>
<div><label for="pa">Precio del agua (€/m³)</label><input id="pa" inputmode="decimal" value="2"></div>
<div><label for="am">Litros si friegas lo mismo a mano</label><input id="am" inputmode="decimal" value="40"></div>
<div><label for="p">Precio de la luz (€/kWh con impuestos, si no usas el PVPC de hoy)</label><input id="p" inputmode="decimal" value="0,18"></div></div>
<p class="note" id="pn">Cargando el precio de la luz por horas de hoy…</p>
<button onclick="calc()">Calcular coste</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>Cuánto gasta el lavavajillas en cada programa</h2><p>El lavavajillas gasta casi toda la electricidad en <b>calentar el agua</b>, y lo hace dos veces: en el lavado principal y en el último aclarado, que es el que deja la vajilla caliente para que se seque. Por eso lo que más cambia la factura es la temperatura del programa, no su duración.</p>
<table><tr><th>Programa (13 servicios)</th><th>kWh por lavado</th><th>Agua</th><th>€ por lavado*</th><th>Al año (5 por semana)*</th></tr>
<tr><td>Eco 45-50 °C</td><td>0,75</td><td>9,5 l</td><td>0,15 €</td><td>40 €</td></tr><tr><td>Automático</td><td>1,0</td><td>11 l</td><td>0,20 €</td><td>53 €</td></tr>
<tr><td>Intensivo 70 °C</td><td>1,5</td><td>14 l</td><td>0,30 €</td><td>78 €</td></tr><tr><td>Rápido 1 hora</td><td>0,9</td><td>10 l</td><td>0,18 €</td><td>47 €</td></tr></table>
<p class="note">* Luz a 0,18 €/kWh con impuestos y agua a 2 €/m³. Son valores típicos de un aparato moderno: el de tu modelo viene en la etiqueta energética, que indica el consumo del programa <b>Eco</b> en kWh por cada 100 ciclos (divide entre 100) y los litros por ciclo. Un lavavajillas de hace 15 años puede gastar 1,3-1,5 kWh y 15-20 litros incluso en su programa económico.</p>
<h2>¿Lavavajillas o fregar a mano?</h2><p>Fregar a mano la vajilla de una comida familiar con el grifo abierto gasta fácilmente <b>40-100 litros</b> de agua, y buena parte caliente. Calentar 20 litros de agua de 15 a 40 °C con un termo eléctrico cuesta unos 0,58 kWh, casi lo mismo que un programa eco entero, que además solo usa unos 10 litros. Por eso, con el lavavajillas lleno, lo normal es que la máquina salga más barata y gaste mucha menos agua. A mano solo compensa con pocas piezas y fregando con la pila llena, no con el grifo corriendo.</p>
<p><b>Fórmula:</b> coste del lavado = kWh del programa × precio de la luz en las horas en que calienta + litros ÷ 1.000 × precio del m³. Con PVPC contamos la mitad del consumo en la primera media hora (lavado principal), el 40 % en la última (aclarado caliente) y el resto repartido. A mano: litros × precio del agua + la mitad de los litros calentados 25 °C (0,029 kWh por litro) con termo eléctrico.</p>
<p><b>Ejemplo:</b> 5 lavados a la semana en programa eco (0,75 kWh y 9,5 litros) puestos a las 21:00 con el kWh a 0,26 € cuestan 0,20 € de luz y 0,02 € de agua: 0,21 € por lavado y unos 56 € al año. Programándolo para que funcione de madrugada a 0,13 €/kWh, baja a unos 0,12 € por lavado y 30 € al año.</p>
<h2>Trucos para gastar menos</h2><ul><li>Usa el programa <b>Eco</b>: tarda más, pero gasta un 30-50 % menos que el intensivo.</li><li>Ponlo <b>lleno</b>: media carga gasta casi lo mismo que una completa.</li><li>No aclares los platos bajo el grifo antes de meterlos: basta con quitar los restos con una servilleta.</li><li>Si tienes PVPC, usa el inicio diferido para que funcione en las <a href="precio-luz-hoy.html">horas más baratas</a>.</li><li>Abre la puerta al terminar en vez de usar el secado extra.</li></ul>
<p>Compara con la <a href="consumo-lavadora.html">lavadora</a>, la <a href="consumo-secadora.html">secadora</a> y el resto de la casa en el <a href="consumo-electrodomesticos.html">consumo eléctrico de electrodomésticos</a>.</p>""",
[("¿Cuánto gasta un lavavajillas por lavado?", "Un lavavajillas moderno de 12-14 servicios gasta entre 0,7 y 1 kWh en los programas eco y automático: entre 13 y 18 céntimos de luz a 0,18 €/kWh, más unos 2 céntimos de agua. El programa intensivo puede llegar a 1,5 kWh."),
 ("¿Gasta más luz el lavavajillas o fregar a mano?", "Con el lavavajillas lleno y en programa eco, normalmente gasta menos: usa unos 10 litros de agua frente a 40 o más a mano, y calentar el agua para fregar a mano con termo eléctrico ya consume más de medio kWh."),
 ("¿Por qué el programa eco tarda tanto?", "Porque lava a menos temperatura (unos 45-50 °C) y lo compensa con más tiempo de remojo y acción del detergente. Al calentar menos el agua gasta bastante menos electricidad, aunque dure tres horas o más."),
 ("¿A qué hora es más barato poner el lavavajillas?", "Con la tarifa regulada (PVPC), de madrugada, los fines de semana y muchos días a mediodía. Programa el inicio diferido para la noche y evita de 19 a 22 h. Con tarifa de precio fijo da igual la hora.")],
"¿Cuánto gasta un lavavajillas?",
"""let HP=null;const hs=document.getElementById('ho');for(let i=0;i<24;i++)hs.add(new Option(String(i).padStart(2,'0')+':00',i));hs.value=21;
function prog(){const t=document.getElementById('pg').value.split('|');document.getElementById('kw').value=t[0].replace('.',',');document.getElementById('ag').value=t[1].replace('.',',');document.getElementById('du').value=t[2].replace('.',',');calc();}
document.getElementById('pg').addEventListener('change',prog);
function pm(h0,du){const ph=t=>HP[Math.floor(h0+t)%24];const a=ph(0),b=ph(Math.max(0,du-0.5));let s=0,w=0;for(let t=0;t<du;t+=0.25){s+=ph(t);w++;}const m=w?s/w:a;return (0.5*a+0.4*b+0.1*m)*1.0511269632*1.21;}
function calc(){const e=v('kw'),du=Math.max(0.25,v('du')),ls=v('ls'),h0=+hs.value,pa=v('pa'),ca=v('ag')/1000*pa;
if(e<=0){show('r','Escribe el consumo por lavado.');return;}
let pr=v('p'),txt='';if(HP){pr=pm(h0,du);let bh=0,bp=1e9,wh=0,wp=0;for(let h=0;h<24;h++){const x=pm(h,du);if(x<bp){bp=x;bh=h;}if(x>wp){wp=x;wh=h;}}
txt='<br>Hoy, la hora más barata para ponerlo es a las <b>'+String(bh).padStart(2,'0')+':00</b> ('+eur(e*bp)+' de luz) y la más cara a las '+String(wh).padStart(2,'0')+':00 ('+eur(e*wp)+').';}
const cl=e*pr,c=cl+ca,pf=HP?(pr):v('p'),am=v('am'),cm=am/1000*pa+am/2*0.029*pf;
show('r','Coste por lavado:<b class="big">'+eur(c)+'</b>Luz: '+eur(cl)+' ('+nf(e,2)+' kWh a '+nf(pr,3)+' €/kWh'+(HP?', PVPC de hoy desde las '+String(h0).padStart(2,'0')+':00 con impuestos':'')+') · Agua: '+eur(ca)+'<br>Al mes: <b>'+eur(c*ls*52/12)+'</b> · Al año: <b>'+eur(c*ls*52)+'</b> ('+nf(e*ls*52,0)+' kWh y '+nf(v('ag')*ls*52/1000,1)+' m³ de agua)<br>Fregando lo mismo a mano ('+nf(am,0)+' litros, la mitad calientes con termo eléctrico): '+eur(cm)+' por vez, '+eur(cm*ls*52)+' al año · '+(cm>c?'el lavavajillas te ahorra <b>'+eur((cm-c)*ls*52)+'</b> al año':'a mano te sale <b>'+eur((c-cm)*ls*52)+'</b> más barato al año')+txt);}
document.querySelectorAll('.card input,#ho').forEach(x=>x.addEventListener(x.tagName=='SELECT'?'change':'input',()=>calc()));
fetch('pvpc.json',{cache:'no-store'}).then(r=>r.json()).then(j=>{const k=Object.keys(j.dias).sort(),d=new Date(),t=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'),H=j.dias[t]||j.dias[k[k.length-1]];if(!H||H.length<24)throw 0;HP=[];H.forEach(x=>{HP[x[0]]=x[1];});
document.getElementById('pn').innerHTML='Precio: tarifa regulada (PVPC) de Red Eléctrica hora a hora'+(j.dias[t]?' de hoy':' del último día disponible')+', con impuesto eléctrico e IVA. Si tienes una tarifa de precio fijo, escribe tu precio arriba y pulsa <a href="#" onclick="HP=null;calc();return false">usar mi precio fijo</a>.';calc();}).catch(()=>{document.getElementById('pn').textContent='Usamos el precio que escribas: pon el de tu factura (término de energía con impuestos).';calc();});
calc();"""))
for _k, _t in enumerate(P):
    if _t[0] in ("consumo-lavadora", "consumo-electrodomesticos", "consumo-secadora"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿Y el lavavajillas? Calcula <a href="consumo-lavavajillas.html">cuánto gasta cada lavado</a> según el programa y la hora, y si te sale más barato que fregar a mano.</p>'
        P[_k] = tuple(_l)

# --- Mejora (29/11/2026, 13:23), por Search Console («calcular gasto luz», posición 86): calcular la factura con «gasto de luz al mes» en título, H1 y entradilla, sección para estimar los kWh si no los sabes y FAQ ---
for _k, _t in enumerate(P):
    if _t[0] == "calcular-factura-luz":
        _l = list(_t)
        _l[1] = "Calcular factura de la luz y gasto de luz al mes: simulador 2027 | GastoLuz"
        _l[2] = "Calcula tu gasto de luz al mes y la factura de la luz paso a paso: potencia, energía, bono social, impuesto eléctrico, contador e IVA. Si no sabes tus kWh, te ayudamos a estimarlos."
        _l[3] = _l[3].replace('<p class="lead">Copia los datos de tu contrato o de tu última factura y verás el recibo desglosado línea a línea, como lo calcula tu compañía.',
            '<p class="lead">Calcula tu <b>gasto de luz al mes</b> y comprueba tu recibo: copia los datos de tu contrato o de tu última factura y verás la factura desglosada línea a línea, como la calcula tu compañía. Si no sabes cuántos kWh gastas, más abajo te explicamos cómo estimarlos.', 1)
        _l[3] = _l[3] + """<h2>¿No sabes cuántos kWh gastas al mes?</h2><p>El consumo viene en la factura («Consumo del periodo» o «Energía consumida») y en el área de clientes de tu distribuidora, que guarda las lecturas del contador digital hora a hora. Si aún no tienes factura (piso nuevo, alquiler), puedes estimarlo sumando lo que gastan tus aparatos en la <a href="consumo-electrodomesticos.html">calculadora del consumo eléctrico de toda la casa</a> y poner ese total aquí.</p>
<table><tr><th>Tipo de vivienda (sin calefacción eléctrica)</th><th>Consumo orientativo al mes</th></tr>
<tr><td>Una persona, cocina eléctrica, sin termo eléctrico</td><td>100-150 kWh</td></tr><tr><td>Dos personas, cocina eléctrica</td><td>150-250 kWh</td></tr>
<tr><td>Familia de 3-4 personas con termo eléctrico</td><td>300-450 kWh</td></tr><tr><td>Con radiadores eléctricos en invierno</td><td>se puede duplicar</td></tr></table>
<p class="note">Valores orientativos: dependen mucho de los aparatos, del termo y de cuántas horas estáis en casa. Lo más fiable es tu propia lectura o la suma de tus aparatos.</p>
<p><b>Ejemplo del gasto de luz al mes:</b> con 4,6 kW de potencia, 250 kWh al mes y el kWh a 0,13 €, la energía son 32,50 €, la potencia unos 19 €, y con el bono social, el impuesto eléctrico, el contador y el IVA el recibo queda en unos 68 € al mes. Pon tus datos arriba para el cálculo exacto. Si tienes tarifa regulada, consulta el <a href="precio-luz-hoy.html">precio de la luz de hoy por horas</a> para saber cuándo gastar.</p>"""
        _l[4] = list(_l[4]) + [("¿Cómo calculo mi gasto de luz al mes?", "Suma el término de potencia (kW contratados × días × precio por kW y día), el de energía (kWh consumidos × precio del kWh) y la financiación del bono social; aplica el impuesto eléctrico (5,11 %), añade el alquiler del contador y súmale el 21 % de IVA. La calculadora lo hace por ti con los datos de tu factura."),
                               ("¿Cuánto se paga de luz al mes en un piso?", "Depende de la potencia y del consumo: un piso de dos personas con 4,6 kW y 200-250 kWh al mes con el kWh a 0,13-0,15 € paga entre 60 y 75 € al mes con impuestos. Con calefacción eléctrica en invierno, el doble o más.")]
        P[_k] = tuple(_l)

# --- Nueva (29/11/2026, 21:23): ¿compensa una batería para las placas solares? Ahorro al año y amortización con tus excedentes, consumo nocturno y compensación ---
S['tools'].insert(7, ("bateria-placas-solares", "¿Compensa una batería para placas solares?", "Ahorro al año y años de amortización con tus excedentes, tu consumo de noche y la compensación que te pagan.", ""))
S['aff']["bateria-placas-solares"] = amz("bateria litio 48v 5kwh lifepo4", "Baterías LiFePO4 de 5 kWh") + amz("enchufe medidor consumo", "Enchufes medidores de consumo") + CNMC
P.append(("bateria-placas-solares", "¿Compensa poner batería a las placas solares? Calculadora de ahorro y amortización | GastoLuz",
"Calcula si te compensa una batería para tu instalación de placas solares: kWh que guardas cada día, ahorro real al año descontando la compensación de excedentes que pierdes, años de amortización y vida útil.",
"""<p class="lead">Una batería guarda los excedentes del mediodía para usarlos por la noche. Pon cuánto te sobra, cuánto gastas sin sol y lo que cuesta la batería instalada: te mostramos cuánto ahorrarías y en cuántos años se paga.</p>
<div class="card"><div class="row"><div><label for="ex">Excedentes que viertes a la red (kWh al día)</label><input id="ex" inputmode="decimal" value="6"></div>
<div><label for="cn">Consumo cuando no hay sol (kWh al día)</label><input id="cn" inputmode="decimal" value="5"></div>
<div><label for="cap">Capacidad útil de la batería (kWh)</label><input id="cap" inputmode="decimal" value="5"></div>
<div><label for="ef">Rendimiento de carga y descarga (%)</label><input id="ef" inputmode="decimal" value="90"></div>
<div><label for="pl">Precio de la luz que dejas de comprar (€/kWh con impuestos)</label><input id="pl" inputmode="decimal" value="0,18"></div>
<div><label for="pc">Compensación de excedentes (€/kWh)</label><input id="pc" inputmode="decimal" value="0,06"></div>
<div><label for="dd">Días al año con excedentes suficientes (%)</label><input id="dd" inputmode="decimal" value="75"></div>
<div><label for="pb">Precio de la batería instalada (€)</label><input id="pb" inputmode="decimal" value="4000"></div>
<div><label for="vu">Vida útil (años)</label><input id="vu" inputmode="decimal" value="12"></div></div>
<p class="note">Los excedentes y el consumo nocturno los ves en la app de tu inversor o en el área de clientes de tu distribuidora (energía vertida y consumida por horas). Usa una media anual, no un día de julio.</p>
<button onclick="calc()">Calcular</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>Cómo se calcula el ahorro real</h2><p>Sin batería, cada kWh que te sobra se vierte a la red y tu comercializadora te lo descuenta a precio de <b>compensación</b>, que suele ser bastante más bajo que lo que pagas por la luz. Con batería, ese kWh se guarda y por la noche evitas comprar uno a precio completo. Por eso <b>lo que ahorras no es el precio de la luz</b>, sino la diferencia entre lo que te costaría comprarlo y lo que te habrían pagado por verterlo, menos lo que se pierde al cargar y descargar.</p>
<p><b>Fórmula:</b> kWh guardados al día = el menor de excedentes, capacidad útil y consumo nocturno ÷ rendimiento. Ahorro diario = kWh guardados × rendimiento × precio de la luz − kWh guardados × compensación. Ahorro anual = ahorro diario × 365 × % de días con excedentes. Amortización = precio de la batería ÷ ahorro anual.</p>
<p><b>Ejemplo:</b> con 6 kWh de excedentes, 5 kWh de consumo nocturno y una batería de 5 kWh útiles con un 90 % de rendimiento, cada día guardas 5 kWh y recuperas 4,5. A 0,18 €/kWh son 0,81 €, pero pierdes 0,30 € de compensación (5 × 0,06 €): ahorras 0,51 € al día. Con excedentes el 75 % de los días, unos <b>140 € al año</b>. Si la batería cuesta 4.000 € instalada, tardaría más de 28 años en pagarse, más de lo que dura. A 2.500 € serían unos 18 años.</p>
<h2>Cuándo sí compensa</h2><ul><li>Si tu <b>compensación es muy baja</b> o ya compensas todo el término de energía y los excedentes se pierden: entonces cada kWh guardado vale el precio completo de la luz (pon 0 en compensación).</li>
<li>Si consumes mucho por la noche: <a href="coste-cargar-coche-electrico.html">coche eléctrico</a>, <a href="consumo-aerotermia.html">aerotermia</a> o teletrabajo hasta tarde.</li>
<li>Si la batería es barata por kWh y su garantía cubre al menos 6.000 ciclos o 10 años.</li>
<li>En casas aisladas sin red, donde no hay alternativa.</li></ul>
<p>Antes de comprar, compara con una <b>batería virtual</b>: algunas comercializadoras guardan en euros los excedentes que no puedes compensar en el mes, a cambio de una cuota. No da luz si hay un apagón, pero no cuesta miles de euros. Y si aún no tienes placas, empieza por la <a href="calculadora-placas-solares.html">calculadora de placas solares</a>; si tienes PVPC, mira el <a href="precio-luz-hoy.html">precio de la luz por horas de hoy</a> para saber cuánto cuesta la noche.</p>""",
[("¿Merece la pena una batería para placas solares?", "Solo en algunos casos. Con precios de 600-900 € por kWh instalado y una compensación de excedentes de 5-8 céntimos, una batería doméstica suele tardar más de 15 años en amortizarse. Compensa más si tus excedentes no se compensan, si consumes mucho de noche o si la batería es barata."),
 ("¿Qué capacidad de batería necesito?", "La que cubra tu consumo de noche sin pasarte de tus excedentes. Si por la noche gastas 4-5 kWh y te sobran 6, una batería de 5 kWh útiles es suficiente; una mayor se quedaría medio vacía muchos días, sobre todo en invierno."),
 ("¿Cuánto dura una batería de placas solares?", "Las de litio ferrofosfato (LiFePO4) suelen garantizar entre 6.000 y 10.000 ciclos o 10 años, conservando alrededor del 70-80 % de la capacidad. Con un ciclo al día son entre 10 y 15 años de uso."),
 ("¿Qué es mejor, batería física o batería virtual?", "La virtual no cuesta inversión y aprovecha los excedentes que no puedes compensar en el mes, pero no te da luz en un apagón y depende de la comercializadora. La física sí guarda energía real, pero cuesta miles de euros y rara vez se paga antes de 15 años si ya compensas los excedentes.")],
"¿Compensa una batería para placas solares?",
"""function calc(){const ex=v('ex'),cn=v('cn'),cap=v('cap'),ef=Math.min(100,Math.max(1,v('ef')))/100,pl=v('pl'),pc=v('pc'),dd=Math.min(100,v('dd'))/100,pb=v('pb'),vu=v('vu');
const g=Math.max(0,Math.min(ex,cap,cn/ef)),ad=g*ef*pl-g*pc,an=ad*365*dd;
if(g<=0){show('r','Escribe tus excedentes, tu consumo sin sol y la capacidad de la batería.');return;}
let h='Ahorro al año con la batería:<b class="big">'+eur(an)+'</b>Cada día guardas '+nf(g,1)+' kWh y usas '+nf(g*ef,1)+' kWh por la noche: ahorras '+eur(g*ef*pl)+' en luz, pero dejas de cobrar '+eur(g*pc)+' de compensación ('+eur(ad)+' netos al día).';
if(an<=0)h+='<br>Con estos precios <b>la batería no ahorra</b>: te pagan por los excedentes casi lo mismo que cuesta la luz que recuperas.';
else{const am=pb/an;h+='<br>Se amortiza en <b>'+(am>99?'más de 99':nf(am,1))+' años</b>'+(am<=vu?', antes de los '+nf(vu,0)+' años de vida útil: en ese tiempo ganarías '+eur(an*vu-pb)+'.':', más de los '+nf(vu,0)+' años que dura: con estas cifras <b>no compensa</b> (en su vida útil ahorraría '+eur(an*vu)+' de los '+eur(pb)+' que cuesta).');
const mx=an*vu;h+='<br>Para pagarse en su vida útil, la batería debería costar como mucho '+eur(mx)+' ('+eur(cap>0?mx/cap:0)+' por kWh útil).';}
if(cap>g+0.05)h+='<br>Tu batería es más grande de lo que llenas: con '+nf(g,1)+' kWh útiles te bastaría.';
show('r',h);}
document.querySelectorAll('.card input').forEach(x=>x.addEventListener('input',()=>calc()));calc();"""))
for _k, _t in enumerate(P):
    if _t[0] in ("calculadora-placas-solares", "coste-cargar-coche-electrico", "pvpc-o-tarifa-fija"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿Tienes placas o vas a ponerlas? Calcula si te <a href="bateria-placas-solares.html">compensa añadir una batería</a>: ahorro real al año descontando la compensación de excedentes y años de amortización.</p>'
        P[_k] = tuple(_l)

# --- Mejora (29/11/2026, 21:23): aire acondicionado (página con poco texto): resultado al cargar y al escribir, consumo por frigorías en frío y en calor, comparación con radiador y FAQ ---
for _k, _t in enumerate(P):
    if _t[0] == "coste-aire-acondicionado":
        _l = list(_t)
        _l[1] = "¿Cuánto gasta un aire acondicionado al mes? En frío y en calor (bomba de calor) | GastoLuz"
        _l[2] = "¿Cuánto gasta un aire acondicionado? Calcula el coste por hora, al día y al mes en verano y para calentar en invierno según frigorías, eficiencia (SEER/SCOP) y precio de la luz, y compáralo con un radiador."
        _l[3] = _l[3] + """<h2>Consumo según las frigorías del equipo</h2><p>Las frigorías indican la potencia de frío (1.000 frigorías = 1,163 kW). Para saber lo que <b>consume</b> hay que dividirla entre la eficiencia: un equipo de 3.000 frigorías (3,5 kW de frío) con un EER de 3,5 consume 1 kW eléctrico a plena potencia.</p>
<table><tr><th>Equipo</th><th>Para unos</th><th>Consumo a plena potencia*</th><th>Coste por hora real**</th></tr>
<tr><td>2.250 frigorías</td><td>15-20 m²</td><td>0,75 kW</td><td>0,07 €</td></tr><tr><td>3.000 frigorías</td><td>20-30 m²</td><td>1 kW</td><td>0,09 €</td></tr>
<tr><td>4.500 frigorías</td><td>30-45 m²</td><td>1,5 kW</td><td>0,14 €</td></tr><tr><td>6.000 frigorías</td><td>45-60 m²</td><td>2 kW</td><td>0,18 €</td></tr></table>
<p class="note">* Con eficiencia 3,5. ** Con una carga media del 60 % y el kWh a 0,15 €. En invierno, en modo calor, los valores son parecidos con un SCOP de 3,5.</p>
<p><b>Ejemplo en invierno:</b> calentar el salón con un split de 3.000 frigorías 5 horas al día cuesta unos 0,45 € diarios, unos 14 € al mes. Un radiador eléctrico dando el mismo calor gastaría unos 48 € al mes: compáralo con la <a href="coste-calefaccion-electrica.html">calculadora de calefacción eléctrica</a> o, si tienes la casa entera con bomba de calor por agua, con la de <a href="consumo-aerotermia.html">aerotermia</a>.</p>"""
        _l[4] = list(_l[4]) + [("¿Cuánto gasta un aire acondicionado al mes en invierno?", "Un split de 3.000 frigorías con SCOP de 3,5 encendido 5 horas al día gasta unos 3 kWh diarios con el termostato a 20-21 °C: alrededor de 14 € al mes con el kWh a 0,15 €. Mucho menos que un radiador eléctrico que dé el mismo calor."),
                               ("¿Gasta más el aire en frío o en calor?", "En calor suele gastar algo más, porque la diferencia entre la temperatura de la calle y la de casa es mayor en invierno y el rendimiento baja con el frío intenso. Aun así, sigue siendo la forma eléctrica más barata de calentar.")]
        _l[6] = _l[6] + "\ndocument.querySelectorAll('.card input').forEach(x=>x.addEventListener('input',()=>calc()));calc();"
        P[_k] = tuple(_l)

# --- Nueva (30/11/2026, 6:23): ¿cuánto gasta la calefacción de gas al mes? Mismo modelo de demanda que aerotermia (m² × zona × aislamiento), termostato (+7 % por grado, IDAE), uso diario, caldera; TUR del BOE-A-2026-20389 (revisar el 1/1/2027 junto con TURG y consumo-aerotermia) ---
S['tools'].insert(3, ("consumo-calefaccion-gas", "¿Cuánto gasta la calefacción de gas?", "Coste al mes y al año de la caldera de gas según tu casa, tu zona y el termostato, con la tarifa regulada TUR.", "Calefacción de gas"))
S['aff']["consumo-calefaccion-gas"] = amz("termostato inteligente wifi calefaccion", "Termostatos programables") + amz("valvula termostatica radiador", "Válvulas termostáticas") + amz("burlete puerta", "Burletes para puertas y ventanas") + CNMC
P.append(("consumo-calefaccion-gas", "¿Cuánto gasta la calefacción de gas al mes? Calculadora con la tarifa TUR | GastoLuz",
"Calcula cuánto gasta la calefacción de gas natural al mes y al año en tu casa según los metros, la zona, el aislamiento, el termostato y tu caldera, con la tarifa regulada TUR vigente, y cuánto ahorras bajando un grado.",
"""<p class="lead">Pon los metros de tu casa, la zona, el aislamiento y a qué temperatura tienes el termostato. Calculamos cuántos kWh de gas gasta tu calefacción, cuánto pagas cada mes del invierno y al año con la tarifa regulada de gas (TUR) y cuánto te ahorras bajando un grado.</p>
<div class="card"><div class="row"><div><label for="m2">Superficie calefactada (m²)</label><input id="m2" inputmode="numeric" value="90"></div>
<div><label for="zo">Zona climática</label><select id="zo"><option value="0.6">Cálida: Málaga, Cádiz, Sevilla, Valencia, Alicante, Murcia</option><option value="1" selected>Media: Barcelona, Bilbao, A Coruña, Granada, Badajoz</option><option value="1.4">Fría: Madrid, Zaragoza, Valladolid, Pamplona</option><option value="1.8">Muy fría: Burgos, León, Soria, Ávila</option></select></div>
<div><label for="ai">Aislamiento de la vivienda</label><select id="ai"><option value="40">Bueno (construida desde 2007 o reformada)</option><option value="80" selected>Medio (años 80 a 2006)</option><option value="120">Malo (anterior a 1980, sin reformar)</option></select></div>
<div><label for="us">Horas de calefacción</label><select id="us"><option value="0.75">Solo por la tarde y la noche</option><option value="1" selected>Mañana y tarde-noche (lo habitual)</option><option value="1.2">Casi todo el día (teletrabajo, jubilados)</option></select></div>
<div><label for="tt">Temperatura del termostato (°C)</label><input id="tt" inputmode="decimal" value="20"></div>
<div><label for="ca">Tu caldera</label><select id="ca"><option value="0.95">De condensación</option><option value="0.88" selected>Estándar moderna</option><option value="0.8">Antigua (más de 15 años)</option></select></div>
<div><label for="ac">¿La caldera también calienta el agua?</label><select id="ac"><option value="1" selected>Sí, agua caliente y calefacción</option><option value="0">No, solo calefacción</option></select></div>
<div><label for="pe">Personas en casa</label><input id="pe" inputmode="numeric" value="3"></div>
<div><label for="ta">Tarifa de gas</label><select id="ta"><option value="t" selected>Tarifa regulada TUR (la elegimos por tu consumo)</option><option value="p">Mi tarifa del mercado libre</option></select></div>
<div><label for="pk">Tu precio del kWh de gas sin impuestos (€)</label><input id="pk" inputmode="decimal" value="0,065"></div>
<div><label for="pf">Tu término fijo (€ al mes sin impuestos)</label><input id="pf" inputmode="decimal" value="6"></div></div>
<p class="note">Los dos últimos campos solo se usan si eliges «mi tarifa». Precios de la TUR: los del BOE para el 1 de enero al 31 de marzo de 2027 (BOE-A-2026-27477), con el impuesto de hidrocarburos (0,00234 €/kWh) y el 21 % de IVA. No incluye el alquiler del contador (en torno a 1 € al mes en un piso).</p>
<button onclick="calc()">Calcular gasto de calefacción</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>Cómo calculamos el gasto de la calefacción de gas</h2><p>Primero estimamos el <b>calor que necesita tu casa</b> en todo el invierno: unos 80 kWh por m² y año en una vivienda media de clima templado, la mitad si está bien aislada y bastante más si es antigua, multiplicado por un factor según el frío de tu zona y las horas que la tienes encendida. Cada grado de más en el termostato sube el consumo en torno a un <b>7 %</b>, la cifra que usa el IDAE. Después lo dividimos entre el <b>rendimiento de la caldera</b> (de un 80 % en una antigua a un 95 % en una de condensación) para saber los kWh de gas, y le sumamos el agua caliente: unos 570 kWh de calor por persona y año (28 litros diarios a 60 °C, como en el Código Técnico de la Edificación).</p>
<p><b>Fórmula:</b> kWh de gas = (m² × kWh por m² de tu zona y aislamiento × horas × (1 + 0,07 × (termostato − 20)) + personas × 570) ÷ rendimiento. Coste = (término fijo × 12 + kWh × (precio del kWh + 0,00234 € de impuesto)) × 1,21 de IVA. El gasto de cada mes se reparte según el frío habitual: casi la cuarta parte de la calefacción del año se va en enero.</p>
<p><b>Ejemplo:</b> un piso de 90 m² en zona media, con aislamiento medio, el termostato a 20 °C, caldera estándar y agua caliente para 3 personas gasta unos <b>10.130 kWh de gas al año</b> (unos 880 m³). Con la TUR 2 son unos <b>831 € al año</b> con la TUR de enero de 2027: unos 160 € en enero, 137 € en diciembre y unos 21 € en un mes de verano, solo con el agua caliente. Con el termostato a 21 °C pagaría unos 41 € más al año.</p>
<table><tr><th>Vivienda (zona media, caldera estándar, 3 personas)</th><th>Gas al año</th><th>Coste al año con TUR</th><th>Enero</th></tr>
<tr><td>60 m², bien aislada</td><td>4.670 kWh</td><td>396 €</td><td>64 €</td></tr>
<tr><td>90 m², aislamiento medio</td><td>10.130 kWh</td><td>831 €</td><td>160 €</td></tr>
<tr><td>120 m², aislamiento medio</td><td>12.850 kWh</td><td>1.023 €</td><td>205 €</td></tr>
<tr><td>90 m², zona fría (Madrid)</td><td>13.400 kWh</td><td>1.061 €</td><td>215 €</td></tr></table>
<p class="note">Estimaciones con el uso habitual de mañana y tarde-noche a 20 °C. Si tienes tus facturas, el dato real son los kWh que pone en ellas: compruébalas con la <a href="calcular-factura-gas.html">calculadora de la factura del gas</a>.</p>
<h2>Cómo gastar menos en calefacción de gas</h2><ul><li><b>Baja un grado:</b> de 21 a 20 °C ahorras en torno a un 7 % de la calefacción. El IDAE recomienda 19-21 °C de día y 15-17 °C por la noche.</li>
<li>Pon <b>válvulas termostáticas</b> en los radiadores para no calentar habitaciones vacías y purga los radiadores al empezar el invierno.</li>
<li>Si tu caldera tiene más de 15 años, una de condensación gasta en torno a un 15 % menos: con el resultado verás cuánto supone en tu caso.</li>
<li>Revisa la tarifa: con menos de 5.000 kWh al año encaja la TUR 1 y, hasta 15.000, la TUR 2. Si estás en el mercado libre, compara tu precio con la TUR en la <a href="calcular-factura-gas.html">factura del gas</a>.</li></ul>
<p>¿Dudas entre seguir con gas o cambiar? Compara con la <a href="consumo-aerotermia.html">aerotermia</a>, con el <a href="coste-calefaccion-electrica.html">radiador eléctrico</a> o con la <a href="estufa-butano-vs-electrica.html">estufa de butano</a> para calentar una sola habitación.</p>""",
[("¿Cuánto gasta la calefacción de gas al mes?", "En un piso de 90 m² con aislamiento medio en clima templado, unos 120-150 € en diciembre y enero con la tarifa regulada TUR, contando también el agua caliente. En una zona fría como Madrid o en una casa mal aislada puede pasar de 190 € en enero; en una casa bien aislada, la mitad."),
 ("¿Cuántos kWh de gas gasta una casa al año?", "Un piso medio con calefacción y agua caliente de gas gasta entre 7.000 y 13.000 kWh al año según el clima y el aislamiento; si solo usa gas para el agua caliente y la cocina, entre 2.000 y 4.000 kWh. Un m³ de gas natural son unos 11,5 kWh."),
 ("¿Cuánto se ahorra bajando un grado la calefacción?", "En torno a un 7 % del consumo de calefacción por cada grado. En una casa que gasta 700 € al año en calefacción de gas son unos 50 € al año solo por pasar de 21 a 20 °C."),
 ("¿Es mejor dejar la calefacción de gas encendida todo el día?", "No suele compensar en casas con radiadores: es más barato programarla para las horas en que estás en casa y bajarla a 15-17 °C por la noche o cuando sales. Con suelo radiante, que tarda mucho en calentar, conviene mantener una temperatura más constante.")],
"¿Cuánto gasta la calefacción de gas?",
"""const TUR=[[5000,3.82,0.05792174,'TUR 1'],[15000,8.15,0.05582347,'TUR 2'],[50000,19.28,0.05238384,'TUR 3']],IEH=0.00234,MS=[['Octubre',4],['Noviembre',13],['Diciembre',20],['Enero',24],['Febrero',19],['Marzo',14],['Abril',6]];
const sv=id=>document.getElementById(id).value;
function tarifa(g){if(sv('ta')=='p')return [v('pf'),v('pk'),'tu tarifa'];const t=TUR.find(x=>g<=x[0])||TUR[2];return [t[1],t[2],t[3]];}
function anual(gc,ga){const g=gc+ga,t=tarifa(g);return (t[0]*12+g*(t[1]+IEH))*1.21;}
function calc(){const m2=v('m2'),tt=v('tt')||20,f=Math.max(0.3,1+0.07*(tt-20)),rd=+sv('ca'),acs=sv('ac')=='1'?Math.max(0,v('pe'))*570:0;
const cal=m2*(+sv('zo'))*(+sv('ai'))*(+sv('us'))*f,gc=cal/rd,ga=acs/rd,g=gc+ga;
if(g<=0){show('r','Escribe la superficie de la casa.');return;}
const t=tarifa(g),cy=anual(gc,ga),mes=k=>(t[0]+k*(t[1]+IEH))*1.21,ver=mes(ga/12);
let h='Tu calefacción de gas cuesta al año:<b class="big">'+eur(cy)+'</b>'+nf(Math.round(g/10)*10,0)+' kWh de gas (unos '+nf(Math.round(g/11.5/10)*10,0)+' m³): '+nf(Math.round(gc/10)*10,0)+' kWh de calefacción'+(ga>0?' y '+nf(Math.round(ga/10)*10,0)+' kWh de agua caliente':'')+', con '+t[2]+' ('+nf(t[1]*100,2)+' céntimos/kWh y '+nf(t[0],2)+' € al mes de término fijo, sin impuestos).';
h+='<table><tr><th>Mes</th><th>kWh de gas</th><th>Factura del mes</th></tr>'+MS.map(x=>{const k=gc*x[1]/100+ga/12;return '<tr><td>'+x[0]+'</td><td>'+nf(Math.round(k),0)+'</td><td>'+(x[0]=='Enero'?'<b>'+eur(mes(k))+'</b>':eur(mes(k)))+'</td></tr>';}).join('')+'<tr><td>Cada mes de mayo a septiembre</td><td>'+nf(Math.round(ga/12),0)+'</td><td>'+eur(ver)+'</td></tr></table>';
const kE=gc*0.24+ga/12;h+='En enero, la calefacción te cuesta unos <b>'+eur((kE*(t[1]+IEH))*1.21/31)+' al día</b> en gas.';
if(tt>15){const f1=Math.max(0.3,1+0.07*(tt-21)),a1=anual(cal/f*f1/rd,ga);h+='<br>Bajando el termostato a '+nf(tt-1,1)+' °C ahorrarías unos <b>'+eur(cy-a1)+' al año</b>.';}
if(rd<0.95){const ac=anual(cal/0.95,acs/0.95);h+=' Con una caldera de condensación pagarías '+eur(cy-ac)+' menos al año.';}
show('r',h);}
document.querySelectorAll('.card input,.card select').forEach(x=>x.addEventListener(x.tagName=='SELECT'?'change':'input',()=>calc()));
calc();"""))
for _k, _t in enumerate(P):
    if _t[0] in ("calcular-factura-gas", "consumo-aerotermia", "coste-calefaccion-electrica", "estufa-butano-vs-electrica"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿Tienes caldera de gas? Calcula <a href="consumo-calefaccion-gas.html">cuánto gasta la calefacción de gas al mes</a> en tu casa con la tarifa regulada TUR y cuánto ahorras bajando un grado.</p>'
        P[_k] = tuple(_l)
S['home_intro'] = S['home_intro'].replace('<a href="consumo-estufa-pellets.html">Estufa de pellets</a>', '<a href="consumo-calefaccion-gas.html">Calefacción de gas</a>', 1)

# --- Mejora (30/11/2026, 6:23): coste-ducha-termo (página con visitas; búsqueda «cuánto gasta un termo eléctrico al mes»): título, H1 y entradilla con esa consulta, pérdidas del termo en reposo en la calculadora y tabla del gasto al mes según las personas ---
for _k, _t in enumerate(P):
    if _t[0] == "coste-ducha-termo":
        _l = list(_t)
        _l[1] = "¿Cuánto gasta un termo eléctrico al mes? Coste de cada ducha en luz y agua | GastoLuz"
        _l[2] = "Calcula cuánto gasta tu termo eléctrico al mes y cuánto cuesta cada ducha en luz y agua según los minutos, el caudal, la época del año y el precio de la luz de hoy, con las pérdidas del termo incluidas."
        _l[5] = "¿Cuánto gasta un termo eléctrico al mes?"
        _l[3] = _l[3].replace('<p class="lead">Calcula lo que pagas en luz y agua por cada ducha y al mes.',
            '<p class="lead">Calcula cuánto gasta tu <b>termo eléctrico al mes</b> y lo que pagas en luz y agua por cada ducha, con las pérdidas del termo incluidas.', 1)
        _l[3] = _l[3].replace('<div><label for="n">Duchas al mes (toda la casa)</label><input id="n" inputmode="numeric" value="90"></div></div>',
            '<div><label for="n">Duchas al mes (toda la casa)</label><input id="n" inputmode="numeric" value="90"></div>\n<div><label for="pt">Pérdidas del termo en reposo (kWh al día)</label><select id="pt"><option value="0.7">Termo de 50 litros (unos 0,7 kWh)</option><option value="1" selected>Termo de 80 litros (unos 1 kWh)</option><option value="1.2">Termo de 100 litros (unos 1,2 kWh)</option><option value="1.6">Termo antiguo o mal aislado (1,6 kWh)</option><option value="0">No contar las pérdidas</option></select></div></div>', 1)
        _l[3] = _l[3] + """<h2>Cuánto gasta un termo eléctrico al mes según las personas</h2><p>El termo gasta en dos cosas: en <b>calentar el agua que usas</b>, sobre todo en la ducha, y en <b>mantenerla caliente</b> todo el día aunque no la uses (las pérdidas en reposo, que vienen en la etiqueta energética del aparato). Con duchas diarias de 8 minutos a 38 °C y una alcachofa de 9 litros por minuto:</p>
<table><tr><th>Casa</th><th>kWh al mes en invierno</th><th>€ al mes en invierno*</th><th>€ al mes en verano*</th></tr>
<tr><td>1 persona, termo de 50 l</td><td>104</td><td>19 €</td><td>13 €</td></tr><tr><td>2 personas, termo de 80 l</td><td>196</td><td>35 €</td><td>25 €</td></tr>
<tr><td>3 personas, termo de 80 l</td><td>278</td><td>50 €</td><td>34 €</td></tr><tr><td>4 personas, termo de 100 l</td><td>367</td><td>66 €</td><td>45 €</td></tr></table>
<p class="note">* Solo luz, a 0,18 €/kWh con impuestos, con el agua de la red a 10 °C en invierno y 20 °C en verano, un rendimiento del 85 % y las pérdidas en reposo del termo. Fregar a mano o lavar con agua caliente lo sube algo más.</p>
<p>Si tienes tarifa regulada, programar el termo para que caliente de madrugada puede bajar la factura del agua caliente casi a la mitad: la calculadora te lo enseña con el PVPC de hoy. Y si tienes caldera de gas en vez de termo, mira <a href="consumo-calefaccion-gas.html">cuánto gasta la calefacción de gas</a> con el agua caliente incluida.</p>"""
        _l[4] = [x if x[0] != "¿Cuánto gasta un termo eléctrico al mes?" else ("¿Cuánto gasta un termo eléctrico al mes?", "Para una casa de 3 personas que se duchan a diario, unos 280 kWh al mes en invierno contando las pérdidas del termo: alrededor de 50 € de luz a 0,18 €/kWh, y unos 34 € en verano, cuando el agua entra menos fría. Una persona sola con un termo de 50 litros paga unos 13-19 € al mes.") for x in _l[4]]
        _l[6] = _l[6].replace("let h='Coste por ducha:<b class=\"big\">'+eur(t)+'</b>Luz: '+eur(cl)+' ('+nf(kwh,2)+' kWh a '+nf(pr,3)+' €/kWh'+(HM?', PVPC de hoy':'')+') · Agua: '+eur(ca)+' ('+nf(l,0)+' L)<br>Al mes: <b>'+eur(t*n)+'</b> ('+eur(cl*n)+' de luz) · Al año: '+eur(t*n*12);",
            "const pt=parseFloat(document.getElementById('pt').value)||0,tm=(kwh*n+pt*30)*pr;let h='Coste por ducha:<b class=\"big\">'+eur(t)+'</b>Luz: '+eur(cl)+' ('+nf(kwh,2)+' kWh a '+nf(pr,3)+' €/kWh'+(HM?', PVPC de hoy':'')+') · Agua: '+eur(ca)+' ('+nf(l,0)+' L)<br>Duchas al mes: <b>'+eur(t*n)+'</b> ('+eur(cl*n)+' de luz) · Al año: '+eur(t*n*12)+'<br>Tu termo eléctrico gasta al mes: <b>'+eur(tm)+' de luz</b> ('+nf(kwh*n+pt*30,0)+' kWh: '+nf(kwh*n,0)+' en duchas'+(pt?' y '+nf(pt*30,0)+' en mantener el agua caliente':'')+').';", 1)
        assert "Tu termo eléctrico gasta al mes" in _l[6]
        _l[6] = _l[6] + "\ndocument.getElementById('pt').addEventListener('change',()=>calc());"
        P[_k] = tuple(_l)

# --- Nueva (01/12/2026, 6:23): ¿cuál es la calefacción más barata? Comparador de todos los sistemas con los mismos precios que las páginas hermanas:
#     bombona 19,55 € (BOE-A-2026-23896, revisar el tercer martes de enero de 2027), pellets 5,92 €/saco (AVEBIOM jul-sep 2026), gas TUR 2 (BOE-A-2026-20389, revisar el 1/1/2027) y luz PVPC de hoy ---
S['tools'].insert(2, ("calefaccion-mas-barata", "¿Cuál es la calefacción más barata?", "Bomba de calor, gas, pellets, butano o radiador: cuánto cuesta cada una al mes para calentar tu casa o una habitación.", "Calefacción más barata"))
S['aff']["calefaccion-mas-barata"] = amz("termostato inteligente wifi calefaccion", "Termostatos programables") + amz("burlete puerta", "Burletes para puertas y ventanas") + amz("termometro higrometro digital", "Termómetros de habitación") + amz("detector monoxido de carbono", "Detectores de monóxido de carbono")
P.append(("calefaccion-mas-barata", "¿Cuál es la calefacción más barata? Comparador de coste al mes 2027 | GastoLuz",
"¿Qué calefacción gasta menos? Compara al momento lo que cuesta calentar tu casa o una habitación con bomba de calor, aerotermia, gas, pellets, butano o radiador eléctrico, con el precio de la luz de hoy.",
"""<p class="lead">Pon los metros que quieres calentar y cuántas horas enciendes la calefacción. Sabrás <b>cuál es la calefacción más barata</b> para ti y cuánto cuesta cada sistema al día, al mes y en todo el invierno: bomba de calor (aire acondicionado), aerotermia, caldera de gas, estufa de pellets, estufa de butano y radiador eléctrico, con el precio de la luz de hoy.</p>
<div class="card"><div class="row"><div><label for="m2">Metros cuadrados a calentar</label><input id="m2" inputmode="numeric" value="25"></div>
<div><label for="h">Horas al día encendida</label><input id="h" inputmode="decimal" value="5"></div>
<div><label for="zo">Zona climática</label><select id="zo"><option value="0.8">Cálida: Málaga, Sevilla, Valencia, Murcia</option><option value="1" selected>Media: Barcelona, Bilbao, A Coruña, Granada</option><option value="1.2">Fría: Madrid, Zaragoza, Valladolid</option><option value="1.4">Muy fría: Burgos, León, Soria</option></select></div>
<div><label for="ai">Aislamiento</label><select id="ai"><option value="0.75">Bueno (desde 2007 o reformada)</option><option value="1" selected>Medio (años 80 a 2006)</option><option value="1.3">Malo (antes de 1980, sin reformar)</option></select></div>
<div><label for="d">Días de calefacción en el invierno</label><input id="d" inputmode="numeric" value="120"></div>
<div><label for="p">Precio de la luz (€/kWh, con impuestos)</label><input id="p" inputmode="decimal" value="0,15"></div></div>
<p class="note" id="pn">Precio de la luz: pon el de tu factura.</p>
<button onclick="calc()">Comparar calefacciones</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>Ranking: la calefacción más barata en 2026</h2><p>Lo que decide qué calefacción gasta menos es <b>cuánto cuesta cada kWh de calor</b> que llega a la habitación. Con los precios oficiales de este invierno y la luz a 0,15 €/kWh con impuestos, el orden es este (ejemplo: 25 m² en zona media, 2,5 kW de calor durante 5 horas al día):</p>
<table><tr><th>Sistema</th><th>€ por kWh de calor</th><th>Al mes</th></tr>
<tr><td>Aerotermia con suelo radiante (SCOP 4)</td><td>0,038 €</td><td>14,06 €</td></tr>
<tr><td>Bomba de calor o aire acondicionado (SCOP 3,5)</td><td>0,043 €</td><td>16,07 €</td></tr>
<tr><td>Caldera de gas natural con TUR 2</td><td>0,073 €</td><td>27,21 € + término fijo</td></tr>
<tr><td>Estufa de pellets (saco a 5,92 €)</td><td>0,092 €</td><td>34,55 €</td></tr>
<tr><td>Estufa de butano (bombona a 19,55 €)</td><td>0,123 €</td><td>46,18 €</td></tr>
<tr><td>Radiador, calefactor o acumulador eléctrico</td><td>0,150 €</td><td>56,25 €</td></tr></table>
<p>El orden cambia con el precio de la luz: con la bomba de calor (SCOP 3,5), cada kWh de calor cuesta el precio de la luz dividido entre 3,5. Si pagas la luz a más de <b>0,25 €/kWh</b>, como en las horas caras de los días fríos con la tarifa regulada, la caldera de gas le adelanta, y por encima de 0,32 €/kWh también los pellets. Por eso la calculadora usa el precio de la luz de hoy y reordena el ranking.</p>
<p>La <b>bomba de calor</b> suele ganar porque no quema nada: mueve calor del aire de fuera hacia dentro y saca de 3 a 4 kWh de calor por cada kWh de luz. Un radiador eléctrico solo da 1 kWh de calor por cada kWh de luz, por eso es el más caro de usar, aunque el más barato de comprar. El <b>gas natural</b> es el segundo más barato, pero solo si ya tienes caldera y contrato: el término fijo de la TUR 2 suma unos 9,89 € al mes con IVA aunque no la enciendas.</p>
<h2>De dónde salen los precios</h2><ul><li><b>Luz:</b> la media de hoy de la tarifa regulada (PVPC) de Red Eléctrica con impuesto eléctrico e IVA; en el <a href="precio-luz-hoy.html">precio de la luz hoy</a> verás las horas más baratas.</li>
<li><b>Butano:</b> 19,55 € la bombona de 12,5 kg desde el 17 de noviembre de 2026 (precio máximo publicado en el BOE) y 12,7 kWh por kilo.</li>
<li><b>Pellets:</b> 5,92 € el saco de 15 kg (media de julio a septiembre de 2026 según AVEBIOM), 4,76 kWh por kilo y estufa del 90 % de rendimiento.</li>
<li><b>Gas natural:</b> TUR 2 de enero a marzo de 2027 (BOE-A-2026-27477), con el impuesto de hidrocarburos, IVA y una caldera estándar del 88 %.</li></ul>
<p><b>Cómo se calcula:</b> calor necesario = metros × 0,1 kW × zona × aislamiento × horas (unos 100 W por m², como en las demás calculadoras de GastoLuz). Coste = kWh de calor × precio del kWh de calor de cada sistema.</p>
<h2>¿Qué calefacción me conviene?</h2><ul><li><b>Piso de alquiler o sin gas:</b> un split de aire acondicionado con bomba de calor. Si ya lo tienes, es casi seguro tu opción más barata: <a href="coste-aire-acondicionado.html">calcula su gasto en modo calor</a>.</li>
<li><b>Casa con caldera de gas:</b> sigue con ella, pero revisa la tarifa y el termostato en <a href="consumo-calefaccion-gas.html">cuánto gasta la calefacción de gas</a>.</li>
<li><b>Casa unifamiliar en zona fría:</b> la <a href="consumo-aerotermia.html">aerotermia</a> tiene el coste de uso más bajo; la <a href="consumo-estufa-pellets.html">estufa de pellets</a> es más barata de instalar.</li>
<li><b>Una habitación unas pocas horas:</b> la <a href="estufa-butano-vs-electrica.html">estufa de butano</a> sale más barata que el radiador en horas caras (con la habitación ventilada); el <a href="coste-calefaccion-electrica.html">radiador eléctrico</a> compensa en horas valle o para ratos cortos.</li>
<li><b>Solo para el sofá o la cama:</b> una <a href="consumo-manta-electrica.html">manta eléctrica</a> gasta menos de 1 céntimo la hora.</li></ul>""",
[("¿Cuál es la calefacción más barata de usar?", "Casi siempre la bomba de calor: un aire acondicionado en modo calor o una aerotermia dan de 3 a 4 kWh de calor por cada kWh de luz, así que cada kWh de calor sale a unos 0,04 € con la luz a 0,15 €/kWh. Después van el gas natural (unos 0,07 €), los pellets (0,09 €), el butano (0,12 €) y el radiador eléctrico (lo que cueste el kWh de luz). Si la luz pasa de unos 0,25 €/kWh, el gas natural sale más barato que la bomba de calor."),
 ("¿Qué calefacción eléctrica gasta menos?", "El aire acondicionado con bomba de calor, con diferencia: gasta entre la tercera y la cuarta parte que un radiador, un calefactor, un panel o un acumulador para dar el mismo calor. Entre radiadores de aceite, cerámicos o de bajo consumo la diferencia es pequeña: todos convierten 1 kWh de luz en 1 kWh de calor."),
 ("¿Es más barato el butano o la luz para calentarse?", "Con la bombona a 19,55 €, el calor del butano sale a unos 0,12 € por kWh. Es más barato que un radiador eléctrico si pagas más de 0,12-0,13 € por kWh de luz, pero bastante más caro que el aire acondicionado con bomba de calor."),
 ("¿Cuánto cuesta calentar una casa de 90 m² al mes?", "En zona media, con aislamiento medio y 5 horas al día, una casa de 90 m² necesita unos 45 kWh de calor al día: unos 58 € al mes con bomba de calor, unos 98 € con gas natural (más el término fijo) y unos 200 € con radiadores eléctricos a 0,15 €/kWh. Pon tus datos en la calculadora para tu caso.")],
"¿Cuál es la calefacción más barata?",
"""const SIS=[['Aerotermia con suelo radiante (SCOP 4)','consumo-aerotermia',p=>p/4],['Bomba de calor o aire acondicionado (SCOP 3,5)','coste-aire-acondicionado',p=>p/3.5],['Caldera de gas natural (TUR 2) *','consumo-calefaccion-gas',()=>(0.05582347+0.00234)*1.21/0.88],['Estufa de pellets (saco a 5,92 €)','consumo-estufa-pellets',()=>5.92/15/(4.76*0.9)],['Estufa de butano (bombona a 19,55 €)','estufa-butano-vs-electrica',()=>19.55/12.5/12.7],['Radiador o calefactor eléctrico','coste-calefaccion-electrica',p=>p]];
const sv=id=>document.getElementById(id).value;
function calc(){const p=v('p'),dd=v('d'),kw=v('m2')*0.1*(+sv('zo'))*(+sv('ai')),e=kw*v('h');
if(e<=0||p<=0){show('r','Escribe los metros, las horas al día y el precio de la luz.');return;}
const L=SIS.map(x=>[x[0],x[1],x[2](p)]).sort((a,b)=>a[2]-b[2]),mn=L[0],mx=L[L.length-1];
const t='<div style="overflow-x:auto"><table style="font-size:.9rem"><tr><th>Sistema</th><th>€/kWh de calor</th><th>Día</th><th>Mes</th><th>Invierno</th></tr>'+L.map((x,i)=>'<tr><td>'+(i==0?'<b>':'')+'<a href="'+x[1]+'.html">'+x[0]+'</a>'+(i==0?'</b>':'')+'</td><td>'+nf(x[2],3)+' €</td><td>'+eur(e*x[2])+'</td><td>'+eur(e*x[2]*30)+'</td><td><b>'+eur(e*x[2]*dd)+'</b></td></tr>').join('')+'</table></div>';
show('r','La calefacción más barata para ti:<b class="big">'+mn[0].replace(' *','')+'</b>'+eur(e*mn[2]*30)+' al mes y '+eur(e*mn[2]*dd)+' en el invierno, frente a '+eur(e*mx[2]*30)+' al mes con '+mx[0].toLowerCase().replace(' *','')+'.<br>Necesitas unos <b>'+nf(kw,1)+' kW</b> de calor durante '+nf(v('h'),1)+' h: <b>'+nf(e,1)+' kWh al día</b>.'+t+'<p class="note">* Con gas se suma el término fijo de la TUR 2, unos 9,89 € al mes con IVA. Precios: luz a '+nf(p,3)+' €/kWh; butano, pellets y gas, los oficiales de este invierno.</p>');}
document.querySelectorAll('.card input,.card select').forEach(x=>x.addEventListener('input',()=>calc()));
fetch('pvpc.json',{cache:'no-store'}).then(r=>r.json()).then(j=>{const k=Object.keys(j.dias).sort(),d=new Date(),t=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'),H=j.dias[t]||j.dias[k[k.length-1]];if(!H||H.length<20)return;
const m=H.reduce((a,x)=>a+x[1],0)/H.length*1.0511*1.21;document.getElementById('p').value=m.toFixed(3).replace('.',',');document.getElementById('pn').innerHTML='Precio de la luz: media de hoy de la tarifa regulada (PVPC, Red Eléctrica) con impuesto eléctrico e IVA. Si tienes tarifa de mercado libre, pon el precio de tu factura.';calc();}).catch(()=>{});
calc();"""))
_CMB = '<p>¿Dudas entre varios sistemas? Compáralos todos de una vez en <a href="calefaccion-mas-barata.html">¿cuál es la calefacción más barata?</a></p>'
for _k, _t in enumerate(P):
    if _t[0] in ("estufa-butano-vs-electrica", "coste-calefaccion-electrica", "consumo-calefaccion-gas", "consumo-estufa-pellets", "consumo-aerotermia"):
        _l = list(_t); _l[3] = _l[3] + _CMB; P[_k] = tuple(_l)

# --- Mejoras (01/12/2026, segunda pasada por visitas): precio-luz-hoy (3 vistas) y ahorro-led (2 vistas). En precio-luz-hoy solo textos y enlaces; la carga de pvpc.json no se toca ---
for _k, _t in enumerate(P):
    if _t[0] == "precio-luz-hoy":
        _l = list(_t)
        _l[1] = "Precio de la luz hoy por horas y mañana (PVPC): hora más barata | GastoLuz"
        _old = '<p class="note">Fuente: Red Eléctrica de España (REE), precios del mercado eléctrico, PVPC.'
        assert _old in _l[3]
        _l[3] = _l[3].replace(_old, """<h2>Qué poner en las horas más baratas de hoy</h2><p>Con la tabla de arriba ya sabes cuáles son las horas baratas. Para saber cuánto ahorras en cada aparato si lo cambias de hora, usa su calculadora, que toma el precio de hoy:</p>
<ul><li><a href="consumo-lavadora.html">Lavadora</a>, <a href="consumo-lavavajillas.html">lavavajillas</a> y <a href="consumo-secadora.html">secadora</a>: son los más fáciles de programar y los que más ahorran al moverlos de hora.</li>
<li><a href="coste-ducha-termo.html">Termo eléctrico</a>: si lo dejas calentar solo de madrugada, el agua caliente sale más barata todo el día.</li>
<li><a href="coste-cargar-coche-electrico.html">Cargar el coche eléctrico</a>: la carga nocturna puede costar la mitad que la de la tarde.</li>
<li><a href="consumo-horno-electrico.html">Horno</a> y <a href="consumo-freidora-aire.html">freidora de aire</a>: para los asados largos de estas fechas, evita las horas más caras.</li>
<li>Calefacción: compara todos los sistemas con la luz de hoy en <a href="calefaccion-mas-barata.html">¿cuál es la calefacción más barata?</a></li></ul>
<p>Si en las horas caras saltan los plomos al juntar horno, radiador y secadora, revisa la <a href="potencia-contratada.html">potencia que tienes contratada</a>.</p>
""" + _old)
        _l[4] = list(_l[4]) + [("¿A qué hora es más barato poner la lavadora hoy?", "En las horas que la tabla marca en verde: casi siempre de madrugada (de 0:00 a 8:00) y, los días de sol, a mediodía. Los fines de semana y festivos todo el día es periodo valle. Un lavado a 40 °C gasta en torno a 1 kWh, así que hacerlo en una hora barata en lugar de una cara ahorra unos céntimos por lavado y varios euros al mes.")]
        P[_k] = tuple(_l)
    if _t[0] == "ahorro-led":
        _l = list(_t)
        _l[1] = "¿Cuánto gasta una bombilla LED? Ahorro frente a halógenas e incandescentes | GastoLuz"
        _l[2] = "Cuánto gasta una bombilla LED al mes y al año, cuánto ahorras cambiando bombillas incandescentes o halógenas (también focos GU10) con el precio de la luz de hoy y en cuántos meses se amortizan."
        _l[5] = "¿Cuánto ahorro con bombillas LED? Lo que gasta cada bombilla"
        _old = "<h2>Cómo se calcula el ahorro</h2>"
        assert _old in _l[3]
        _l[3] = _l[3].replace(_old, """<h2>Cuánto gasta una bombilla al mes</h2><p>Con la bombilla encendida 4 horas al día y la luz a 0,15 €/kWh con impuestos:</p>
<table><tr><th>Bombilla</th><th>kWh al mes</th><th>Al mes</th><th>Al año</th></tr>
<tr><td>LED de 9 W (equivale a 60 W)</td><td>1,08</td><td>0,16 €</td><td>1,97 €</td></tr>
<tr><td>Halógena de 42 W</td><td>5,04</td><td>0,76 €</td><td>9,20 €</td></tr>
<tr><td>Incandescente de 60 W</td><td>7,20</td><td>1,08 €</td><td>13,14 €</td></tr>
<tr><td>Foco LED GU10 de 5 W</td><td>0,60</td><td>0,09 €</td><td>1,10 €</td></tr>
<tr><td>Foco halógeno GU10 de 50 W</td><td>6,00</td><td>0,90 €</td><td>10,95 €</td></tr></table>
<p>Una bombilla LED de 9 W encendida <b>toda la noche</b> (8 horas) gasta 0,072 kWh: poco más de <b>1 céntimo</b>. Una luz quitamiedos LED de 0,5 W, menos de 2 céntimos al mes. Para cualquier otra potencia, pásala a euros con la calculadora de <a href="calculadora-kwh.html">vatios a kWh</a>.</p>
""" + _old)
        _l[4] = list(_l[4]) + [("¿Cuánto gasta una bombilla LED al mes?", "Una LED de 9 W, que ilumina como una incandescente de 60 W, encendida 4 horas al día gasta 1,08 kWh al mes: unos 16 céntimos con la luz a 0,15 €/kWh. Menos de 2 € al año."),
                               ("¿Cuánto gasta una bombilla LED encendida toda la noche?", "Una LED de 9 W encendida 8 horas gasta 0,072 kWh, poco más de 1 céntimo por noche con la luz a 0,15 €/kWh. Una luz quitamiedos LED de menos de 1 W gasta casi nada.")]
        _js = "show('r','Ahorro al año:<b class=\"big\">'+eur(a)+'</b>'+nf(kwh,0)+' kWh menos · Inversión: '+eur(inv)+' · Se amortiza en <b>'+(a>0?nf(inv/a*12,1)+' meses':'—')+'</b>');}"
        assert _js in _l[6], "ahorro-led js"
        _l[6] = _l[6].replace(_js, "const ml=v('l')*v('h')*30/1000*v('p'),mo=v('o')*v('h')*30/1000*v('p');show('r','Ahorro al año:<b class=\"big\">'+eur(a)+'</b>'+nf(kwh,0)+' kWh menos · Inversión: '+eur(inv)+' · Se amortiza en <b>'+(a>0?nf(inv/a*12,1)+' meses':'—')+'</b><br>Cada bombilla actual te cuesta '+eur(mo)+' al mes; cada LED, <b>'+eur(ml)+' al mes</b> ('+eur(ml*12)+' al año).');}\n"
            "fetch('pvpc.json',{cache:'no-store'}).then(r=>r.json()).then(j=>{const k=Object.keys(j.dias).sort(),d=new Date(),t=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'),H=j.dias[t]||j.dias[k[k.length-1]];if(!H||H.length<20)return;"
            "const m=H.reduce((a,x)=>a+x[1],0)/H.length*1.0511*1.21;document.getElementById('p').value=m.toFixed(3).replace('.',',');calc();}).catch(()=>{});\n"
            "document.querySelectorAll('.card input').forEach(x=>x.addEventListener('input',()=>calc()));")
        _l[3] = _l[3].replace('<label for="p">Precio kWh (€)</label>', '<label for="p">Precio kWh (€, con impuestos; ponemos la media de hoy del PVPC)</label>')
        P[_k] = tuple(_l)

# --- Nueva (02/12/2026, 6:23): ¿cuánto gasta un toallero eléctrico? Búsqueda de invierno («toallero eléctrico consumo al mes») en la que los primeros resultados son artículos sin calculadora. Potencia × uso del termostato × horas con el PVPC de las horas de uso, potencia recomendada por m² y comparación con un calefactor de baño ---
S['tools'].insert(6, ("consumo-toallero-electrico", "Consumo del toallero eléctrico", "Cuánto gasta al día y al mes según potencia, horas y hora de uso, con la luz de hoy.", "Toallero eléctrico"))
S['aff']["consumo-toallero-electrico"] = amz("toallero electrico bajo consumo programable", "Toalleros eléctricos programables") + amz("enchufe programable temporizador", "Enchufes programables") + amz("calefactor baño pared", "Calefactores de baño de pared")
P.append(("consumo-toallero-electrico", "¿Cuánto gasta un toallero eléctrico? Consumo al mes con la luz de hoy | GastoLuz",
"Calcula cuánto gasta tu toallero o radiador toallero eléctrico al día y al mes según su potencia, las horas encendido y la hora de uso, con el precio PVPC de hoy. Potencia para tu baño y comparación con un calefactor.",
"""<p class="lead">Pon la potencia de tu toallero, cuántas horas lo tienes encendido y a qué hora. Verás lo que gasta con el precio real de la luz de esas horas, a qué hora sale más barato y qué potencia necesita tu baño.</p>
<div class="card"><div class="row"><div><label for="us">Cómo lo usas</label><select id="us" onchange="pre()"><option value="2|55|7">Antes de la ducha y para secar toallas (2 h)</option><option value="4|50|7">Mañana y noche (4 h)</option><option value="8|45|7">Encendido buena parte del día (8 h)</option><option value="24|35|0">Encendido todo el día con termostato (24 h)</option></select></div>
<div><label for="w">Potencia del toallero (W)</label><input id="w" inputmode="decimal" value="500"></div>
<div><label for="f">Uso medio de la potencia por el termostato (%)</label><input id="f" inputmode="decimal" value="55"></div>
<div><label for="hd">Horas encendido al día</label><input id="hd" inputmode="decimal" value="2"></div>
<div><label for="ho">Hora a la que lo enciendes</label><select id="ho"></select></div>
<div><label for="dm">Días al mes</label><input id="dm" inputmode="numeric" value="30"></div>
<div><label for="m2">Superficie del baño (m²)</label><input id="m2" inputmode="decimal" value="5"></div>
<div><label for="p">Precio de la luz (€/kWh, si no usas el PVPC de hoy)</label><input id="p" inputmode="decimal" value="0,15"></div></div>
<p class="note" id="pn">Cargando el precio de la luz por horas de hoy…</p>
<button onclick="calc()">Calcular consumo</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>Cuánto gasta un toallero eléctrico</h2><p>Un toallero eléctrico es un radiador pequeño con forma de escalera: su resistencia calienta un fluido (aceite o agua con glicol) o directamente el metal, en los modelos «secos». Gasta su potencia completa solo mientras calienta. Cuando el termostato alcanza la temperatura, se desconecta a ratos, así que en la práctica consume entre el <b>35 y el 60 %</b> de la potencia de la etiqueta: más cuanto más frío está el baño y menos horas lo tienes encendido.</p>
<p><b>Fórmula:</b> kWh al día = potencia (W) × uso medio (%) × horas ÷ 1.000. Coste = kWh × precio de la luz. Con la tarifa regulada (PVPC) el precio cambia cada hora, por eso te pedimos a qué hora lo enciendes.</p>
<table><tr><th>Toallero (0,15 €/kWh)</th><th>kWh al día</th><th>Al día</th><th>Al mes</th></tr>
<tr><td>500 W, 2 h al día (55 %)</td><td>0,55</td><td>0,08 €</td><td>2,48 €</td></tr>
<tr><td>750 W, 4 h al día (50 %)</td><td>1,5</td><td>0,23 €</td><td>6,75 €</td></tr>
<tr><td>500 W, 24 h con termostato (35 %)</td><td>4,2</td><td>0,63 €</td><td>18,90 €</td></tr>
<tr><td>1.000 W, 24 h con termostato (35 %)</td><td>8,4</td><td>1,26 €</td><td>37,80 €</td></tr>
<tr><td>Calefactor de baño 2.000 W, 30 min (90 %)</td><td>0,9</td><td>0,14 €</td><td>4,05 €</td></tr></table>
<p><b>Ejemplo:</b> un toallero de 500 W encendido 2 horas antes y después de la ducha, con el termostato trabajando un 55 % del tiempo, gasta 0,55 kWh al día. Con la luz a 0,15 €/kWh son unos 8 céntimos al día y <b>2,50 € al mes</b>. Si lo dejas encendido todo el día, el gasto se multiplica por siete u ocho.</p>
<h2>¿Qué potencia necesita mi baño?</h2><p>Si solo quieres secar y templar las toallas, basta con 300-500 W. Si el toallero es la única calefacción del baño, como orientación se suelen calcular unos <b>100 W por metro cuadrado</b> (algo más si el baño da al exterior o tiene ventana grande): un baño de 5 m² pide unos 500 W y uno de 8 m², unos 800 W. Un toallero corto en un baño grande estará siempre al máximo y tardará mucho en calentar.</p>
<h2>Cómo gastar menos con el toallero</h2><ul><li><b>Prográmalo:</b> que se encienda 30-60 minutos antes de la ducha y se apague después. Si no trae programador, un enchufe programable cuesta pocos euros.</li><li><b>Evita dejarlo encendido todo el día</b> si no lo necesitas: es la forma más cara de usarlo.</li><li><b>Mira el precio por horas:</b> con el PVPC, encenderlo de madrugada o a mediodía puede costar la mitad que entre las 19:00 y las 22:00.</li><li><b>No lo tapes del todo</b> con toallas gruesas mientras calientas el baño: el calor no sale a la habitación y el termostato trabaja más.</li></ul>
<p>Compara con lo que gasta un <a href="coste-calefaccion-electrica.html">radiador o calefactor eléctrico</a>, mira <a href="calefaccion-mas-barata.html">cuál es la calefacción más barata</a> o calcula el gasto del <a href="coste-ducha-termo.html">termo eléctrico al mes</a>. Para saber a qué hora está más barata la luz, consulta el <a href="precio-luz-hoy.html">precio de la luz hoy por horas</a>.</p>""",
[("¿Cuánto gasta un toallero eléctrico al mes?", "Depende sobre todo de las horas. Uno de 500 W encendido 2 horas al día gasta unos 0,55 kWh diarios: unos 2,50 € al mes con la luz a 0,15 €/kWh. Si lo dejas encendido todo el día con termostato, unos 19 € al mes."),
 ("¿Es mejor dejar el toallero encendido todo el día?", "No, salvo que el baño sea muy frío o húmedo. Encendido 24 horas gasta varias veces más que programado para antes y después de la ducha, y el baño se calienta en 30-60 minutos."),
 ("¿Qué potencia de toallero necesito?", "Para secar toallas, 300-500 W. Si va a ser la calefacción del baño, como orientación unos 100 W por metro cuadrado: 500 W para un baño de 5 m² y 800 W para uno de 8 m²."),
 ("¿Gasta más un toallero o un calefactor de baño?", "Por hora gasta más el calefactor (unos 2.000 W frente a 300-1.000 W), pero calienta en pocos minutos. Para un uso corto antes de la ducha pueden salir parecidos; para tener el baño templado muchas horas, el toallero con termostato gasta menos.")],
"¿Cuánto gasta un toallero eléctrico?",
"""let HP=null;const hs=document.getElementById('ho');for(let i=0;i<24;i++)hs.add(new Option(String(i).padStart(2,'0')+':00',i));hs.value=7;
function pre(){const t=document.getElementById('us').value.split('|');document.getElementById('hd').value=t[0];document.getElementById('f').value=t[1];hs.value=t[2];calc();}
function pm(h0,du){let s=0,w=0;for(let t=0;t<du;t+=0.25){s+=HP[Math.floor(h0+t)%24];w++;}return s/w*1.0511*1.21;}
function calc(){const kw=v('w')/1000*v('f')/100,hd=Math.min(24,v('hd')),dm=v('dm'),h0=+hs.value,m2=v('m2');
if(kw<=0||hd<=0){show('r','Escribe la potencia y las horas de uso.');return;}
let pr=v('p'),tx='';if(HP){pr=pm(h0,hd);if(hd<24){let bh=0,bp=1e9;for(let h=0;h<24;h++){const x=pm(h,hd);if(x<bp){bp=x;bh=h;}}tx='<br>Hoy, la franja más barata para '+nf(hd,1)+' h empieza a las <b>'+String(bh).padStart(2,'0')+':00</b> ('+nf(bp,3)+' €/kWh).';}}
const e=kw*hd,c=e*pr,ct=x=>x<1?nf(x*100,1)+' céntimos':eur(x);
let h='Coste al mes:<b class="big">'+eur(c*dm)+'</b>Al día: <b>'+ct(c)+'</b> · '+nf(e,2)+' kWh al día a '+nf(pr,3)+' €/kWh'+(HP?' (PVPC de hoy desde las '+String(h0).padStart(2,'0')+':00, con impuestos)':'')+' · Invierno (5 meses): <b>'+eur(c*dm*5)+'</b>';
if(m2>0){const need=m2*100,w=v('w');h+='<br>Para calentar un baño de '+nf(m2,1)+' m² se suelen recomendar unos <b>'+nf(need,0)+' W</b>: '+(w>=need*0.9?'tu toallero tiene potencia suficiente.':'el tuyo ('+nf(w,0)+' W) sirve para templar las toallas, pero le costará calentar el baño solo.');}
show('r',h+tx);}
fetch('pvpc.json',{cache:'no-store'}).then(r=>r.json()).then(j=>{const k=Object.keys(j.dias).sort(),d=new Date(),t=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'),H=j.dias[t]||j.dias[k[k.length-1]];if(!H||H.length<24)throw 0;HP=[];H.forEach(x=>{HP[x[0]]=x[1];});
document.getElementById('pn').innerHTML='Precio: tarifa regulada (PVPC) de Red Eléctrica hora a hora, con impuesto eléctrico e IVA. Si tienes una tarifa de precio fijo, escribe tu precio y pulsa <a href="#" onclick="HP=null;calc();return false">usar mi precio fijo</a>.';calc();}).catch(()=>{document.getElementById('pn').textContent='Usamos el precio que escribas. Pon el de tu factura (término de energía con impuestos).';calc();});
document.querySelectorAll('.card input,.card select').forEach(e=>{if(e.id!=='us')e.addEventListener(e.tagName=='SELECT'?'change':'input',()=>calc());});
calc();"""))
for _k, _t in enumerate(P):
    if _t[0] in ("coste-calefaccion-electrica", "calefaccion-mas-barata", "coste-ducha-termo"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿Tienes toallero en el baño? Calcula <a href="consumo-toallero-electrico.html">cuánto gasta un toallero eléctrico al mes</a> según las horas que lo tienes encendido y el precio de la luz de hoy.</p>'
        P[_k] = tuple(_l)

# --- Mejoras (10/12/2026, 6:23; foco de Pedro en visitas y AdSense): precio de la luz hoy (8 vistas: qué días de Navidad son enteros en periodo valle),
#     luces de Navidad (temporada, aún sin indexar: título con «al día y en toda la Navidad», resumen al principio, enlaces y FAQ)
#     y consumo de electrodomésticos (7 vistas: tabla de potencia en vatios de cada aparato, búsqueda «cuántos vatios consume») ---
def _lz(slug, i, val):
    for k, t in enumerate(P):
        if t[0] == slug:
            t = list(t); t[i] = val(t[i]) if callable(val) else val; P[k] = tuple(t); return
    raise KeyError(slug)
def _lza(slug, old, new):
    def f(b):
        assert old in b, (slug, old); return b.replace(old, new, 1)
    _lz(slug, 3, f)

_lza("precio-luz-hoy", "<h2>Cómo pagar menos luz en invierno</h2>", """<h2>El precio de la luz en Navidad: qué días son más baratos</h2>
<p>En la tarifa 2.0TD, los <b>sábados, domingos y festivos nacionales de fecha fija</b> todas las horas van en el tramo <b>valle</b> de peajes y cargos, el más barato. Estas fiestas, la luz suele salir más barata durante todo el día:</p>
<table><tr><th>Día</th><th>Peajes de todo el día en valle</th></tr>
<tr><td>Martes 8 de diciembre de 2026 (Inmaculada)</td><td>Sí</td></tr>
<tr><td>Jueves 24 de diciembre (Nochebuena)</td><td>No: es laborable, con horas punta por la tarde</td></tr>
<tr><td>Viernes 25 de diciembre (Navidad)</td><td>Sí</td></tr>
<tr><td>Sábado 26 y domingo 27 de diciembre</td><td>Sí (fin de semana)</td></tr>
<tr><td>Jueves 31 de diciembre (Nochevieja)</td><td>No: es laborable</td></tr>
<tr><td>Viernes 1 de enero de 2027 (Año Nuevo)</td><td>Sí</td></tr>
<tr><td>Miércoles 6 de enero de 2027 (Reyes)</td><td>Sí</td></tr></table>
<p>Ojo con <b>Nochebuena y Nochevieja</b>: son días laborables y las cenas se cocinan justo en la franja punta de 18:00 a 22:00. Si puedes, adelanta el horno a mediodía o usa la freidora de aire, que gasta menos. Calcula lo que cuesta un asado largo en la calculadora del <a href="consumo-horno-electrico.html">horno eléctrico</a>, lo que gastan las <a href="consumo-luces-navidad.html">luces de Navidad</a> y cuánto pagas al mes en la calculadora de la <a href="calcular-factura-luz.html">factura de la luz</a>.</p>
<h2>Cómo pagar menos luz en invierno</h2>""")
_lz("precio-luz-hoy", 4, lambda f: list(f) + [
    ("¿Es más barata la luz el día de Navidad?", "Suele serlo: el 25 de diciembre, el 1 y el 6 de enero son festivos nacionales de fecha fija, y en la tarifa 2.0TD todas sus horas van en el tramo valle de peajes y cargos, como un domingo. Nochebuena y Nochevieja, en cambio, son laborables y tienen horas punta por la tarde.")])

_lz("consumo-luces-navidad", 1, "¿Cuánto gastan las luces de Navidad? Consumo y coste al día y en toda la Navidad | GastoLuz")
_lz("consumo-luces-navidad", 2, "Las luces de Navidad LED gastan muy poco: un árbol con dos guirnaldas, unos 50-60 céntimos al mes. Calcula el consumo y el coste de tus luces, el árbol, la cortina del balcón o un hinchable al día y en toda la Navidad con el precio de la luz de hoy.")
_lz("consumo-luces-navidad", 3, lambda b: """<div class="card" style="border-left:4px solid #f59f00"><p style="margin:0"><b>Respuesta rápida:</b> una guirnalda LED de 100 luces gasta unos <b>5 W</b>. Encendida 5 horas al día son 0,025 kWh: <b>alrededor de 1 céntimo al día</b> con el precio de la tarde-noche y menos de 50 céntimos en toda la Navidad. Las bombillitas antiguas incandescentes gastan unas <b>8 veces más</b>, y un muñeco hinchable con ventilador, más que todo el árbol junto.</p></div>
""" + b + """<p>¿Quieres saber cuánto suma todo lo demás en estas fiestas? Calcula el gasto de cada aparato de casa con el <a href="consumo-electrodomesticos.html">consumo de electrodomésticos</a>, cuánto gasta cada bombilla en <a href="ahorro-led.html">¿cuánto gasta una bombilla LED?</a> y lo que pagarás en la <a href="calcular-factura-luz.html">factura de la luz</a> de diciembre.</p>""")
_lz("consumo-luces-navidad", 4, lambda f: list(f) + [
    ("¿Qué gasta más, las luces de Navidad o el árbol?", "El árbol es solo el soporte: lo que gasta son las luces que le pongas. Con dos guirnaldas LED de 5 W, el árbol entero gasta 10 W, menos que una sola bombilla halógena. Lo que más gasta de la decoración son las figuras hinchables y las luces incandescentes antiguas.")])

_lza("consumo-electrodomesticos", "<h2>Calcula el gasto de luz de toda tu casa</h2>", """<h2>¿Cuántos vatios consume cada electrodoméstico?</h2>
<p>La potencia es lo que gasta el aparato mientras funciona a tope; lo que pagas depende además de las horas. Estos son los rangos habituales: el dato exacto del tuyo está en su etiqueta o en el manual.</p>
<div style="overflow-x:auto"><table><tr><th>Aparato</th><th>Potencia habitual</th><th>Gasto por hora de uso (0,15 €/kWh)</th></tr>
<tr><td>Horno eléctrico</td><td>2.000 – 3.000 W</td><td>0,30 – 0,45 € (menos cuando ya está caliente)</td></tr>
<tr><td>Vitrocerámica o inducción (por fuego)</td><td>1.200 – 2.500 W</td><td>0,18 – 0,38 €</td></tr>
<tr><td>Termo eléctrico</td><td>1.500 – 2.000 W</td><td>0,23 – 0,30 € mientras calienta</td></tr>
<tr><td>Secadora (resistencia / bomba de calor)</td><td>2.500 / 800 – 1.000 W</td><td>0,38 / 0,12 – 0,15 €</td></tr>
<tr><td>Lavadora y lavavajillas</td><td>1.800 – 2.200 W calentando agua</td><td>0,12 – 0,15 € por lavado eco</td></tr>
<tr><td>Radiador o calefactor</td><td>1.000 – 2.500 W</td><td>0,15 – 0,38 €</td></tr>
<tr><td>Plancha y secador de pelo</td><td>1.500 – 2.400 W</td><td>0,23 – 0,36 €</td></tr>
<tr><td>Freidora de aire</td><td>1.400 – 1.800 W</td><td>0,21 – 0,27 €</td></tr>
<tr><td>Microondas</td><td>800 – 1.200 W</td><td>0,12 – 0,18 €</td></tr>
<tr><td>Frigorífico combi</td><td>100 – 200 W (unos 40 W de media)</td><td>unos 0,15 € al día</td></tr>
<tr><td>Televisor LED</td><td>60 – 150 W</td><td>0,01 – 0,02 €</td></tr>
<tr><td>Portátil / router wifi</td><td>45 – 65 W / 10 W</td><td>menos de 1 céntimo</td></tr></table></div>
<p>Si juntas varios de los que calientan a la vez (horno, radiador y secadora) puedes superar la potencia contratada y que salte el ICP: comprueba cuánta necesitas en la calculadora de <a href="potencia-contratada.html">potencia contratada</a>.</p>
<h2>Calcula el gasto de luz de toda tu casa</h2>""")
_lz("consumo-electrodomesticos", 4, lambda f: list(f) + [
    ("¿Cuántos vatios consume un horno eléctrico?", "Entre 2.000 y 3.000 W mientras calienta. Una vez alcanzada la temperatura, el termostato lo enciende y apaga, así que una hora de horno suele gastar entre 1 y 1,5 kWh: de 15 a 25 céntimos con el kWh a 0,15 €.")])

import re as _re_l
S['home_intro'] = _re_l.sub(r'<nav class="share" aria-label="Lo más buscado estos días">.*?</nav>',
    '<nav class="share" aria-label="Lo más buscado estos días"><span>Lo más buscado estos días:</span><a href="precio-luz-hoy.html">Precio de la luz hoy</a><a href="calefaccion-mas-barata.html">Calefacción más barata</a><a href="coste-calefaccion-electrica.html">Radiador eléctrico</a><a href="consumo-electrodomesticos.html">Consumo de electrodomésticos</a><a href="calcular-factura-luz.html">Calcular la factura</a><a href="bono-social-luz.html">Bono social en 2027</a><a href="calcular-factura-gas.html">Factura del gas</a></nav>',
    S['home_intro'], count=1, flags=_re_l.S)

# --- Mejoras (10/12/2026, ejecución extra pedida por Pedro): las dos páginas de herramienta más cortas.
#     Calculadora kWh: qué se puede hacer con 1 kWh y cuántos kWh gasta una casa. Cargar el coche eléctrico: coste de cargar del 10 al 80 % por tamaño de batería. ---
_lza("calculadora-kwh", "<h2>W, kW y kWh: la diferencia</h2>", """<h2>¿Qué se puede hacer con 1 kWh?</h2>
<p>Un kWh cuesta entre 10 y 30 céntimos según tu tarifa y la hora. Para hacerte una idea de cuánto «da de sí», esto es lo que permite cada aparato con 1 kWh:</p>
<table><tr><th>Aparato</th><th>Con 1 kWh</th></tr>
<tr><td>Bombilla LED de 9 W</td><td>Unas 110 horas encendida</td></tr>
<tr><td>Cargar el móvil</td><td>Unas 60 cargas completas</td></tr>
<tr><td>Portátil (50 W)</td><td>20 horas de trabajo</td></tr>
<tr><td>Televisor LED (100 W)</td><td>10 horas</td></tr>
<tr><td>Frigorífico combi</td><td>Alrededor de un día</td></tr>
<tr><td>Lavadora en programa eco</td><td>Un lavado, algo más</td></tr>
<tr><td>Radiador de 1.500 W</td><td>40 minutos a plena potencia</td></tr>
<tr><td>Horno o secador de 2.000 W</td><td>30 minutos a plena potencia</td></tr>
<tr><td>Coche eléctrico (17 kWh/100 km)</td><td>Unos 6 km</td></tr></table>
<p>Un piso medio en España sin calefacción eléctrica gasta entre <b>250 y 350 kWh al mes</b>. El dato exacto del tuyo viene en la factura, en el apartado de consumo; con él puedes simular lo que pagarías con otra tarifa en la calculadora de la <a href="calcular-factura-luz.html">factura de la luz</a> o en <a href="pvpc-o-tarifa-fija.html">PVPC o tarifa fija</a>.</p>
<h2>W, kW y kWh: la diferencia</h2>""")
_lz("calculadora-kwh", 4, lambda f: list(f) + [
    ("¿Cuánto es 1 kWh en euros?", "Lo que marque tu tarifa: con la tarifa regulada (PVPC) suele estar entre 0,10 y 0,30 € según la hora, impuestos aparte, y en las ofertas de precio fijo, entre 0,12 y 0,18 €. Con 1 kWh tienes, por ejemplo, 10 horas de televisor o 30 minutos de horno.")])

_lza("coste-cargar-coche-electrico", "<h2>Cómo se calcula</h2>", """<h2>Cuánto cuesta cargar del 10 al 80 % según la batería</h2>
<p>Es la carga típica en un viaje o de una semana normal. Calculado con un 10 % de pérdidas de carga:</p>
<div style="overflow-x:auto"><table><tr><th>Batería útil</th><th>Energía de la red</th><th>Casa (0,12 €/kWh)</th><th>Casa (0,20 €/kWh)</th><th>Cargador público (0,49 €/kWh)</th></tr>
<tr><td>40 kWh (utilitario)</td><td>30,8 kWh</td><td>3,70 €</td><td>6,16 €</td><td>15,09 €</td></tr>
<tr><td>60 kWh (compacto)</td><td>46,2 kWh</td><td>5,54 €</td><td>9,24 €</td><td>22,64 €</td></tr>
<tr><td>77 kWh (berlina o SUV)</td><td>59,3 kWh</td><td>7,11 €</td><td>11,86 €</td><td>29,05 €</td></tr>
<tr><td>100 kWh (SUV grande)</td><td>77,0 kWh</td><td>9,24 €</td><td>15,40 €</td><td>37,73 €</td></tr></table></div>
<p>Cargar en casa de madrugada cuesta la cuarta o la quinta parte que en un cargador rápido. En un viaje en Navidad con el coche eléctrico, ten en cuenta que con frío la autonomía baja: calcula cuántas paradas necesitas con la <a href="https://cochecuentas.es/autonomia-coche-electrico-invierno.html" rel="noopener" target="_blank">autonomía del eléctrico en invierno</a> de CocheCuentas, y mira las horas más baratas para cargar en el <a href="precio-luz-hoy.html">precio de la luz hoy</a>.</p>
<h2>Cómo se calcula</h2>""")
_lz("coste-cargar-coche-electrico", 4, lambda f: list(f) + [
    ("¿Cuánto cuesta cargar un coche eléctrico al 80 %?", "Depende de la batería y del precio del kWh. Para pasar del 10 al 80 % en una batería de 60 kWh hacen falta unos 46 kWh de la red: unos 5,50 € en casa a 0,12 €/kWh y unos 22,60 € en un cargador público a 0,49 €/kWh.")])

# --- Mejora (10/12/2026, «retoma» de Pedro): secadora (página más corta de GastoLuz, temporada de invierno): qué gasta menos para secar la ropa en invierno (secadora, tendedero eléctrico, deshumidificador) ---
_lza("consumo-secadora", "<h2>Trucos para gastar menos</h2>", """<h2>¿Qué gasta menos para secar la ropa en invierno?</h2>
<p>En invierno la ropa tarda mucho en secarse tendida dentro de casa, y además sube la humedad. Estas son las opciones eléctricas habituales para una lavadora de unos 7-8 kg (consumos orientativos):</p>
<div style="overflow-x:auto"><table><tr><th>Cómo secas</th><th>Potencia</th><th>Por colada</th><th>Coste (0,15 €/kWh)</th></tr>
<tr><td>Secadora de bomba de calor</td><td>600 – 1.000 W, 2-3 h</td><td>1,5 – 2 kWh</td><td>0,23 – 0,30 €</td></tr>
<tr><td>Tendedero eléctrico</td><td>100 – 300 W, 4-6 h</td><td>0,6 – 1,5 kWh</td><td>0,09 – 0,23 €</td></tr>
<tr><td>Deshumidificador junto al tendedero</td><td>200 – 300 W, 6-8 h</td><td>1,5 – 2,4 kWh</td><td>0,23 – 0,36 €</td></tr>
<tr><td>Secadora de condensación</td><td>2.000 – 2.500 W, 2 h</td><td>4 – 5 kWh</td><td>0,60 – 0,75 €</td></tr>
<tr><td>Tender cerca de un radiador encendido</td><td>Lo que gaste el radiador</td><td>—</td><td>Solo compensa si el radiador ya estaba encendido</td></tr></table></div>
<p>Si ya tienes secadora de bomba de calor, es la forma más rápida y de las más baratas. El tendedero eléctrico gasta poco pero tarda más y no quita la humedad del aire; el deshumidificador sí la quita, y además protege la casa de condensaciones y moho. Calcula el tuyo en la calculadora del <a href="consumo-deshumidificador.html">deshumidificador</a>.</p>
<h2>Trucos para gastar menos</h2>""")
_lz("consumo-secadora", 4, lambda f: list(f) + [
    ("¿Qué es más barato, secadora o tendedero eléctrico?", "Por colada, un tendedero eléctrico de 100-300 W gasta 0,6-1,5 kWh y una secadora de bomba de calor 1,5-2 kWh, así que el tendedero suele salir algo más barato, pero tarda mucho más. Una secadora de condensación gasta el doble o el triple que ambos.")])

# --- Mejora (10/12/2026, Pedro: «AHORA»): calefacción más barata (6 vistas, temporada): a qué temperatura ponerla y cuánto ahorra cada grado (IDAE) ---
_lza("calefaccion-mas-barata", "<h2>¿Qué calefacción me conviene?</h2>", """<h2>A qué temperatura poner la calefacción para gastar menos</h2>
<p>Más que el sistema, lo que más pesa en la factura es la temperatura: según el IDAE, <b>cada grado de más sube el consumo alrededor de un 7 %</b>. Entre 19 y 21 °C de día y entre 15 y 17 °C de noche (o apagada) es suficiente para la mayoría de las casas.</p>
<table><tr><th>Termostato</th><th>Consumo frente a 20 °C</th><th>Si a 20 °C gastas 50 € al mes</th></tr>
<tr><td>19 °C</td><td>− 7 %</td><td>46,50 €</td></tr><tr><td>20 °C</td><td>—</td><td>50,00 €</td></tr>
<tr><td>21 °C</td><td>+ 7 %</td><td>53,50 €</td></tr><tr><td>22 °C</td><td>+ 14 %</td><td>57,00 €</td></tr><tr><td>23 °C</td><td>+ 21 %</td><td>60,50 €</td></tr></table>
<ul><li>Ventila 10 minutos por la mañana con la calefacción apagada: basta para renovar el aire sin enfriar las paredes.</li>
<li>Por la noche, baja persianas y corre cortinas; y no tapes radiadores ni splits con muebles o ropa.</li>
<li>Con radiadores eléctricos o bomba de calor y tarifa regulada, adelanta el calor a las horas baratas que ves en el <a href="precio-luz-hoy.html">precio de la luz hoy</a>.</li></ul>
<h2>¿Qué calefacción me conviene?</h2>""")
_lz("calefaccion-mas-barata", 4, lambda f: list(f) + [
    ("¿A qué temperatura hay que poner la calefacción?", "Entre 19 y 21 °C durante el día y entre 15 y 17 °C por la noche, según las recomendaciones del IDAE. Cada grado de más sube el consumo alrededor de un 7 %: pasar de 22 a 20 °C ahorra cerca de un 14 %.")])

# --- Diseño nuevo (01/12/2026, petición de Pedro): el mismo de CocheCuentas, con categorías, buscador, portada con panel del PVPC de hoy y calculadora rápida de consumo ---
import re as _re
from gen import icon as _icon
S['logo_icon'] = "bombilla"
S['cats'] = [
    ("precio", "Precio de la luz y facturas", "rayo", ["precio-luz-hoy", "calcular-factura-luz", "pvpc-o-tarifa-fija", "potencia-contratada", "bono-social-luz", "calculadora-kwh", "calcular-factura-gas"], "Precio y factura"),
    ("calefaccion", "Calefacción y climatización", "termometro", ["calefaccion-mas-barata", "coste-calefaccion-electrica", "estufa-butano-vs-electrica", "consumo-aerotermia", "consumo-estufa-pellets", "consumo-calefaccion-gas", "coste-aire-acondicionado", "consumo-manta-electrica", "consumo-toallero-electrico", "consumo-deshumidificador"], "Calefacción"),
    ("electro", "Electrodomésticos y hogar", "enchufe", ["consumo-electrodomesticos", "consumo-lavadora", "consumo-lavavajillas", "consumo-secadora", "consumo-frigorifico", "consumo-horno-electrico", "consumo-induccion-vitroceramica", "consumo-freidora-aire", "coste-ducha-termo", "consumo-consola-ordenador", "consumo-luces-navidad", "ahorro-led"], "Electrodomésticos"),
    ("solar", "Placas solares y coche eléctrico", "sol", ["calculadora-placas-solares", "bateria-placas-solares", "coste-cargar-coche-electrico"], "Solar y coche eléctrico"),
]
_tl = {t[0] for t in S['tools']}; _cs = {x for c in S['cats'] for x in c[3]}
assert _tl == _cs, ("herramientas sin categoría o sobrantes", _tl ^ _cs)
S['popular'] = ["precio-luz-hoy", "calcular-factura-luz", "consumo-electrodomesticos", "calefaccion-mas-barata", "coste-calefaccion-electrica", "ahorro-led"]
S['cat_desc'] = {
    "precio": "El PVPC de hoy por horas, tu factura de luz y de gas, la tarifa y la potencia que te convienen.",
    "calefaccion": "Qué calefacción sale más barata: radiador, bomba de calor, gas, pellets, butano o aerotermia.",
    "electro": "Lo que gasta cada aparato de casa al día y al mes, y a qué hora conviene ponerlo.",
    "solar": "Placas solares, baterías y lo que cuesta cargar un coche eléctrico en casa.",
}
S['foot_about'] = "Calculadoras de consumo eléctrico y facturas de luz y gas para España, con el precio oficial PVPC de Red Eléctrica actualizado varias veces al día. Gratis y sin registro."
S['foot_data'] = "Precio de la luz: PVPC de Red Eléctrica de España."
S['side_cta'] = '<div class="sbox cta"><b>¿Cuándo está más barata la luz hoy?</b><p>Mira el precio de cada hora y pon la lavadora o el lavavajillas en la más barata.</p><a class="btn" href="precio-luz-hoy.html">Ver precio por horas</a></div>'
S['home_eyebrow'] = "Precio oficial de la luz (PVPC) de Red Eléctrica, actualizado hoy"
_h = S['home_h1']
S['home_h1_html'] = (_h.split(':', 1)[0] + ': <em>' + _h.split(':', 1)[1].strip() + '</em>') if ':' in _h else _h
_lead = _re.search(r'<p class="lead">.*?</p>', S['home_intro'], _re.S).group(0)
_chips = _re.findall(r'<a href="[^"]+">[^<]+</a>', _re.search(r'<nav class="share" aria-label="Lo más buscado estos días">.*?</nav>', S['home_intro'], _re.S).group(0))
S['home_hero'] = (_lead +
    '<div class="plate"><label for="qe">¿Cuánto gasta un aparato con la luz de hoy?</label><select id="qe"><option value="2000">Radiador o calefactor (2.000 W)</option><option value="1000">Aire acondicionado en calor (1.000 W)</option><option value="2200">Horno eléctrico (2.200 W)</option><option value="2500">Secadora (2.500 W)</option><option value="1500">Termo eléctrico (1.500 W)</option><option value="100">Manta eléctrica (100 W)</option><option value="120">Televisión (120 W)</option><option value="">Otro aparato (escribe los vatios)</option></select>'
    '<div class="qgrid" style="margin-top:12px"><div><label for="qw" class="note">Potencia (W)</label><input id="qw" inputmode="numeric" value="2000"></div><div><label for="qh" class="note">Horas al día</label><input id="qh" inputmode="decimal" value="3"></div></div>'
    '<div class="qres" id="qr" aria-live="polite">Calculando…</div></div>'
    '<nav class="hchips" aria-label="Lo más buscado estos días"><span>Lo más buscado:</span>' + "".join(_chips) + '</nav>')
S['home_side'] = ('<div class="live"><h2>' + _icon("rayo", 18) + 'La luz hoy (PVPC)</h2><p class="sub" id="lvf">Precio con impuestos, por kWh</p>'
    '<a class="kpi" href="precio-luz-hoy.html"><span>Precio medio hoy<small>Media de las 24 horas</small></span><b class="kv" id="lv1">—</b></a>'
    '<a class="kpi" href="precio-luz-hoy.html"><span id="lv2t">Ahora<small>Hora actual</small></span><b class="kv" id="lv2">—</b></a>'
    '<a class="kpi" href="precio-luz-hoy.html"><span>Hora más barata<small id="lv3s">—</small></span><b class="kv" id="lv3">—</b></a>'
    '<a class="kpi" href="precio-luz-hoy.html"><span>Hora más cara<small id="lv4s">—</small></span><b class="kv" id="lv4">—</b></a></div>')
S['home_trust'] = ('<div class="trust"><div class="w tgrid">'
    '<div>' + _icon("datos", 22) + 'Precio oficial PVPC de Red Eléctrica</div>'
    '<div>' + _icon("rayo", 22) + 'Actualizado varias veces al día</div>'
    '<div>' + _icon("check", 22) + 'Gratis, sin registro y sin descargas</div>'
    '<div>' + _icon("candado", 22) + 'Tus datos no salen de tu navegador</div></div></div>')
S['home_js'] = """(function(){const $=id=>document.getElementById(id),TX=1.0511269632*1.21;let PM=0.15,HOY=false;
const pr=x=>x.toLocaleString('es-ES',{minimumFractionDigits:3,maximumFractionDigits:3})+' €',hh=h=>String(h).padStart(2,'0')+':00';
function q(){const w=parseFloat(String($('qw').value).replace(',','.'))||0,h=parseFloat(String($('qh').value).replace(',','.'))||0,k=w*h/1000;
$('qr').innerHTML='<b>'+(k*PM).toLocaleString('es-ES',{style:'currency',currency:'EUR'})+' al día</b> · '+(k*PM*30).toLocaleString('es-ES',{style:'currency',currency:'EUR'})+' al mes<br>'+k.toLocaleString('es-ES',{maximumFractionDigits:2})+' kWh al día a '+pr(PM)+'/kWh'+(HOY?' (precio medio de hoy)':'')+'. <a href="consumo-electrodomesticos.html">Más aparatos →</a>';}
$('qe').addEventListener('change',()=>{if($('qe').value)$('qw').value=$('qe').value;else $('qw').focus();q();});$('qw').addEventListener('input',q);$('qh').addEventListener('input',q);q();
fetch('pvpc.json',{cache:'no-store'}).then(r=>r.json()).then(j=>{const fd=new Intl.DateTimeFormat('sv-SE',{timeZone:'Europe/Madrid'}).format(new Date());const H=j.dias[fd];if(!H||H.length<20)return;
const P=H.map(x=>[x[0],x[1]*TX]);PM=P.reduce((a,x)=>a+x[1],0)/P.length;HOY=true;q();$('lv1').textContent=pr(PM);
const hn=Number(new Intl.DateTimeFormat('es-ES',{timeZone:'Europe/Madrid',hour:'2-digit',hourCycle:'h23'}).format(new Date())),c=P.find(x=>x[0]===hn);
if(c){$('lv2').textContent=pr(c[1]);$('lv2t').innerHTML='Ahora<small>De '+hh(hn)+' a '+hh((hn+1)%24)+(c[1]<PM*0.9?' · hora barata':c[1]>PM*1.1?' · hora cara':'')+'</small>';}
const mn=P.reduce((a,b)=>b[1]<a[1]?b:a),mx=P.reduce((a,b)=>b[1]>a[1]?b:a);$('lv3').textContent=pr(mn[1]);$('lv3s').textContent='De '+hh(mn[0])+' a '+hh((mn[0]+1)%24);$('lv4').textContent=pr(mx[1]);$('lv4s').textContent='De '+hh(mx[0])+' a '+hh((mx[0]+1)%24);
$('lvf').textContent='Precio con impuestos por kWh · hoy, '+new Date().toLocaleDateString('es-ES',{day:'numeric',month:'long'});}).catch(()=>{});})();"""
S['home_intro'] = ''


# --- Títulos y descripciones para Google (14/12/2026, con datos de Search Console 28 días) ---
# Cortos (Google corta a ~60 caracteres y ya muestra el nombre del sitio aparte) y con la búsqueda real al principio.
# El H1 se mantiene como estaba.
def _seo(over):
    for i, p in enumerate(P):
        if p[0] in over:
            t, d = over[p[0]]
            p = list(p) + [None] * (6 - len(p))
            if not p[5]:
                p[5] = p[1].split(' | ')[0]
            p[1], p[2] = t, d
            P[i] = tuple(p)
_seo({'calcular-factura-gas': ('Simulador de la factura del gas con la tarifa TUR (2026)', 'Calcula cuánto pagarás de gas natural con la tarifa regulada TUR 1, TUR 2 o el precio de tu compañía: término fijo, consumo, impuesto, contador e IVA.'), 'bono-social-luz': ('Bono social de la luz 2026: calcula tu descuento', 'Cuánto te descuenta el bono social eléctrico (42,5 % o 57,5 % hasta el 31/12/2026), cuántos kWh entran con descuento y si tu renta cumple el límite.'), 'consumo-calefaccion-gas': ('¿Cuánto gasta la calefacción de gas al mes? Calculadora', 'Coste al mes y al año de la calefacción de gas según los metros de tu casa, la zona, el aislamiento y el termostato, y cuánto ahorras bajando un grado.')})


# --- Mejoras (15/12/2026): bono social (71 impresiones, posición 8,7): qué pasa en 2027; factura del gas (96, posición 6,9): tabla de facturas y cambio de la TUR el 1 de enero;
#     freidora de aire (la página más corta, 7 vistas): tabla de consumo por minutos y potencia. Títulos cortos en las páginas con visitas. ---
S['popular_sub'] = "Lo que más se consulta cada día: el precio de la luz de hoy, la factura y lo que gasta cada aparato."
def _lzf(slug, faq, first=False):
    _lz(slug, 4, lambda f: (list(faq) + list(f)) if first else (list(f) + list(faq)))
_lza("bono-social-luz", "<h2>Cómo se calcula</h2>", """<h2>¿Qué pasa con el bono social en 2027?</h2>
<p>Los descuentos reforzados del 42,5 % y el 57,5 % terminan el <b>31 de diciembre de 2026</b>. A 15 de diciembre de 2026 no nos consta ninguna prórroga publicada en el BOE. Si no la hay, desde el <b>1 de enero de 2027</b> se aplican los porcentajes del <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2017-11505" rel="noopener" target="_blank">Real Decreto 897/2017</a>: 35 % y 50 %. El bono no desaparece ni hay que volver a pedirlo: solo baja el descuento.</p>
<div style="overflow-x:auto"><table><tr><th>Pareja con 250 kWh al mes</th><th>Descuento en 2026</th><th>Desde 2027, sin prórroga</th><th>Diferencia</th></tr>
<tr><td>Consumidor vulnerable</td><td>42,5 %: 15,71 € al mes</td><td>35 %: 12,94 € al mes</td><td>2,77 € más al mes</td></tr>
<tr><td>Vulnerable severo</td><td>57,5 %: 21,26 € al mes</td><td>50 %: 18,49 € al mes</td><td>2,77 € más al mes</td></tr></table></div>
<p>Son las cifras del ejemplo de abajo (9,50 € de potencia y 37,50 € de energía). La calculadora cambia sola a los porcentajes de 2027 a partir del 1 de enero; si el Gobierno aprueba una prórroga, la actualizaremos.</p>
<p><b>Un motivo para pedirlo antes de fin de año:</b> quien tiene el bono social eléctrico a 31 de diciembre recibe al año siguiente el <b>bono social térmico</b>, una ayuda en un solo pago para la calefacción, el agua caliente o la cocina, sin tener que solicitarla.</p>
<h2>Cómo se calcula</h2>""")
_lzf("bono-social-luz", [("¿Cuánto descuenta el bono social de la luz en 2027?", "Si no se aprueba una prórroga, el 35 % para los consumidores vulnerables y el 50 % para los vulnerables severos, los porcentajes del Real Decreto 897/2017. Los actuales, 42,5 % y 57,5 %, terminan el 31 de diciembre de 2026. A 15 de diciembre no nos consta ninguna prórroga publicada."),
 ("¿Tengo que volver a pedir el bono social en enero?", "No por el cambio de porcentaje: el descuento nuevo se aplica solo. Lo que sí caduca es el propio bono, que dura dos años y hay que renovar si sigues cumpliendo los requisitos.")], True)
_lza("calcular-factura-gas", "<h2>Cómo se calcula la factura del gas</h2>", """<h2>¿Cuánto se paga de gas al mes? Tabla con la TUR</h2>
<p>Factura de 30 días con la tarifa regulada de enero a marzo de 2027, con el impuesto de hidrocarburos y el IVA del 21 % incluidos y sin el alquiler del contador:</p>
<div style="overflow-x:auto"><table><tr><th>Consumo al mes</th><th>Uso típico</th><th>Tarifa</th><th>Pagas</th></tr>
<tr><td>100 kWh</td><td>Agua caliente, 1-2 personas</td><td>TUR 1</td><td>11,85 €</td></tr>
<tr><td>200 kWh</td><td>Agua caliente y cocina, 3-4 personas</td><td>TUR 1</td><td>19,14 €</td></tr>
<tr><td>500 kWh</td><td>Piso con calefacción, mes suave</td><td>TUR 2</td><td>44,92 €</td></tr>
<tr><td>700 kWh</td><td>Piso con calefacción, diciembre</td><td>TUR 2</td><td>58,99 €</td></tr>
<tr><td>1.000 kWh</td><td>Piso grande, mes frío</td><td>TUR 2</td><td>80,10 €</td></tr>
<tr><td>1.300 kWh</td><td>Casa poco aislada, enero</td><td>TUR 2</td><td>101,22 €</td></tr></table></div>
<p>Si tu factura es bimestral, duplica la cifra del consumo mensual. Si pagas bastante más con los mismos kWh, mira el precio del kWh y los servicios añadidos de tu contrato.</p>
<h2>¿Cuándo cambia el precio del gas? Enero de 2027</h2>
<p>La TUR se revisa cada tres meses: los precios de esta página son los del <b>1 de enero al 31 de marzo de 2027</b> (BOE-A-2026-27477: la TUR 2 sube un 10,7 % en el kWh y baja 2 céntimos en el término fijo) y los siguientes se aplicarán desde el <b>1 de abril de 2027</b>. Si tu factura va a caballo entre diciembre y enero, cada periodo se cobra con su precio. Con una oferta del mercado libre, el precio cambia cuando lo diga tu contrato.</p>
<h2>Cómo se calcula la factura del gas</h2>""")
_lzf("calcular-factura-gas", [("¿Cuándo cambia la tarifa TUR de gas?", "Cada trimestre: el 1 de enero, el 1 de abril, el 1 de julio y el 1 de octubre. La última fue el 1 de enero de 2027 (BOE-A-2026-27477) y la próxima será el 1 de abril de 2027; se publica en el BOE unos días antes."),
 ("¿Cuánto se paga por 500 kWh de gas?", "Con la TUR 2 de enero a marzo de 2027, unos 44,92 € en una factura de 30 días, con impuestos y sin contar el alquiler del contador.")])
_lza("consumo-freidora-aire", "<h2>Cuándo compensa cada uno</h2>", """<h2>Consumo de una freidora de aire según los minutos</h2>
<p>Coste de cada uso con la luz a 0,15 €/kWh, según la potencia que pone en la etiqueta de tu freidora:</p>
<div style="overflow-x:auto"><table><tr><th>Tiempo</th><th>1.400 W</th><th>1.500 W</th><th>1.800 W</th><th>2.000 W</th><th>Para qué</th></tr>
<tr><td>10 min</td><td>2,8 cts.</td><td>3,0 cts.</td><td>3,6 cts.</td><td>4,0 cts.</td><td>Recalentar, verduras finas</td></tr>
<tr><td>15 min</td><td>4,2 cts.</td><td>4,5 cts.</td><td>5,4 cts.</td><td>6,0 cts.</td><td>Patatas congeladas, croquetas</td></tr>
<tr><td>20 min</td><td>5,6 cts.</td><td>6,0 cts.</td><td>7,2 cts.</td><td>8,0 cts.</td><td>Patatas frescas, alitas</td></tr>
<tr><td>30 min</td><td>8,4 cts.</td><td>9,0 cts.</td><td>10,8 cts.</td><td>12,0 cts.</td><td>Muslos de pollo, bizcocho</td></tr>
<tr><td>40 min</td><td>11,2 cts.</td><td>12,0 cts.</td><td>14,4 cts.</td><td>16,0 cts.</td><td>Pollo entero pequeño</td></tr></table></div>
<p>Una freidora más potente no siempre gasta más: calienta antes y suele acabar unos minutos antes. Lo que más dispara el consumo es hacer dos o tres tandas. Para la cena de Navidad, con un asado para seis u ocho personas, sale mejor el horno: calcula <a href="consumo-horno-electrico.html">cuánto gasta el horno con cordero o pavo</a> y elige la hora con el <a href="precio-luz-hoy.html">precio de la luz de hoy</a>.</p>
<h2>Cuándo compensa cada uno</h2>""")
_lzf("consumo-freidora-aire", [("¿Cuánto gasta una freidora de aire en 20 minutos?", "Una de 1.500 W, unos 0,4 kWh: 6 céntimos con la luz a 0,15 €/kWh. Una de 2.000 W, unos 8 céntimos. Usarla así todos los días cuesta menos de 2,50 € al mes.")])
_seo({'bono-social-luz': ('Bono social de la luz 2026 y 2027: calcula tu descuento', 'Qué descuento tienes hasta el 31/12/2026 (42,5 % o 57,5 %), cuánto baja en 2027 si no hay prórroga y si tu renta cumple el límite del bono social.'),
 'calcular-factura-gas': ('Calcular factura del gas con la TUR de enero de 2027', 'La TUR del gas sube un 10,7 % el 1 de enero de 2027. Pon tus kWh o m³ y calcula tu factura con la TUR 1, la TUR 2 o tu compañía, con impuestos. Tabla por consumo.'),
 'consumo-freidora-aire': ('¿Cuánto gasta una freidora de aire? Tabla y calculadora', 'Una freidora de aire de 1.500 W gasta unos 6 céntimos en 20 minutos. Calcula la tuya por receta y compárala con el horno y el microondas.'),
 'precio-luz-hoy': ('Precio de la luz hoy por horas y mañana (PVPC)', 'Precio de la luz hora a hora hoy y mañana con los datos de Red Eléctrica: la hora más barata, la más cara y cuándo poner la lavadora.'),
 'consumo-electrodomesticos': ('Consumo de electrodomésticos: cuánta luz gasta cada uno', 'Calcula el consumo eléctrico de cada aparato y de toda tu casa, en kWh y en euros al mes, con una tabla de vatios de los electrodomésticos más comunes.'),
 'ahorro-led': ('¿Cuánto gasta una bombilla LED? Ahorro al mes y al año', 'Una LED de 9 W gasta unos 16 céntimos al mes. Calcula cuánto ahorras al cambiar halógenas o incandescentes y en cuántos meses recuperas el dinero.'),
 'consumo-luces-navidad': ('¿Cuánto gastan las luces de Navidad? Coste total', 'Calcula lo que gastan tus luces de Navidad al día y en todas las fiestas, LED o de incandescencia, del árbol al balcón, con el precio de la luz.')})


# --- Mejoras (18/12/2026; AdSense rechazó gastoluz.es el 17/12 y el foco de Pedro es visitas y AdSense): fuentes oficiales en cada herramienta
#     (bloque «Fuentes y método» de gen.py), sin enlaces a Amazon mientras no haya ID de afiliado (gen.py), «Sobre GastoLuz» con quién hay detrás y de dónde salen los datos,
#     luces de Navidad (temporada): lo que cuesta toda la temporada según la decoración; LED (9 vistas): la etiqueta energética de las bombillas y los lúmenes ---
_REE = ("Red Eléctrica de España: precios del mercado eléctrico y del PVPC", "https://www.ree.es/")
_IDAE = ("IDAE: guías de ahorro y eficiencia energética", "https://www.idae.es/")
_EPREL = ("EPREL: base de datos europea de etiquetado energético", "https://eprel.ec.europa.eu/")
_CNMC = ("Comparador de ofertas de luz y gas de la CNMC", "https://comparador.cnmc.gob.es/")
_TUR = ("BOE: tarifa de último recurso (TUR) de gas, 1/1 a 31/3/2027", "https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-27477")
_BUT = ("BOE: precio máximo de la bombona de butano (noviembre de 2026)", "https://www.boe.es/boe/dias/2026/11/16/pdfs/BOE-A-2026-23896.pdf")
S['src_default'] = [_REE, _IDAE, _EPREL]
S['src'] = {
    "precio-luz-hoy": [_REE, _CNMC], "calcular-factura-luz": [_REE, _CNMC, _IDAE], "pvpc-o-tarifa-fija": [_REE, _CNMC], "potencia-contratada": [_CNMC, _REE],
    "bono-social-luz": [("Real Decreto 897/2017 del bono social, BOE", "https://www.boe.es/buscar/act.php?id=BOE-A-2017-11505"), ("Web oficial del bono social", "https://www.bonosocial.gob.es/"), _CNMC],
    "calcular-factura-gas": [_TUR, _CNMC], "consumo-calefaccion-gas": [_TUR, _IDAE], "consumo-aerotermia": [_TUR, _REE, _IDAE],
    "estufa-butano-vs-electrica": [_BUT, _REE, _IDAE], "consumo-estufa-pellets": [_BUT, _REE, _IDAE], "calefaccion-mas-barata": [_TUR, _BUT, _REE, _IDAE],
    "calculadora-placas-solares": [("PVGIS: producción solar por ubicación (Comisión Europea)", "https://re.jrc.ec.europa.eu/pvg_tools/es/"), _REE, _IDAE],
    "bateria-placas-solares": [("PVGIS: producción solar por ubicación (Comisión Europea)", "https://re.jrc.ec.europa.eu/pvg_tools/es/"), _REE, _IDAE],
    "coste-cargar-coche-electrico": [_REE, _IDAE], "calculadora-kwh": [_REE, _IDAE],
}
S['about_data'] = "<p>El precio de la luz por horas es el PVPC oficial que publica <a href=\"https://www.ree.es/\" rel=\"noopener\" target=\"_blank\">Red Eléctrica de España</a>: lo descargamos varias veces al día y lo usan el precio de hoy, la portada y las calculadoras de consumo. Las tarifas reguladas del gas y del butano y el bono social salen del <a href=\"https://www.boe.es/\" rel=\"noopener\" target=\"_blank\">BOE</a>, y los consumos de referencia de los aparatos, de sus etiquetas energéticas y de las guías del IDAE. Cada calculadora enlaza sus fuentes en el apartado «Fuentes y método».</p>"
_lza("consumo-luces-navidad", "<h2>Cómo se calcula</h2>", """<h2>¿Cuánto cuestan las luces en toda la Navidad?</h2>
<p>Coste de tener la decoración encendida <b>del 1 de diciembre al 6 de enero (37 días), 5 horas al día</b> al anochecer, con la luz a 0,25 €/kWh con impuestos, un precio habitual de la tarde-noche con PVPC (el de hoy lo tienes en el <a href="precio-luz-hoy.html">precio de la luz por horas</a>):</p>
<div style="overflow-x:auto"><table><tr><th>Decoración</th><th>Potencia</th><th>Consumo en 37 días</th><th>Coste total</th></tr>
<tr><td>Árbol con 2 guirnaldas LED</td><td>10 W</td><td>1,9 kWh</td><td><b>0,46 €</b></td></tr>
<tr><td>Árbol LED y cortina LED en el balcón</td><td>34 W</td><td>6,3 kWh</td><td><b>1,57 €</b></td></tr>
<tr><td>Árbol con 2 guirnaldas incandescentes</td><td>80 W</td><td>14,8 kWh</td><td><b>3,70 €</b></td></tr>
<tr><td>Casa decorada: árbol, 2 cortinas, reno LED y proyector</td><td>96 W</td><td>17,8 kWh</td><td><b>4,44 €</b></td></tr>
<tr><td>Lo mismo, encendido 12 horas al día</td><td>96 W</td><td>42,6 kWh</td><td><b>10,66 €</b></td></tr>
<tr><td>Muñeco hinchable con ventilador</td><td>60 W</td><td>11,1 kWh</td><td><b>2,78 €</b></td></tr></table></div>
<p>La conclusión: con LED, la decoración de un piso cuesta menos de lo que se paga por un café, y lo que la encarece son las horas (dejarla toda la noche multiplica el gasto por más de dos) y lo que lleva motor. En la factura de enero se notan mucho más el horno de las comidas de Navidad y la calefacción: compara con la <a href="consumo-horno-electrico.html">calculadora del horno</a> y la <a href="calefaccion-mas-barata.html">calefacción más barata</a>.</p>
<h2>Cómo se calcula</h2>""")
_lzf("consumo-luces-navidad", [("¿Cuánto cuesta tener las luces de Navidad encendidas todo diciembre?", "Un árbol con dos guirnaldas LED (10 W) encendido 5 horas al día del 1 de diciembre al 6 de enero gasta 1,9 kWh: unos 46 céntimos con la luz a 0,25 €/kWh. Una casa bien decorada con LED (unos 100 W), alrededor de 4,50 €. Con bombillitas incandescentes, varias veces más.")])
_lza("ahorro-led", "<h2>Cómo se calcula el ahorro</h2>", """<h2>Lúmenes y etiqueta energética: cómo elegir la bombilla</h2>
<p>Para comparar bombillas, mira los <b>lúmenes</b> (la luz que da) y no los vatios (lo que gasta). Estas son las equivalencias que usa la normativa europea con las antiguas incandescentes:</p>
<div style="overflow-x:auto"><table><tr><th>Incandescente</th><th>Lúmenes</th><th>LED típica</th><th>Uso habitual</th></tr>
<tr><td>40 W</td><td>470 lm</td><td>4,5-5 W</td><td>Mesilla, pasillo</td></tr>
<tr><td>60 W</td><td>806 lm</td><td>7-9 W</td><td>Dormitorio, lámpara de pie</td></tr>
<tr><td>75 W</td><td>1.055 lm</td><td>9-11 W</td><td>Salón, cocina</td></tr>
<tr><td>100 W</td><td>1.521 lm</td><td>13-15 W</td><td>Techo de estancia grande</td></tr></table></div>
<p>Desde septiembre de 2021, las bombillas llevan la <b>etiqueta energética de la A a la G</b> (Reglamento (UE) 2019/2015), que se calcula con los lúmenes por vatio: hacen falta 210 lm/W para la A, 185 para la B, 160 para la C, 135 para la D, 110 para la E y 85 para la F. Por eso la mayoría de las LED normales, con unos 90-110 lm/W, salen con una <b>E o una F</b>: no es que gasten mucho, es que la escala se hizo exigente para dejar margen a las LED que vendrán. Una LED de 806 lm y 9 W (90 lm/W) es de clase F y aun así gasta un 85 % menos que la incandescente de 60 W. El código QR de la etiqueta lleva a su ficha en la base de datos europea EPREL, con la potencia y los lúmenes medidos.</p>
<p><b>Ejemplo:</b> dos LED de 806 lm, una de 9 W (F) y otra de 6 W (D), encendidas 4 horas al día. La de 6 W gasta 4,4 kWh menos al año: unos 66 céntimos a 0,15 €/kWh. Compensa si cuesta poco más; si la diferencia de precio es de varios euros, tardas años en recuperarla.</p>
<h2>Cómo se calcula el ahorro</h2>""")
_lzf("ahorro-led", [("¿Por qué mi bombilla LED tiene una F en la etiqueta energética?", "Porque desde 2021 la escala va de la A a la G y es muy exigente: la A pide 210 lúmenes por vatio y una LED corriente da unos 90-110, que es una E o una F. Aun así, una LED de clase F gasta alrededor de un 85 % menos que una incandescente que dé la misma luz."),
 ("¿Cuántos lúmenes necesito para un salón?", "Como referencia, entre 100 y 200 lúmenes por metro cuadrado para una luz general cómoda: unos 2.000-3.000 lm en un salón de 15-20 m², repartidos entre la lámpara de techo y las de apoyo. Una bombilla de 806 lm equivale a la antigua de 60 W.")])


# --- Guía (20/12/2026, tras el rechazo de AdSense por «contenido de poco valor»): primera guía larga y original de GastoLuz ---
S['tools'].append(("guia-bajar-factura-luz-invierno", "Guía: bajar la factura de la luz en invierno", "Los 10 cambios que más ahorran en invierno, con cifras y una calculadora del gasto de la calefacción.", "Guía"))
for _c in S['cats']:
    if _c[0] == "precio":
        _c[3].append("guia-bajar-factura-luz-invierno")
S['src']["guia-bajar-factura-luz-invierno"] = [_IDAE, _REE, _CNMC]
P.append(("guia-bajar-factura-luz-invierno", "Cómo bajar la factura de la luz en invierno: 10 cambios con cifras",
"Guía práctica para pagar menos luz en invierno: horarios del PVPC, calefacción, potencia contratada, bono social y aparatos, con ejemplos en euros y una calculadora.",
"""<p class="lead">En invierno la factura de la luz sube por dos motivos: encendemos más aparatos que calientan y los usamos justo en las horas más caras, al caer la tarde. Esta guía ordena los cambios por lo que ahorran en una casa normal, con cifras y sin trucos milagro.</p>
<h2>Calcula lo que te cuesta un aparato de calor</h2>
<div class="card"><div class="grid">
<div><label for="w">Potencia del aparato (vatios)</label><input id="w" inputmode="numeric" value="1500"></div>
<div><label for="h">Horas encendido al día</label><input id="h" inputmode="decimal" value="5"></div>
<div><label for="d">Días al mes</label><input id="d" inputmode="numeric" value="30"></div>
<div><label for="pr">Precio de la luz con impuestos (€/kWh)</label><input id="pr" inputmode="decimal" value="0,20"></div>
</div><div class="res" id="r" aria-live="polite"></div></div>
<p>El precio de cada hora de hoy lo tienes en el <a href="precio-luz-hoy.html">precio de la luz hoy</a>. Si no sabes la potencia, mira la etiqueta del aparato: un radiador de aceite o un calefactor suelen tener entre 1.000 y 2.500 W; un panel de bajo consumo, entre 500 y 1.000 W.</p>
<h2>1. Usa los aparatos que más gastan en horas valle</h2>
<p>Con la tarifa regulada (PVPC), el precio cambia cada hora y los peajes tienen tres tramos: <b>punta</b> de 10 a 14 h y de 18 a 22 h, <b>llano</b> de 8 a 10 h, de 14 a 18 h y de 22 a 24 h, y <b>valle</b> de 0 a 8 h y todo el fin de semana y los festivos nacionales. La lavadora, el lavavajillas, la secadora y el termo programados de madrugada o el sábado y el domingo suelen costar bastante menos que a las 20:00. Si tienes tarifa de precio fijo del mercado libre, este punto no te ahorra nada: el precio es el mismo a todas horas.</p>
<h2>2. Baja un grado el termostato</h2>
<p>El IDAE calcula que cada grado de más en la calefacción aumenta el consumo en torno a un <b>7 %</b>. Pasar de 22 a 20 ºC recorta alrededor de un 14 % del gasto de calefacción sin cambiar nada más. Para el día, entre 19 y 21 ºC es suficiente; de noche, basta con 15-17 ºC o apagarla y abrigarse en la cama.</p>
<h2>3. Calienta la habitación en la que estás, no toda la casa</h2>
<p>Un radiador eléctrico de 1.500 W encendido 5 horas al día gasta 225 kWh al mes: unos <b>45 €</b> a 0,20 €/kWh. Si con la puerta cerrada te basta con 3 horas, se queda en 27 €: 18 € menos al mes. Cerrar puertas, bajar persianas al anochecer y poner burletes en las ventanas que dejan pasar aire hacen que el mismo calor dure más.</p>
<h2>4. Revisa qué calefacción te sale más barata</h2>
<p>No todas cuestan lo mismo por cada kWh de calor: una bomba de calor (aire acondicionado con modo calor o aerotermia) da 3 o 4 kWh de calor por cada kWh de luz, mientras que un radiador o un calefactor dan solo 1. Por eso, si ya tienes un split, usarlo en modo calor suele ser bastante más barato que un radiador. Lo comparamos con cifras en <a href="calefaccion-mas-barata.html">¿cuál es la calefacción más barata?</a> y frente al butano en <a href="estufa-butano-vs-electrica.html">butano, radiador o bomba de calor</a>.</p>
<h2>5. Ajusta la potencia contratada</h2>
<p>La potencia se paga todos los días, gastes o no. Con los precios habituales del término de potencia (unos 0,10 €/kW·día en punta y 0,04 €/kW·día en valle), cada kW contratado cuesta alrededor de <b>50 € al año</b> antes de impuestos. Si nunca te salta el automático, quizá te sobre potencia; si te salta al juntar horno y calefacción, mejor reparte el uso que subirla. Te ayuda la <a href="potencia-contratada.html">calculadora de potencia</a>.</p>
<h2>6. Compara PVPC y precio fijo con tu factura</h2>
<p>Ninguna de las dos es siempre más barata: depende de cuánto consumes y de a qué horas. Con los kWh de punta, llano y valle de tu factura lo puedes comprobar en <a href="pvpc-o-tarifa-fija.html">¿PVPC o tarifa fija?</a>. Antes de cambiar, mira si la oferta tiene permanencia o servicios añadidos que encarecen el recibo. Las ofertas de todas las compañías se pueden comparar en el comparador oficial de la CNMC.</p>
<h2>7. Comprueba si tienes derecho al bono social</h2>
<p>Los hogares con pocos ingresos, las familias numerosas y los pensionistas con la pensión mínima pueden pedir el bono social, que descuenta un porcentaje de la factura en la tarifa regulada. Mira los requisitos y cuánto te descontarían en la <a href="bono-social-luz.html">calculadora del bono social</a>.</p>
<h2>8. Cuidado con los aparatos que calientan agua</h2>
<p>Después de la calefacción, el agua caliente es lo que más pesa en invierno: una ducha larga con termo eléctrico puede costar más que un día de nevera. Bajar el termo a unos 55-60 ºC, ducharse unos minutos menos y usar una alcachofa de bajo caudal se nota en el recibo. Lo calculas en <a href="coste-ducha-termo.html">coste de una ducha con termo</a>.</p>
<h2>9. Mantas y toalleros: bien usados, ahorran</h2>
<p>Una manta eléctrica gasta muy poco (unos 60-100 W) comparada con calentar el dormitorio entero, así que puede sustituir a la calefacción por la noche. El toallero, en cambio, gasta mucho si se deja encendido todo el día: mejor con temporizador. Lo tienes en <a href="consumo-manta-electrica.html">consumo de la manta eléctrica</a> y <a href="consumo-toallero-electrico.html">consumo del toallero</a>.</p>
<h2>10. Luces y pequeños consumos</h2>
<p>En invierno pasamos más horas con la luz encendida. Cambiar las bombillas que más usas a LED gasta hasta un 80 % menos que una halógena, y las luces de Navidad LED apenas suman unos céntimos en toda la temporada. Lo calculas en <a href="ahorro-led.html">ahorro al cambiar a LED</a> y <a href="consumo-luces-navidad.html">consumo de las luces de Navidad</a>.</p>
<h2>Ejemplo: una casa de 70 m² en enero</h2>
<p>Una familia calienta el salón con un radiador de 2.000 W cinco horas al día y paga la luz a 0,20 €/kWh: son 300 kWh y <b>60 € al mes</b> solo de calefacción. Bajando el termostato de 22 a 20 ºC (−14 %) y encendiéndolo una hora menos al día, el radiador gasta unos 206 kWh: unos <b>41 €</b>, casi 20 € menos al mes sin pasar frío.</p>""",
[("¿Qué es lo que más gasta en invierno?", "En la mayoría de las casas con calefacción eléctrica, la calefacción: un radiador de 1.500-2.000 W varias horas al día puede suponer más de la mitad del recibo. Detrás van el agua caliente con termo eléctrico, la cocina y la secadora."),
 ("¿A qué hora es más barata la luz en invierno?", "Con PVPC, de madrugada (de 0 a 8 h, tramo valle) y, muchos días, a mediodía, cuando hay mucha producción solar. Las más caras suelen ser las de la tarde-noche, entre las 18 y las 22 h. Los fines de semana y festivos nacionales todo el día es tramo valle."),
 ("¿A qué temperatura debo poner la calefacción?", "Entre 19 y 21 ºC de día y 15-17 ºC de noche. Según el IDAE, cada grado de más supone alrededor de un 7 % más de consumo."),
 ("¿Bajar la potencia contratada ahorra dinero?", "Sí, porque la potencia se paga cada día aunque no gastes: cada kW cuesta unos 50 € al año con los precios habituales. Solo conviene si no te salta el automático con tu uso normal.")],
"Cómo bajar la factura de la luz en invierno",
"""const g=id=>parseFloat((document.getElementById(id).value||'0').replace(',','.'))||0,eu=x=>x.toLocaleString('es-ES',{minimumFractionDigits:2,maximumFractionDigits:2})+' €';
function c(){const kwh=g('w')/1000*g('h')*g('d'),cost=kwh*g('pr');document.getElementById('r').innerHTML='<b>'+eu(cost)+' al mes</b> ('+kwh.toLocaleString('es-ES',{maximumFractionDigits:0})+' kWh). Bajando 1 ºC ahorras unos '+eu(cost*0.07)+' al mes; con 2 ºC, '+eu(cost*0.14)+'. Una hora menos al día: '+eu(g('w')/1000*g('d')*g('pr'))+' menos.';}
['w','h','d','pr'].forEach(i=>document.getElementById(i).addEventListener('input',c));c();"""))


# --- Guía 2 (20/12/2026): PVPC o mercado libre ---
S['tools'].append(("guia-pvpc-o-mercado-libre", "Guía: PVPC o mercado libre", "Qué tarifa te conviene según cómo consumes, con ejemplos y los errores que encarecen el recibo.", "Guía"))
for _c in S['cats']:
    if _c[0] == "precio":
        _c[3].append("guia-pvpc-o-mercado-libre")
S['src']["guia-pvpc-o-mercado-libre"] = [_CNMC, _REE, ("BOE: Real Decreto 446/2023, que cambia la fórmula del PVPC", "https://www.boe.es/")]
P.append(("guia-pvpc-o-mercado-libre", "PVPC o mercado libre: cuál te conviene y cómo decidir",
"Guía para elegir entre la tarifa regulada PVPC y una tarifa del mercado libre según tu consumo y tus horarios, con ejemplos, el bono social y las trampas más comunes.",
"""<p class="lead">En España hay dos formas de pagar la luz en casa: la tarifa regulada (PVPC), cuyo precio cambia cada hora, y las tarifas del mercado libre, con el precio que fija cada compañía. Ninguna es siempre más barata. Esta guía te ayuda a decidir con tu propia factura en la mano.</p>
<h2>Qué es cada una, en dos líneas</h2>
<ul><li><b>PVPC (tarifa regulada):</b> solo para potencias de hasta 10 kW y solo con las comercializadoras de referencia. El precio de la energía cambia cada hora y lo publica Red Eléctrica el día anterior. Desde 2024 una parte se calcula con precios a plazo, lo que suaviza los picos: en 2026 es el 55 % según el Real Decreto 446/2023.</li>
<li><b>Mercado libre:</b> lo ofrece cualquier comercializadora. Suele ser un precio fijo por kWh (uno solo o uno por tramo horario) durante un tiempo, y a veces lleva servicios añadidos o permanencia.</li></ul>
<h2>Cuándo suele salir mejor el PVPC</h2>
<ul><li>Si puedes mover consumo a las horas baratas: lavadora, lavavajillas, termo o coche eléctrico de madrugada, a mediodía o el fin de semana.</li>
<li>Si tienes derecho al <a href="bono-social-luz.html">bono social</a>: solo se aplica con la tarifa regulada.</li>
<li>Si prefieres no depender de una oferta que puede cambiar al terminar la promoción.</li></ul>
<h2>Cuándo suele salir mejor una tarifa fija</h2>
<ul><li>Si gastas mucho en las horas caras, de 18 a 22 h, y no puedes cambiar tus horarios.</li>
<li>Si quieres pagar lo mismo cada mes y que un pico de precios no te pille.</li>
<li>Si encuentras una oferta sin permanencia con un precio por kWh claramente por debajo de la media del PVPC de los últimos meses.</li></ul>
<h2>Cómo decidir con tu factura en 5 minutos</h2>
<ol><li>Busca en tu factura los kWh consumidos en <b>punta, llano y valle</b> del último mes (o mejor, de varios).</li>
<li>Apunta el precio por kWh (o los tres precios) de la oferta fija que te interesa y si tiene cuota o servicios añadidos.</li>
<li>Mete los datos en la calculadora <a href="pvpc-o-tarifa-fija.html">¿PVPC o tarifa fija?</a>: compara el término de energía con el PVPC real de Red Eléctrica.</li>
<li>Repite con un mes de invierno y uno de verano: un solo mes puede engañar.</li></ol>
<h2>Ejemplo</h2>
<p>Un piso consume 250 kWh al mes: 30 % en punta, 30 % en llano y 40 % en valle. Si con PVPC el kWh le sale de media a 0,15 € en punta, 0,12 € en llano y 0,08 € en valle, la energía cuesta 11,25 + 9 + 8 = <b>28,25 € al mes</b> (antes de potencia e impuestos). Una oferta fija a 0,13 €/kWh costaría <b>32,50 €</b>: el PVPC gana por 4,25 € al mes. Si el mismo hogar consumiera el 60 % en punta, la balanza podría darse la vuelta. Por eso hay que hacer la cuenta con tus porcentajes.</p>
<h2>Trampas que encarecen el recibo</h2>
<ul><li><b>Precio de bienvenida:</b> una rebaja los primeros meses que luego sube. Mira el precio que tendrás después.</li>
<li><b>Servicios añadidos:</b> mantenimiento, seguros o asistencia que se cobran aparte y a veces no pediste.</li>
<li><b>Comparar solo la energía:</b> el término de potencia también cambia entre compañías y se paga cada día. Revisa cuánta necesitas en <a href="potencia-contratada.html">qué potencia contratar</a>.</li>
<li><b>Permanencia:</b> lee si hay penalización por irte antes.</li></ul>
<p>Cambiar de compañía o de tarifa es gratis y no corta la luz: lo gestiona la nueva comercializadora. Para comparar todas las ofertas, el comparador oficial de la CNMC es la referencia. Y para ver cuánto pagarías en total, usa la <a href="calcular-factura-luz.html">calculadora de la factura</a>.</p>""",
[("¿Qué es mejor, PVPC o mercado libre?", "Depende de cuánto consumes y a qué horas. El PVPC suele salir mejor si puedes usar los aparatos en horas valle o tienes bono social; una tarifa fija, si consumes mucho por la tarde y quieres pagar siempre lo mismo."),
 ("¿Puedo tener bono social en el mercado libre?", "No. El bono social solo se aplica con la tarifa regulada PVPC de una comercializadora de referencia."),
 ("¿Cuesta algo cambiar de tarifa o compañía?", "No, el cambio es gratuito y no hay corte de suministro. Solo revisa si tu contrato actual tiene permanencia.")],
"PVPC o mercado libre: cuál te conviene y cómo decidir"))


# --- Guía 3 (20/12/2026): leer la factura de la luz ---
S['tools'].append(("guia-entender-factura-luz", "Guía: cómo leer tu factura de la luz", "Qué es cada línea del recibo, de dónde sale cada euro y qué revisar para no pagar de más.", "Guía"))
for _c in S['cats']:
    if _c[0] == "precio":
        _c[3].append("guia-entender-factura-luz")
S['src']["guia-entender-factura-luz"] = [_CNMC, _REE, _IDAE]
P.append(("guia-entender-factura-luz", "Cómo leer la factura de la luz línea a línea (con ejemplo)",
"Guía para entender tu factura de la luz: potencia, energía, bono social, impuesto eléctrico, contador e IVA, con un ejemplo en euros y qué revisar para no pagar de más.",
"""<p class="lead">La factura de la luz parece complicada, pero casi todas tienen las mismas seis líneas. Si sabes qué es cada una, puedes comprobar en dos minutos si te están cobrando bien y dónde puedes ahorrar.</p>
<h2>Las seis líneas de tu factura</h2>
<ol><li><b>Término de potencia.</b> Lo que pagas por tener contratados unos kW, gastes o no: kW × días × precio (uno para punta y otro para valle). Es la parte fija.</li>
<li><b>Término de energía.</b> Los kWh que has consumido por su precio. Con PVPC el precio cambia cada hora; con tarifa fija, es el que pone tu contrato.</li>
<li><b>Financiación del bono social.</b> Unos céntimos al día que pagan todos los consumidores para financiar los descuentos de los hogares vulnerables.</li>
<li><b>Impuesto eléctrico.</b> El 5,11269632 % de la suma de potencia, energía y bono social, con un mínimo de 1 € por cada 1.000 kWh en viviendas.</li>
<li><b>Alquiler del contador.</b> Si es de la distribuidora, unos 0,81 € al mes (0,02663 € al día) para un contador digital monofásico.</li>
<li><b>IVA.</b> El 21 % en la península y Baleares sobre todo lo anterior; en Canarias se aplica el IGIC y en Ceuta y Melilla el IPSI.</li></ol>
<h2>Ejemplo con números</h2>
<p>Una vivienda con 3,45 kW contratados, 30 días y 270 kWh consumidos a 0,15 €/kWh: potencia 14,49 € (3,45 × 30 × 0,14), energía 40,50 €, bono social 0,74 € e impuesto eléctrico 2,85 €. Con el contador y el 21 % de IVA, la factura queda en unos <b>72 €</b>. Haz la cuenta con tus datos en la <a href="calcular-factura-luz.html">calculadora de la factura</a>.</p>
<h2>Qué revisar cada vez</h2>
<ul><li><b>Lectura real o estimada.</b> Si pone «estimada», el consumo no es el real: compara con la lectura de tu contador.</li>
<li><b>Días facturados.</b> Una factura de 33 días no es comparable con una de 28: divide entre los días para ver el gasto diario.</li>
<li><b>Servicios añadidos.</b> Mantenimiento, seguros o asistencias que a veces no recuerdas haber contratado. Se pueden dar de baja.</li>
<li><b>Potencia contratada.</b> Si nunca te salta el automático, quizá te sobra: cada kW cuesta unos 50 € al año. Compruébalo en <a href="potencia-contratada.html">qué potencia contratar</a>.</li>
<li><b>Tipo de tarifa.</b> Si es PVPC o mercado libre, y si te compensa cambiar: <a href="guia-pvpc-o-mercado-libre.html">PVPC o mercado libre</a>.</li></ul>
<h2>Dónde se va tu dinero</h2>
<p>En la mayoría de los hogares, más de la mitad de la factura es energía y el resto, potencia e impuestos. Para bajar la parte de energía hay que mover consumo a horas baratas y gastar menos en calefacción y agua caliente (lo explicamos en <a href="guia-bajar-factura-luz-invierno.html">cómo bajar la factura en invierno</a>). Para saber qué aparato pesa más, usa el <a href="consumo-electrodomesticos.html">consumo de electrodomésticos</a>, y para el precio de cada hora, el <a href="precio-luz-hoy.html">precio de la luz hoy</a>.</p>""",
[("¿Por qué pago potencia si no gasto?", "Porque el término de potencia paga la capacidad que tienes reservada en la red, la uses o no. Es la parte fija de la factura."),
 ("¿Cuánto es el impuesto eléctrico?", "El 5,11269632 % de la suma de potencia, energía y bono social, con un mínimo de 1 € por cada 1.000 kWh consumidos en viviendas."),
 ("¿Qué significa lectura estimada?", "Que la distribuidora no ha leído tu contador y ha calculado el consumo. Se regulariza en la siguiente lectura real.")],
"Cómo leer la factura de la luz línea a línea"))


# --- Enlaces a las guías desde sus calculadoras (20/12/2026) ---
_GL = {'guia-bajar-factura-luz-invierno': ['calefaccion-mas-barata', 'coste-calefaccion-electrica', 'estufa-butano-vs-electrica', 'consumo-manta-electrica', 'consumo-toallero-electrico', 'coste-ducha-termo'], 'guia-pvpc-o-mercado-libre': ['pvpc-o-tarifa-fija', 'precio-luz-hoy', 'bono-social-luz', 'potencia-contratada'], 'guia-entender-factura-luz': ['calcular-factura-luz', 'potencia-contratada', 'consumo-electrodomesticos', 'precio-luz-hoy']}
_GT = {t[0]: (lambda x: x[:1].upper() + x[1:])(t[1].replace("Guía: ", "")) for t in S['tools'] if t[0].startswith("guia-")}
_by = {}
for _g, _ps in _GL.items():
    for _s in _ps:
        _by.setdefault(_s, []).append(_g)
for _i, _p in enumerate(P):
    if _p[0] in _by and 'class="relguia"' not in _p[3]:
        _l = " · ".join(f'<a href="{_g}.html">{_GT[_g]}</a>' for _g in _by[_p[0]] if _g in _GT)
        _p = list(_p); _p[3] = _p[3] + f'<p class="relguia" style="margin-top:22px"><b>Guía relacionada:</b> {_l}</p>'; P[_i] = tuple(_p)


# --- Mejoras (22/12/2026, 6:23; foco de Pedro: visitas y AdSense) ---
# Bono social: el Consejo de Ministros del 21/12/2026 aprobó un real decreto-ley que mantiene el 42,5 % y el 57,5 % hasta el 31/01/2027
# (noticiastrabajo.es y eleconomista.es, 21/12/2026; número de RDL y BOE pendientes de confirmar). La calculadora pasa a 35/50 % desde el 1/2/2027.
def _rep_all(slug, old, new):
    for k, t in enumerate(P):
        if t[0] == slug:
            l = [x.replace(old, new) if isinstance(x, str) else x for x in t]
            assert l != list(t), (slug, old); P[k] = tuple(l); return
    raise KeyError(slug)
_rep_all("bono-social-luz", "function pc(){const d=new Date(),f=d.getFullYear()>2026;", "function pc(){const d=new Date(),f=d>=new Date(2027,1,1);")
_rep_all("bono-social-luz", """<p>Los descuentos reforzados del 42,5 % y el 57,5 % terminan el <b>31 de diciembre de 2026</b>. A 15 de diciembre de 2026 no nos consta ninguna prórroga publicada en el BOE. Si no la hay, desde el <b>1 de enero de 2027</b> se aplican""",
"""<p><b>Actualización del 22 de diciembre de 2026:</b> el Consejo de Ministros aprobó el lunes 21 de diciembre un real decreto-ley que <b>prorroga hasta el 31 de enero de 2027</b> los descuentos reforzados del 42,5 % (consumidor vulnerable) y el 57,5 % (vulnerable severo), junto con la prohibición de cortar la luz, el gas y el agua a los hogares vulnerables. Entra en vigor cuando se publique en el <a href="https://www.boe.es/" rel="noopener" target="_blank">BOE</a>. Así que en enero <b>no cambia nada</b>: tu factura sigue con el mismo descuento.</p>
<p>Si no hay otra prórroga, desde el <b>1 de febrero de 2027</b> se aplicarían""")
_rep_all("bono-social-luz", "<th>Descuento en 2026</th><th>Desde 2027, sin prórroga</th>", "<th>Hasta el 31/01/2027</th><th>Desde febrero, sin otra prórroga</th>")
_rep_all("bono-social-luz", "La calculadora cambia sola a los porcentajes de 2027 a partir del 1 de enero; si el Gobierno aprueba una prórroga, la actualizaremos.", "La calculadora usa el 42,5 % y el 57,5 % hasta el 31 de enero de 2027 y cambia sola a los porcentajes ordinarios el 1 de febrero; si se aprueba otra prórroga, la actualizaremos.")
_lz("bono-social-luz", 4, lambda f, _o="Si no se aprueba una prórroga, el 35 % para los consumidores vulnerables y el 50 % para los vulnerables severos, los porcentajes del Real Decreto 897/2017. Los actuales, 42,5 % y 57,5 %, terminan el 31 de diciembre de 2026. A 15 de diciembre no nos consta ninguna prórroga publicada.", _n="En enero de 2027, lo mismo que ahora: el Gobierno aprobó el 21 de diciembre de 2026 prorrogar el 42,5 % para los consumidores vulnerables y el 57,5 % para los vulnerables severos hasta el 31 de enero de 2027. Si no hay otra prórroga, desde el 1 de febrero bajan al 35 % y al 50 % del Real Decreto 897/2017.": [(q, _n if a == _o else a) for q, a in f])
_seo({'bono-social-luz': ('Bono social de la luz 2027: prorrogado el 42,5 % en enero', 'El descuento del 42,5 % y el 57,5 % sigue hasta el 31 de enero de 2027 (prórroga aprobada el 21/12). Calcula cuánto te descuentan y si tu renta cumple el límite.')})
_lzf("bono-social-luz", [("¿Se ha prorrogado el bono social de la luz para 2027?", "Sí, de momento hasta el 31 de enero de 2027: el Consejo de Ministros lo aprobó el 21 de diciembre de 2026 con un real decreto-ley que mantiene los descuentos del 42,5 % y el 57,5 %. Entra en vigor al publicarse en el BOE.")], True)

# Consumo de electrodomésticos (9 vistas, en el menú de más usadas): frigorífico coherente con su FAQ, consumo en espera y ejemplo de una casa de tres personas mes a mes
_rep_all("consumo-electrodomesticos", "<td>Frigorífico combi A++ (encendido siempre)</td><td>25-35</td><td>3,75-5,25 €</td>", "<td>Frigorífico combi (encendido siempre)</td><td>15-30</td><td>2,25-4,50 €</td>")
_lza("consumo-electrodomesticos", "<h2>Calcula el gasto de luz de toda tu casa</h2>", """<h2>Lo que gastan los aparatos apagados (modo espera)</h2>
<p>Muchos aparatos siguen consumiendo con el piloto encendido. Los nuevos gastan menos de 1 W en espera por las normas europeas de ecodiseño, pero hay excepciones que suman: el <b>decodificador</b> de la tele (8-15 W, casi lo mismo encendido que apagado), la <b>consola en modo de inicio rápido</b> (10-15 W), la barra de sonido, el ordenador en suspensión y los equipos de más de diez años.</p>
<div style="overflow-x:auto"><table><tr><th>Consumo en espera continuo</th><th>kWh al mes</th><th>kWh al año</th><th>€ al año (0,15 €/kWh)</th></tr>
<tr><td>5 W (casa con aparatos nuevos)</td><td>3,7</td><td>44</td><td>6,57 €</td></tr>
<tr><td>15 W (decodificador y consola en reposo)</td><td>11</td><td>131</td><td>19,71 €</td></tr>
<tr><td>27 W (lo habitual con varios equipos)</td><td>20</td><td>237</td><td>35,48 €</td></tr>
<tr><td>50 W (aparatos antiguos, PC en suspensión)</td><td>37</td><td>438</td><td>65,70 €</td></tr></table></div>
<p><b>Cómo medirlo:</b> mira tu contador (o la app de tu distribuidora) a las 4 de la madrugada, con todo apagado salvo el frigorífico. Si el consumo de esa hora pasa de 0,1 kWh, hay aparatos que se pueden desenchufar. Una regleta con interruptor para la tele, el decodificador y la consola corta de golpe la mayor parte. El router y el frigorífico, mejor dejarlos siempre encendidos.</p>
<h2>Ejemplo: cuánto gasta al mes una casa de tres personas</h2>
<p>Un piso con frigorífico combi, cocina eléctrica, lavadora y lavavajillas, sin calefacción ni termo eléctricos. Precio de la energía: 0,15 €/kWh con impuestos.</p>
<div style="overflow-x:auto"><table><tr><th>Aparato y uso</th><th>kWh al mes</th><th>€ al mes</th></tr>
<tr><td>Vitrocerámica o inducción</td><td>35</td><td>5,25 €</td></tr>
<tr><td>Frigorífico combi</td><td>22</td><td>3,30 €</td></tr>
<tr><td>Aparatos en espera (27 W continuos)</td><td>20</td><td>3,00 €</td></tr>
<tr><td>Lavadora, 5 lavados a 40 °C por semana</td><td>18</td><td>2,70 €</td></tr>
<tr><td>Lavavajillas, 5 programas eco por semana</td><td>18</td><td>2,70 €</td></tr>
<tr><td>Horno, 3 horas por semana</td><td>15</td><td>2,25 €</td></tr>
<tr><td>Televisor, 4 horas al día</td><td>12</td><td>1,80 €</td></tr>
<tr><td>Iluminación LED</td><td>10</td><td>1,50 €</td></tr>
<tr><td>Ordenador o portátil</td><td>10</td><td>1,50 €</td></tr>
<tr><td>Router wifi</td><td>7</td><td>1,05 €</td></tr>
<tr><td>Microondas</td><td>5</td><td>0,75 €</td></tr>
<tr><td><b>Total</b></td><td><b>172</b></td><td><b>25,80 €</b></td></tr></table></div>
<p>Con un <b>termo eléctrico</b> para el agua caliente se suman unos 150 kWh: el total pasa a 322 kWh y 48,30 € al mes de energía. Con radiadores eléctricos en invierno puede doblarse otra vez; calcula los tuyos en <a href="coste-calefaccion-electrica.html">cuánto gasta la calefacción eléctrica</a>. A la energía hay que sumar el término de potencia y el alquiler del contador: la factura completa sale en <a href="calcular-factura-luz.html">calcular la factura de la luz</a>.</p>
<p>Lo que más se nota al recortar: los aparatos que calientan (horno, secadora, termo) y lo que está encendido las 24 horas (frigorífico y equipos en espera). Cambiar las últimas halógenas por LED ahorra poco en euros pero se recupera en meses: lo ves en el <a href="ahorro-led.html">ahorro con bombillas LED</a>.</p>
<h2>Calcula el gasto de luz de toda tu casa</h2>""")
_lzf("consumo-electrodomesticos", [("¿Cuánto gastan los aparatos en modo espera?", "Los nuevos, menos de 1 W cada uno. Pero un decodificador, una consola en inicio rápido y varios equipos antiguos pueden sumar 25-30 W continuos: unos 20 kWh al mes y más de 35 € al año a 0,15 €/kWh."),
 ("¿Cuántos kWh gasta al mes una casa de 3 personas?", "Sin calefacción ni termo eléctricos, unos 170 kWh al mes con cocina eléctrica, lavadora y lavavajillas (unos 26 € de energía a 0,15 €/kWh). Con termo eléctrico, unos 320 kWh. Tu factura dice los kWh exactos de cada periodo.")])
_lz("consumo-electrodomesticos", 1, "Consumo de electrodomésticos: cuánta luz gasta cada uno al mes | GastoLuz")
_lz("consumo-electrodomesticos", 2, "Calcula en kWh y euros lo que gasta cada electrodoméstico y toda tu casa. Tabla de vatios, consumo en espera y ejemplo de una casa de 3 personas mes a mes.")

# LED (9 vistas): ¿cuánto gasta una bombilla encendida toda la noche?
_lza("ahorro-led", "<h2>Cómo se calcula el ahorro</h2>", """<h2>¿Cuánto gasta una bombilla encendida toda la noche?</h2>
<p>Dejar una luz encendida 8 horas cada noche, con la luz a 0,15 €/kWh con impuestos:</p>
<div style="overflow-x:auto"><table><tr><th>Bombilla</th><th>kWh por noche</th><th>Por noche</th><th>Al mes</th><th>Al año</th></tr>
<tr><td>Incandescente de 60 W</td><td>0,48</td><td>7,2 cént.</td><td>2,16 €</td><td>26,28 €</td></tr>
<tr><td>Halógena de 42 W</td><td>0,34</td><td>5 cént.</td><td>1,51 €</td><td>18,40 €</td></tr>
<tr><td>LED de 8 W (equivale a 60 W)</td><td>0,064</td><td>1 cént.</td><td>0,29 €</td><td>3,50 €</td></tr>
<tr><td>Luz quitamiedos LED de 1 W</td><td>0,008</td><td>0,1 cént.</td><td>0,04 €</td><td>0,44 €</td></tr></table></div>
<p>Con LED, dejar una lámpara encendida de noche (en el pasillo, en el cuarto de un niño o mientras estás de viaje) cuesta unos 3,50 € al año. Con una incandescente antigua, siete veces más. Para la decoración de estas fechas, mira <a href="consumo-luces-navidad.html">cuánto gastan las luces de Navidad</a>, y para el resto de la casa, el <a href="consumo-electrodomesticos.html">consumo de cada electrodoméstico</a>.</p>
<h2>Cómo se calcula el ahorro</h2>""")
_lzf("ahorro-led", [("¿Cuánto gasta una bombilla LED encendida toda la noche?", "Una LED de 8 W encendida 8 horas gasta 0,064 kWh: alrededor de 1 céntimo por noche, 29 céntimos al mes y 3,50 € al año con la luz a 0,15 €/kWh.")])
_rep_all("bono-social-luz", "Porcentajes vigentes hasta el 31/12/2026. Si no se prorrogan, desde 2027 serían el 35 % y el 50 %.", "Porcentajes prorrogados hasta el 31/01/2027. Si no hay otra prórroga, desde febrero serían el 35 % y el 50 %.")
_rep_all("bono-social-luz", "Hasta el <b>31 de diciembre de 2026</b> es del <b>42,5 %</b>", "Hasta el <b>31 de enero de 2027</b> (prórroga aprobada el 21/12/2026) es del <b>42,5 %</b>")
_lz("bono-social-luz", 4, lambda f: [(q.replace("en 2026?", "ahora?"), a.replace("Hasta el 31 de diciembre de 2026, un 42,5 %", "Hasta el 31 de enero de 2027 (prórroga aprobada el 21 de diciembre de 2026), un 42,5 %")) if q == "¿Cuánto descuenta el bono social de la luz en 2026?" else (q, a) for q, a in f])
_rep_all("bono-social-luz", "<h2>Cuánto descuenta el bono social en 2026</h2>", "<h2>Cuánto descuenta el bono social ahora</h2>")


# --- Mejoras (25/12/2026, 6:23; foco de Pedro: visitas y AdSense) ---
# Horno (12 vistas, temporada de asados): cuánto costó el asado el día de Navidad según la hora (PVPC real de REE del 25/12/2026) y horno, freidora o microondas.
# Radiador eléctrico (11 vistas): vatios por metros de la habitación con el coste al mes, radiador toda la noche y H2 duplicado renombrado.
# Factura de la luz (12 vistas): por qué sube la factura de enero, con la misma fórmula de la calculadora.
def _kw(w, mi, du, pre=True):
    return (w / 1000 * 10 / 60 if pre else 0) + w / 1000 * mi / 60 * du
def _e(x, d=2):
    return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
# PVPC del 25/12/2026 (REE, sin impuestos), horas usadas; con impuesto eléctrico e IVA = × 1,0511 × 1,21
_H25 = {14: 0.0950, 15: 0.1001, 16: 0.1406, 20: 0.2106, 21: 0.2133, 22: 0.2113}
def _c25(h0, mins, k):
    s, r, t = 0, mins, 0
    while r > 0:
        f = min(60, r); s += _H25[h0 + t] * f; r -= f; t += 1
    return s / mins * 1.0511 * 1.21 * k
_kc = _kw(2500, 150, .5); _kp = _kw(2500, 60, .55)
_lza("consumo-horno-electrico", "<h2>Cómo gastar menos con el horno</h2>", f"""<h2>Lo que costó el asado el día de Navidad según la hora</h2>
<p>Con la tarifa regulada (PVPC) el precio cambia cada hora, y en invierno la tarde-noche es lo más caro. Con los precios reales de Red Eléctrica del <b>25 de diciembre de 2026</b> (impuestos incluidos), el mismo horno de 2.500 W costó esto:</p>
<div style="overflow-x:auto"><table><tr><th>Receta</th><th>Consumo</th><th>Empezando a las 14:00</th><th>Empezando a las 20:00</th></tr>
<tr><td>Cordero asado, 2 h 30 min a 180 °C (más 10 min de precalentado)</td><td>{_e(_kc)} kWh</td><td>{_e(_c25(14, 160, _kc))} €</td><td>{_e(_c25(20, 160, _kc))} €</td></tr>
<tr><td>Pollo asado, 1 h a 200 °C (más 10 min de precalentado)</td><td>{_e(_kp)} kWh</td><td>{_e(_c25(14, 70, _kp))} €</td><td>{_e(_c25(20, 70, _kp))} €</td></tr></table></div>
<p>Hacer el asado a mediodía costó <b>casi la mitad</b> que meterlo para la cena. En euros no es una fortuna, pero es la misma lógica que en la lavadora, la secadora o los radiadores: lo que se pueda mover a las horas centrales del día sale más barato. Nochevieja (jueves 31) es día laborable, así que de 18:00 a 22:00 se paga además el peaje de punta; si el horno coincide con esa franja, mira antes el <a href="precio-luz-hoy.html">precio de la luz de hoy por horas</a> y prepara lo que puedas antes.</p>
<h2>Horno, freidora de aire o microondas: qué gasta menos</h2>
<p>Para raciones pequeñas, calentar un horno de 60 litros es un desperdicio. Estimación para una ración de dos personas, con la luz a 0,15 €/kWh:</p>
<div style="overflow-x:auto"><table><tr><th>Plato</th><th>Horno de 2.500 W</th><th>Freidora de aire de 1.500 W</th><th>Microondas de 800 W</th></tr>
<tr><td>Patatas o verduras asadas</td><td>25 min a 200 °C: {_e(_kw(2500, 25, .55))} kWh ({_e(_kw(2500, 25, .55) * .15)} €)</td><td>20 min: {_e(1.5 * 20 / 60 * .7)} kWh ({_e(1.5 * 20 / 60 * .7 * .15)} €)</td><td>No se doran</td></tr>
<tr><td>Recalentar las sobras de la cena</td><td>15 min a 180 °C: {_e(_kw(2500, 15, .5))} kWh ({_e(_kw(2500, 15, .5) * .15)} €)</td><td>8 min: {_e(1.5 * 8 / 60 * .7)} kWh ({_e(1.5 * 8 / 60 * .7 * .15)} €)</td><td>4 min: {_e(.8 * 4 / 60 * 1.5)} kWh ({_e(.8 * 4 / 60 * 1.5 * .15, 3)} €)</td></tr></table></div>
<p>Supuestos: el horno precalienta 10 minutos y luego mantiene la temperatura con las resistencias encendidas la mitad del tiempo; la freidora, el 70 %; el microondas consume 1,2 kW de la red para dar 800 W. Para un asado de varios kilos el horno no tiene sustituto, pero para recalentar, el microondas gasta unas diez veces menos. Lo comparas con tus propios tiempos en la calculadora de la <a href="consumo-freidora-aire.html">freidora de aire</a> y, para la placa, en <a href="consumo-induccion-vitroceramica.html">inducción o vitrocerámica</a>.</p>
<h2>Cómo gastar menos con el horno</h2>""")
_lzf("consumo-horno-electrico", [("¿A qué hora es más barato usar el horno?", "Con la tarifa regulada PVPC, normalmente entre las 10:00 y las 17:00, cuando entra la energía solar. El 25 de diciembre de 2026, un cordero de 2 h 30 min costó 0,49 € empezando a las 14:00 y 0,95 € empezando a las 20:00. Con tarifa fija, la hora no cambia el precio salvo que tengas discriminación horaria."),
 ("¿Gasta menos la freidora de aire que el horno?", "Para raciones pequeñas, sí: unas patatas para dos gastan unos 0,35 kWh en la freidora y casi 1 kWh en el horno, porque el horno tiene que calentar un espacio mucho mayor. Para un asado grande no hay comparación posible: no cabe en la freidora.")])

def _cal_tabla():
    r = ""
    for m2, w in ((8, 800), (10, 1000), (12, 1200), (15, 1500), (20, 2000), (25, 2500)):
        kd = w / 1000 * 5 * .6
        r += f"<tr><td>{m2} m²</td><td>{_e(w, 0)} W</td><td>{_e(kd * .15)} €</td><td>{_e(kd * .15 * 30)} €</td></tr>"
    return r
_rep_all("coste-calefaccion-electrica", "<h2>¿Qué calefacción es más barata?</h2>", "<h2>Radiador eléctrico, bomba de calor, pellets o butano: el kWh de calor</h2>")
_lza("coste-calefaccion-electrica", "<h2>¿Qué calefacción eléctrica es más barata?</h2>", f"""<h2>¿Cuántos vatios de radiador necesito para mi habitación?</h2>
<p>Como referencia, en un piso con aislamiento normal y techos de unos 2,5 metros se calculan unos <b>100 W por metro cuadrado</b>. En una casa bien aislada basta con 70-80 W/m²; en una planta baja, una buhardilla o una casa antigua sin aislamiento, mejor 120-130 W/m². Esto es lo que gasta cada habitación encendiendo el radiador 5 horas al día, con el termostato trabajando al 60 % y la luz a 0,15 €/kWh:</p>
<div style="overflow-x:auto"><table><tr><th>Habitación</th><th>Radiador</th><th>Al día</th><th>Al mes</th></tr>{_cal_tabla()}</table></div>
<p>Comprar un radiador más potente del que necesitas no gasta más por sí solo: el termostato lo apaga antes. Lo que dispara la factura son las horas y la temperatura que pides. Un radiador pequeño en una habitación grande, en cambio, va siempre al 100 % y no llega a calentar.</p>
<h2>¿Cuánto cuesta dejar un radiador encendido toda la noche?</h2>
<p>Un radiador de 1.000 W en un dormitorio, 8 horas con el termostato a 18-19 °C (trabajando un 50 % del tiempo), gasta 4 kWh: <b>{_e(4 * .15)} € por noche</b> y unos {_e(4 * .15 * 30, 0)} € al mes. Con el PVPC, la madrugada (de 00:00 a 8:00) va en el tramo valle de peajes, pero en invierno el precio de la energía de esas horas no siempre es bajo: compruébalo en el <a href="precio-luz-hoy.html">precio de la luz de hoy</a>. Para dormir abrigado gastando mucho menos, una <a href="consumo-manta-electrica.html">manta eléctrica</a> de 60-100 W cuesta céntimos por noche.</p>
<h2>¿Qué calefacción eléctrica es más barata?</h2>""")
_lzf("coste-calefaccion-electrica", [("¿Cuántos vatios necesito para calentar una habitación de 12 m²?", "Unos 1.200 W en un piso con aislamiento normal (100 W por metro cuadrado). Si la casa está bien aislada bastan unos 900 W; en una planta baja o una casa antigua, mejor 1.500 W."),
 ("¿Cuánto gasta un radiador de 2.000 W al mes?", "Encendido 5 horas al día con el termostato trabajando al 60 %, gasta 6 kWh al día: 0,90 € diarios y unos 27 € al mes con la luz a 0,15 €/kWh. Sin termostato (al 100 %), unos 45 € al mes.")])

def _fac(kwh, dias):
    pot = 3.45 * dias * 0.14; en = kwh * .15; bs = 0.74 / 30 * dias
    ie = max((pot + en + bs) * 0.0511269632, kwh / 1000); co = 0.02663 * dias
    return (pot + en + bs + ie + co) * 1.21
_lza("calcular-factura-luz", "<h2>¿No sabes cuántos kWh gastas al mes?</h2>", f"""<h2>¿Por qué sube tanto la factura de la luz en enero?</h2>
<p>La factura que llega en enero recoge el consumo de diciembre, y la de febrero, el de enero: los meses con más horas de luz encendida, más horno, más lavadoras con secadora y, en muchas casas, algún radiador o calefactor. Además, diciembre y enero tienen 31 días, y el término de potencia se paga por día. Con la misma fórmula de la calculadora (3,45 kW, energía a 0,15 €/kWh e impuestos):</p>
<div style="overflow-x:auto"><table><tr><th>Mes</th><th>Consumo</th><th>Factura</th></tr>
<tr><td>Un mes normal de 30 días</td><td>270 kWh</td><td>{_e(_fac(270, 30))} €</td></tr>
<tr><td>Diciembre con horno, luces y más lavadoras (31 días)</td><td>330 kWh</td><td>{_e(_fac(330, 31))} €</td></tr>
<tr><td>Enero con un radiador de 1.500 W 3 horas al día (31 días)</td><td>{270 + round(1.5 * 3 * .6 * 31)} kWh</td><td>{_e(_fac(270 + round(1.5 * 3 * .6 * 31), 31))} €</td></tr></table></div>
<p>Un solo radiador usado a diario puede subir la factura más de un 20 %. Antes de echar la culpa a la compañía, compara los kWh de la factura con los del mismo mes del año anterior (vienen en el gráfico de consumo). Si la subida es por calefacción, mira <a href="coste-calefaccion-electrica.html">cuánto gasta tu radiador eléctrico</a> y qué alternativa sale más barata en <a href="calefaccion-mas-barata.html">¿cuál es la calefacción más barata?</a>; si quieres saber qué más pesa, suma tus aparatos en el <a href="consumo-electrodomesticos.html">consumo de electrodomésticos</a>. Y en la <a href="guia-bajar-factura-luz-invierno.html">guía para bajar la factura en invierno</a> tienes diez cambios con cifras.</p>
<h2>¿No sabes cuántos kWh gastas al mes?</h2>""")
_lzf("calcular-factura-luz", [("¿Por qué me ha llegado más cara la factura de la luz en invierno?", "Casi siempre por más consumo: calefacción eléctrica, más horas de luz, horno y secadora. Además, los meses de 31 días suman más término de potencia. Compara los kWh con el mismo mes del año anterior: con 3,45 kW, pasar de 270 kWh a 350 kWh en un mes de 31 días sube la factura de unos 72 € a unos 88 €.")])

# FAQ repetidas en una misma página (p. ej. LED): se queda la última versión de cada pregunta.
for _i, _p in enumerate(P):
    if len(_p) > 4 and _p[4]:
        _seen = {}
        for _q, _a in _p[4]:
            _seen.pop(_q, None); _seen[_q] = _a
        if len(_seen) != len(_p[4]):
            _p = list(_p); _p[4] = list(_seen.items()); P[_i] = tuple(_p)


# --- Mejoras (29/12/2026, 6:23; foco de Pedro: visitas y AdSense) ---
import datetime as _dt
_DSL = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
_MSL = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
def _nfl(x, n=2):
    return f"{x:,.{n}f}".replace(",", "X").replace(".", ",").replace("X", ".")

# 1) Precio de la luz hoy (12 vistas): la tabla «Navidad» pasa a todos los días de 2027 con las 24 horas en valle (2.0TD: fines de semana y
#    festivos nacionales de fecha fija no sustituibles, Circular 3/2020 de la CNMC). Viernes Santo no entra por no tener fecha fija.
_V27 = [("Año Nuevo", _dt.date(2027, 1, 1)), ("Reyes", _dt.date(2027, 1, 6)), ("Fiesta del Trabajo", _dt.date(2027, 5, 1)), ("Asunción", _dt.date(2027, 8, 15)),
        ("Fiesta Nacional", _dt.date(2027, 10, 12)), ("Todos los Santos", _dt.date(2027, 11, 1)), ("Constitución", _dt.date(2027, 12, 6)),
        ("Inmaculada", _dt.date(2027, 12, 8)), ("Navidad", _dt.date(2027, 12, 25))]
def _v27():
    r = ""
    for n, d in _V27:
        nota = "Ya era valle por ser fin de semana" if d.weekday() > 4 else "Día laborable que pasa a valle entero"
        r += f"<tr><td>{n}</td><td>{_DSL[d.weekday()]} {d.day} de {_MSL[d.month - 1]}</td><td>{nota}</td></tr>"
    return r
def _plh(b):
    i = b.index("<h2>El precio de la luz en Navidad: qué días son más baratos</h2>"); j = b.index("<h2>Cómo pagar menos luz en invierno</h2>")
    nv = ""
    if _dt.date.today() <= _dt.date(2026, 12, 31):
        nv = "<p><b>Ojo con Nochevieja</b>: el jueves 31 de diciembre es laborable, con horas punta de 18:00 a 22:00, justo cuando se cocina la cena. El viernes 1 de enero, en cambio, todo el día va en valle: si puedes, deja para ese día la lavadora, el lavavajillas y la plancha.</p>"
    return b[:i] + f"""<h2>Días de 2027 con todas las horas en valle</h2>
<p>En la tarifa 2.0TD (la de casi todas las casas, con PVPC o con el mercado libre por tramos) los <b>sábados, domingos y festivos nacionales de fecha fija</b> todas las horas van en el tramo <b>valle</b> de peajes y cargos, el más barato. Es lo que fija la Circular 3/2020 de la CNMC. En 2027 son estos festivos:</p>
<div style="overflow-x:auto"><table><tr><th>Festivo</th><th>Día</th><th>Qué supone</th></tr>{_v27()}</table></div>
<p>De los nueve, {sum(1 for _, d in _V27 if d.weekday() > 4)} caen en fin de semana, así que en 2027 hay <b>{sum(1 for _, d in _V27 if d.weekday() < 5)} días laborables extra</b> con la luz en valle todo el día. No entran el Jueves ni el Viernes Santo (25 y 26 de marzo), porque no tienen fecha fija, ni los festivos de tu comunidad o de tu pueblo: esos días los peajes son los de un día laborable normal, aunque no trabajes. El precio de la energía del PVPC, que cambia cada hora, suele bajar también en festivo porque hay menos demanda.</p>
{nv}<p>Para ver lo que te cuesta cada aparato en una hora valle o punta, usa la calculadora de <a href="consumo-electrodomesticos.html">consumo de electrodomésticos</a> y, para el total del mes, la de la <a href="calcular-factura-luz.html">factura de la luz</a>.</p>
""" + b[j:]
_lz("precio-luz-hoy", 3, _plh)
_lz("precio-luz-hoy", 4, lambda f: list(f) + [
    ("¿El Viernes Santo es hora valle todo el día?", "No. En la tarifa 2.0TD solo van en valle todo el día los sábados, domingos y festivos nacionales de fecha fija. El Viernes Santo (26 de marzo de 2027) no tiene fecha fija, así que tiene horas punta y llano como cualquier laborable."),
    ("¿Qué festivos de 2027 tienen la luz en valle todo el día?", "Año Nuevo (viernes 1 de enero), Reyes (miércoles 6), 1 de mayo, 15 de agosto, 12 de octubre, 1 de noviembre, 6 y 8 de diciembre y Navidad. De ellos, el 1 de mayo, el 15 de agosto y el 25 de diciembre caen en fin de semana.")])

# 2) Manta eléctrica (de las más cortas; temporada de frío): coste por hora de cada forma de calentarse, coste según la franja y una noche entera.
_AP = [("Calientacamas individual", 60, 50), ("Manta eléctrica de sofá", 100, 60), ("Almohadilla eléctrica", 100, 60), ("Calientacamas de matrimonio", 120, 50),
       ("Brasero de mesa camilla", 900, 70), ("Bomba de calor o split (3 kW de calor)", 900, 80), ("Radiador de aceite", 1500, 80), ("Calefactor o termoventilador", 2000, 80)]
def _ap_tabla():
    return "".join(f"<tr><td>{n}</td><td>{w} W</td><td>{_nfl(w * u / 100000, 3)} kWh</td><td>{_nfl(w * u / 100000 * 0.15 * 100, 1)} cént.</td><td>{_nfl(w * u / 100000 * 0.15 * 90)} €</td></tr>" for n, w, u in _AP)
_fr = [("Valle (0:00 a 8:00 y fines de semana)", 0.10), ("Llano (8:00 a 10:00, 14:00 a 18:00 y 22:00 a 24:00)", 0.15), ("Punta (10:00 a 14:00 y 18:00 a 22:00)", 0.22)]
def _fr_tabla():
    return "".join(f"<tr><td>{n}</td><td>{_nfl(p)} €</td><td>{_nfl(0.06 * 3 * p * 30)} €</td><td>{_nfl(0.63 * 3 * p * 30)} €</td></tr>" for n, p in _fr)
_lza("consumo-manta-electrica", "<h2>Seguridad con la manta eléctrica</h2>", f"""<h2>Lo que cuesta una hora de cada forma de calentarse</h2>
<p>Consumo real por hora con el termostato en un nivel medio y la luz a 0,15 €/kWh con impuestos. La última columna es lo que cuesta un invierno de 90 días por cada hora diaria de uso:</p>
<div style="overflow-x:auto"><table><tr><th>Aparato</th><th>Potencia</th><th>Gasta en 1 hora</th><th>Cuesta 1 hora</th><th>Invierno (90 días × 1 h)</th></tr>{_ap_tabla()}</table></div>
<p class="note">Si lo usas 4 horas al día, multiplica la última columna por 4. La bomba de calor da unos 3 kWh de calor por cada kWh de luz, por eso con 900 W calienta un salón entero; la manta solo te calienta a ti.</p>
<h2>¿Importa la hora a la que la enciendes?</h2>
<p>Con la tarifa regulada (PVPC) o una tarifa por tramos, sí, aunque en una manta la diferencia son céntimos. Ejemplo con 3 horas al día durante un mes y precios típicos de un día de invierno con impuestos (el precio real de hoy lo carga la calculadora de arriba):</p>
<div style="overflow-x:auto"><table><tr><th>Franja de la tarifa 2.0TD</th><th>Precio de ejemplo</th><th>Manta 100 W al 60 %</th><th>Brasero 900 W al 70 %</th></tr>{_fr_tabla()}</table></div>
<p>Con la manta, usarla en hora punta o en valle cambia menos de un euro al mes; con un brasero o un radiador, la diferencia ya son varios euros. Mira las horas más baratas de hoy en el <a href="precio-luz-hoy.html">precio de la luz por horas</a> y, si dudas qué aparato te conviene para calentar toda la casa, compara en la <a href="calefaccion-mas-barata.html">calefacción más barata</a>.</p>
<h2>Seguridad con la manta eléctrica</h2>""")
_lz("consumo-manta-electrica", 4, lambda f: list(f) + [
    ("¿Cuánto gasta un calientacamas toda la noche?", "Uno individual de 60 W al 50 % gasta unos 0,24 kWh en 8 horas: unos 3-4 céntimos por noche y alrededor de 1 € al mes. Aun así, es más seguro encenderlo antes de acostarte y apagarlo al dormir, o usar uno con apagado automático."),
    ("¿Gasta más una manta eléctrica o una bomba de calor?", "La manta, unas 12 veces menos: 0,06 kWh por hora frente a unos 0,7 kWh de una bomba de calor que calienta el salón. Pero la manta solo calienta a quien está debajo; la bomba de calor, toda la habitación.")])
_seo({'consumo-manta-electrica': ('¿Cuánto gasta una manta eléctrica? Coste por hora y mes', 'Una manta eléctrica gasta unos 0,06 kWh por hora: menos de 1 céntimo. Calcula su coste con el precio de la luz de hoy y compárala con brasero, radiador o bomba de calor.')})


# --- Mejoras (01/01/2027, 6:23; foco de Pedro: visitas y AdSense) ---
# TUR de gas del 1/1 al 31/3/2027 (BOE-A-2026-27477, publicada el 30/12/2026; cifras de la resolución recogidas por elrincondelgas.com y
# estrelladigital.es): TUR 1 3,82 €/mes y 0,05792174 €/kWh; TUR 2 8,15 y 0,05582347; TUR 3 19,28 y 0,05238384. Cambiados en las constantes
# de calcular-factura-gas, consumo-calefaccion-gas, consumo-aerotermia y calefaccion-mas-barata, y en sus tablas y ejemplos.
# Factura del gas (266 impresiones, posición 7,8, 0 clics): cuánto sube la factura en enero, con cifras por tipo de casa.
def _gfac(f, v, k, dias=30):
    return (f * dias * 12 / 365 + k * (v + 0.00234)) * 1.21
_gas_rows = ""
for _k, _t, _u in [(150, 1, "Agua caliente y cocina"), (600, 2, "Piso con calefacción"), (1100, 2, "Casa grande o poco aislada")]:
    _o = _gfac(*{1: (3.83, 0.05252590), 2: (8.17, 0.05042762)}[_t], _k); _n = _gfac(*{1: (3.82, 0.05792174), 2: (8.15, 0.05582347)}[_t], _k)
    _gas_rows += f"<tr><td>{_u}</td><td>{_k} kWh (TUR {_t})</td><td>{_nfl(_o)} €</td><td>{_nfl(_n)} €</td><td>+{_nfl(_n - _o)} €</td></tr>"
_lza("calcular-factura-gas", "<h2>Cómo se calcula la factura del gas</h2>", """<h2>¿Cuánto sube la factura del gas en enero de 2027?</h2>
<p>Desde el <b>1 de enero de 2027</b> el kWh de la tarifa regulada sube un <b>10,3 % en la TUR 1, un 10,7 % en la TUR 2 y un 11,5 % en la TUR 3</b>, mientras que el término fijo baja uno, dos o cuatro céntimos al mes. Así cambia una factura de 30 días con impuestos:</p>
<div style="overflow-x:auto"><table><tr><th>Hogar</th><th>Consumo al mes</th><th>Oct.-dic. 2026</th><th>Ene.-mar. 2027</th><th>Diferencia</th></tr>""" + _gas_rows + """</table></div>
<p>En un piso con calefacción de gas, la subida ronda los <b>4-7 € al mes en invierno</b>, unos 60-70 € al año si los precios se mantuvieran. Aun así, la TUR sigue siendo de las opciones más baratas: antes de cambiarte a una oferta del mercado libre, escribe su término fijo y su precio del kWh en la calculadora de arriba y compara con los mismos kWh. Si además tienes radiadores eléctricos o bomba de calor, mira qué sistema sale más barato en el <a href="calefaccion-mas-barata.html">comparador de calefacción</a>, y para la caldera de toda la casa, <a href="consumo-calefaccion-gas.html">cuánto gasta la calefacción de gas al mes</a>.</p>
<p><b>Trucos que sí bajan la factura en enero:</b> bajar un grado el termostato ahorra en torno a un 7 % de gas (IDAE); revisar la caldera y purgar los radiadores evita que trabaje de más, y si tu consumo anual pasa de 5.000 kWh, comprueba que estás en la TUR 2 y no en la TUR 1, que tiene el kWh más caro.</p>
""")
_lzf("calcular-factura-gas", [("¿Cuánto sube el gas en enero de 2027?", "La tarifa regulada (TUR) sube el precio del kWh un 10,3 % (TUR 1), un 10,7 % (TUR 2) y un 11,5 % (TUR 3) desde el 1 de enero de 2027, según la resolución publicada en el BOE el 30 de diciembre de 2026. Un piso con calefacción que gasta 600 kWh al mes paga unos 4 € más al mes con impuestos.")], True)
_seo({'consumo-calefaccion-gas': ('¿Cuánto gasta la calefacción de gas al mes? TUR enero 2027', 'Calcula cuánto gasta tu calefacción de gas al mes y al año con la tarifa TUR de enero de 2027 (sube un 10,7 %), según tu casa, tu zona y el termostato.')})

# «Lo más buscado» de enero: gas (cambio de la TUR) y calefacción arriba.
_chips_new = ('<a href="precio-luz-hoy.html">Precio de la luz hoy</a><a href="calcular-factura-gas.html">Gas: la TUR sube en enero</a>'
    '<a href="calefaccion-mas-barata.html">Calefacción más barata</a><a href="coste-calefaccion-electrica.html">Radiador eléctrico</a>'
    '<a href="consumo-electrodomesticos.html">Consumo de electrodomésticos</a><a href="calcular-factura-luz.html">Calcular la factura</a><a href="bono-social-luz.html">Bono social en 2027</a>')
S['home_intro'] = _re.sub(r'(<nav class="share" aria-label="Lo más buscado estos días"><span>Lo más buscado estos días:</span>).*?(</nav>)', lambda m: m.group(1) + _chips_new + m.group(2), S['home_intro'], count=1, flags=_re.S)
S['home_hero'] = _re.sub(r'(<nav class="hchips" aria-label="Lo más buscado estos días"><span>Lo más buscado:</span>).*?(</nav>)', lambda m: m.group(1) + _chips_new + m.group(2), S['home_hero'], count=1, flags=_re.S)
