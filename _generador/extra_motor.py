from gen import amz, ext
# --- Afiliación por página ---
SEG = ext("https://www.rastreator.com/seguros-de-coche.aspx", "Comparar seguros de coche")
S['aff'] = {
    "index": SEG + amz("accesorios coche", "Accesorios de coche en Amazon"),
    "etiqueta-dgt": amz("soporte etiqueta dgt parabrisas", "Porta-etiquetas DGT") + SEG,
    "coste-por-km": amz("compresor aire coche portatil", "Compresor para neumáticos") + amz("medidor presion neumaticos", "Medidor de presión"),
    "electrico-vs-gasolina": amz("cargador coche electrico wallbox", "Cargadores Wallbox") + amz("cable carga tipo 2", "Cables tipo 2"),
    "coste-anual-coche": SEG + amz("kit mantenimiento coche", "Kits de mantenimiento"),
    "depreciacion-coche": amz("cera coche", "Productos para cuidar la pintura") + amz("fundas asientos coche", "Fundas de asiento"),
    "coste-viaje-coche": amz("soporte movil coche", "Soporte de móvil") + amz("nevera portatil coche 12v", "Neveras 12 V"),
    "equivalencia-neumaticos": amz("compresor aire coche portatil", "Compresor portátil") + amz("medidor profundidad dibujo neumatico", "Medidor de dibujo"),
    "renting-vs-compra": SEG,
    "cuota-financiacion-coche": SEG + amz("accesorios coche", "Accesorios de coche"),
}
S['tools'] += [("equivalencia-neumaticos", "Equivalencia de neumáticos", "¿Puedo montar otra medida? Diferencia de diámetro y velocímetro.", ""),
               ("renting-vs-compra", "Renting vs compra", "Qué te sale más barato: renting o comprar el coche.", ""),
               ("cuota-financiacion-coche", "Cuota de financiación de un coche", "Cuota mensual, intereses y coste total del préstamo.", "")]

P.append(("equivalencia-neumaticos", "Equivalencia de neumáticos: calculadora de medidas y velocímetro | CocheCuentas",
"¿Puedo montar otra medida de rueda? Compara dos neumáticos (205/55 R16 y 225/45 R17, o una medida de invierno): diferencia de diámetro, error del velocímetro y el margen del ±3 %.",
"""<p class="lead">Compara la medida original con la que quieres montar. Tienes los datos en el flanco: por ejemplo 205/55 R16.</p>
<div class="card"><b>Medida original</b><div class="row"><div><label for="a1">Ancho (mm)</label><input id="a1" inputmode="numeric" value="205"></div><div><label for="b1">Perfil (%)</label><input id="b1" inputmode="numeric" value="55"></div></div><label for="c1">Llanta (pulgadas)</label><input id="c1" inputmode="numeric" value="16">
<b style="display:block;margin-top:16px">Medida nueva</b><div class="row"><div><label for="a2">Ancho (mm)</label><input id="a2" inputmode="numeric" value="225"></div><div><label for="b2">Perfil (%)</label><input id="b2" inputmode="numeric" value="45"></div></div><label for="c2">Llanta (pulgadas)</label><input id="c2" inputmode="numeric" value="17">
<button onclick="calc()">Comparar</button><div class="res" id="r" aria-live="polite"></div></div>
<p class="note">Orientativo. Para montar una medida distinta a la de la ficha técnica debe estar homologada para tu coche (ficha técnica o certificado del fabricante); si no, puede ser motivo de rechazo en la ITV.</p>
<h2>Cómo se calcula el diámetro</h2><p>Diámetro = llanta × 25,4 + 2 × (ancho × perfil / 100). Un 205/55 R16 mide unos 632 mm. La regla habitual es no superar un 3 % de diferencia con la medida original para no alterar el velocímetro, el ABS ni el control de estabilidad.</p>
<table><tr><th>Medida</th><th>Diámetro</th><th>Frente a 205/55 R16</th></tr>
<tr><td>205/55 R16</td><td>632 mm</td><td>—</td></tr><tr><td>215/55 R16</td><td>643 mm</td><td>+1,7 %</td></tr>
<tr><td>225/45 R17</td><td>634 mm</td><td>+0,4 %</td></tr><tr><td>205/60 R16</td><td>652 mm</td><td>+3,2 %</td></tr><tr><td>195/65 R15</td><td>634 mm</td><td>+0,4 %</td></tr></table>
<h2>Neumáticos de invierno, all season y cadenas</h2><p>Si en invierno vas a la montaña o vives en zona de nieve, mira el flanco: los neumáticos marcados con <b>M+S</b> (barro y nieve) o con el símbolo del <b>copo de nieve en la montaña (3PMSF)</b> son neumáticos de invierno o all season. Cuando la DGT activa la señal de <b>«cadenas o neumáticos especiales obligatorios»</b>, estos neumáticos sirven en lugar de las cadenas; con neumáticos de verano tienes que montar cadenas o fundas textiles homologadas.</p>
<p>Un truco habitual es montar en invierno una llanta una pulgada más pequeña con un perfil más alto (por ejemplo, 205/55 R16 en vez de 225/45 R17): el neumático es más barato, agarra mejor en nieve y el diámetro casi no cambia. Compruébalo en la calculadora y asegúrate de que la medida está homologada para tu coche. Antes de un viaje largo, revisa también la presión en frío y que el dibujo tenga al menos 1,6 mm, el mínimo legal (en invierno conviene bastante más).</p>
<p>Si sales de viaje estas fiestas, calcula el <a href="coste-viaje-coche.html">coste del viaje en coche</a>, mira la <a href="distancia-frenado.html">distancia de frenado con lluvia, nieve o hielo</a> y busca las <a href="gasolineras-baratas.html">gasolineras más baratas</a> de tu ruta.</p>""",
[("¿Qué significa 205/55 R16?", "205 es el ancho en milímetros, 55 el perfil (altura del flanco en % del ancho) y R16 el diámetro de la llanta en pulgadas."),
 ("¿Puedo poner neumáticos más anchos?", "Solo si la medida figura en la ficha técnica u homologación del vehículo. Además el diámetro total debe ser similar para que el velocímetro marque bien."),
 ("¿Los neumáticos de invierno sustituyen a las cadenas?", "Sí. Cuando la señal obliga a llevar cadenas o neumáticos especiales, los neumáticos de invierno o all season marcados con M+S o con el símbolo del copo de nieve en la montaña (3PMSF) son válidos en lugar de las cadenas."),
 ("¿Cuál es la profundidad mínima del dibujo de un neumático?", "1,6 mm en las ranuras principales. Por debajo es motivo de multa y de rechazo en la ITV, y en mojado o con nieve se recomienda cambiarlos bastante antes, hacia los 3-4 mm.")],
None,
"""function dm(a,b,c){return c*25.4+2*a*b/100;}
function calc(){const d1=dm(v('a1'),v('b1'),v('c1')),d2=dm(v('a2'),v('b2'),v('c2')),p=(d2-d1)/d1*100,ok=Math.abs(p)<=3;
if(!(d1>0&&d2>0)){show('r','Escribe ancho, perfil y llanta de las dos medidas.');return;}
show('r','Diferencia de diámetro:<b class="big" style="color:'+(ok?'#2f9e44':'#e03131')+'">'+(p>0?'+':'')+nf(p,2)+' %</b>Original: '+nf(d1,0)+' mm · Nueva: '+nf(d2,0)+' mm<br>Cuando el velocímetro marca 100 km/h, vas realmente a <b>'+nf(100*d2/d1,1)+' km/h</b><br>'+(ok?'Dentro del margen habitual del ±3 %.':'Fuera del margen del ±3 %: no recomendable.'));}
document.querySelectorAll('.card input').forEach(x=>x.addEventListener('input',()=>calc()));"""))

P.append(("renting-vs-compra", "Renting o comprar coche: ¿qué sale más barato? Calculadora 2026 | CocheCuentas",
"Renting o compra: compara el coste total de cada opción en los mismos años, con valor de reventa, seguro, mantenimiento, impuestos y, si financias, los intereses. Verás cuál sale más barato y por cuánto.",
"""<p class="lead">Compara cuánto te cuesta cada opción durante el mismo número de años, incluyendo lo que recuperas al vender el coche y los intereses si lo financias.</p>
<div class="card"><b>Compra</b><div class="row"><div><label for="pc">Precio del coche (€)</label><input id="pc" inputmode="decimal" value="25000"></div>
<div><label for="vr">Valor de reventa al final (%)</label><input id="vr" inputmode="decimal" value="50"></div>
<div><label for="sg">Seguro (€/año)</label><input id="sg" inputmode="decimal" value="500"></div><div><label for="mt">Mantenimiento + neumáticos (€/año)</label><input id="mt" inputmode="decimal" value="500"></div>
<div><label for="im">Impuesto + ITV (€/año)</label><input id="im" inputmode="decimal" value="120"></div><div><label for="n">Años</label><input id="n" inputmode="numeric" value="4"></div>
<div><label for="ti">Si lo financias: TIN (%; 0 si pagas al contado)</label><input id="ti" inputmode="decimal" value="0"></div><div><label for="ef">Entrada si financias (€)</label><input id="ef" inputmode="decimal" value="5000"></div></div>
<b style="display:block;margin-top:16px">Renting</b><div class="row"><div><label for="cr">Cuota mensual con IVA (€)</label><input id="cr" inputmode="decimal" value="420"></div><div><label for="en">Entrada / fianza no recuperable (€)</label><input id="en" inputmode="decimal" value="0"></div></div>
<button onclick="calc()">Comparar</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>Cómo se compara</h2><p><b>Coste de comprar</b> = precio − valor de reventa + (seguro + mantenimiento + impuestos) × años + intereses de la financiación. <b>Coste del renting</b> = cuota × 12 × años + entrada. La pérdida de valor del coche (la depreciación) es el gran gasto oculto de comprar: un coche nuevo suele perder entre el 40 y el 50 % en cuatro años.</p>
<p><b>Ejemplo:</b> un coche de 25.000 € que a los 4 años vale la mitad cuesta, comprado al contado, 12.500 € de depreciación más 4.480 € de seguro, mantenimiento e impuestos: <b>16.980 €</b>, unos 354 € al mes. Un renting de 420 € al mes cuesta 20.160 € en esos 4 años: comprar sale 3.180 € más barato. Si financias 20.000 € al 8 % TIN a 4 años, los intereses suman unos 3.440 € y la diferencia prácticamente desaparece.</p>
<h2>Qué incluye normalmente el renting</h2><p>La cuota suele incluir seguro a todo riesgo, mantenimiento, neumáticos, impuesto de circulación y asistencia. A cambio, el coche nunca es tuyo y hay penalización si te pasas de kilómetros o cancelas antes. Comprar sale mejor cuanto más tiempo te quedes el coche; el renting gana si cambias de coche cada pocos años, si vas a financiar a un tipo alto o si eres autónomo y puedes deducir parte de la cuota.</p>
<p>Afina los datos con la <a href="depreciacion-coche.html">calculadora de depreciación</a>, la <a href="cuota-financiacion-coche.html">cuota y TAE de la financiación</a> o el <a href="coste-anual-coche.html">coste anual de mantener un coche</a>, y comprueba <a href="que-coche-me-puedo-permitir.html">qué coche te puedes permitir</a> con tu sueldo.</p>""",
[("¿El renting es tirar el dinero?", "No necesariamente: al comprar también pierdes dinero por depreciación. Lo justo es comparar el coste total de ambas opciones en el mismo periodo, como hace esta calculadora."),
 ("¿Qué pasa si me paso de kilómetros en un renting?", "Se paga un importe por cada km extra, normalmente unos céntimos por km. Ajusta bien el kilometraje al contratar."),
 ("¿Qué es mejor, renting o financiar un coche?", "Depende del tipo de interés y de cuánto tiempo vayas a quedarte el coche. Con un TIN alto y un plazo corto, el renting suele salir parecido o más barato; si te quedas el coche 7 años o más, comprar casi siempre gana porque dejas de pagar cuota y el coche sigue siendo tuyo."),
 ("¿Puedo cancelar un renting antes de tiempo?", "Sí, pero con penalización: suele ser un porcentaje (a menudo el 50 %) de las cuotas que quedan por pagar. Por eso conviene elegir un plazo que vayas a cumplir.")],
None,
"""function calc(){const n=Math.max(1,v('n')),c=v('pc'),rev=c*v('vr')/100,ti=v('ti'),pr=Math.max(0,c-v('ef'));let it=0,cu=0;
if(ti>0&&pr>0){const i=ti/1200,m=n*12;cu=pr*i/(1-Math.pow(1+i,-m));it=cu*m-pr;}
const buy=c-rev+(v('sg')+v('mt')+v('im'))*n+it,ren=v('cr')*12*n+v('en'),d=buy-ren;
show('r',(d>0?'Sale más barato el <b>renting</b>':'Sale más barato <b>comprar</b>')+':<b class="big">'+eur(Math.abs(d))+' de diferencia</b>Coste total compra: '+eur(buy)+' ('+eur(buy/n/12)+'/mes)'+(it>0?' · incluye '+eur(it)+' de intereses (cuota de '+eur(cu)+'/mes)':'')+'<br>Coste total renting: '+eur(ren)+' ('+eur(ren/n/12)+'/mes)<br>Al comprar, el coche pierde '+eur(c-rev)+' de valor en '+nf(n,0)+' años: '+eur((c-rev)/n/12)+' al mes.');}
calc();"""))

P.append(("cuota-financiacion-coche", "Calculadora de financiación de coche: cuota, TAE e intereses | CocheCuentas",
"Calcula la cuota mensual al financiar tu coche y su TAE real con comisión de apertura: intereses, coste total y cuota final de la financiación multiopción. Compara ofertas en segundos.",
"""<p class="lead">Calcula la cuota y lo que pagarás en total al financiar tu coche.</p>
<div class="card"><div class="row"><div><label for="p">Precio del coche (€)</label><input id="p" inputmode="decimal" value="20000"></div>
<div><label for="e">Entrada (€)</label><input id="e" inputmode="decimal" value="4000"></div>
<div><label for="t">TIN anual (%)</label><input id="t" inputmode="decimal" value="8,5"></div><div><label for="m">Plazo (meses)</label><input id="m" inputmode="numeric" value="60"></div>
<div><label for="ca">Comisión de apertura (%)</label><input id="ca" inputmode="decimal" value="3"></div><div><label for="vf">Cuota final / valor futuro (€, opcional)</label><input id="vf" inputmode="decimal" value="0"></div></div>
<button onclick="calc()">Calcular cuota</button><div class="res" id="r"></div></div>
<p class="note">Cálculo con sistema francés (cuota constante). Si es una financiación con cuota final (tipo multiopción), pon el importe de esa última cuota.</p>
<h2>Lo que debes mirar antes de firmar</h2><ul><li><b>TAE</b>, no solo el TIN: incluye comisiones y da el coste real.</li><li>Si el descuento del concesionario está condicionado a financiar, y qué pasa si amortizas antes.</li><li>Seguros vinculados (vida, protección de pagos) que encarecen la cuota.</li><li>Comisión por amortización anticipada.</li></ul>
<h2>Cómo calculamos la TAE</h2><p>Buscamos el interés mensual que iguala lo que realmente recibes (importe financiado menos la comisión de apertura) con todas las cuotas que vas a pagar, y lo convertimos a anual: TAE = (1 + i)<sup>12</sup> − 1. Es la cifra que debes usar para comparar ofertas de bancos y concesionarios, porque incluye la comisión. Si dudas de que la cuota encaje en tu economía, mira <a href="que-coche-me-puedo-permitir.html">qué coche te puedes permitir según tu sueldo</a>.</p>""",
[("¿Es mejor financiar en el concesionario o con el banco?", "Depende. El concesionario suele ofrecer descuentos ligados a financiar con su financiera; compara el coste total (precio + intereses + comisiones) de ambas opciones."),
 ("¿Qué es la cuota final o multiopción?", "Una financiación en la que pagas cuotas bajas y al final eliges entre pagar una última cuota grande, devolver el coche o cambiarlo por otro."),
 ("¿Por qué la TAE es mayor que el TIN?", "El TIN solo refleja el interés. La TAE suma además la comisión de apertura y otros gastos obligatorios y los expresa como interés anual. Con un 8,5 % TIN y un 3 % de comisión a 5 años, la TAE sube por encima del 10 %."),
 ("¿Cuánto coche me puedo permitir con mi sueldo?", "Como referencia, que el coste total del coche (cuota y gastos de uso) no pase del 15-20 % de tus ingresos netos. Calcúlalo con nuestra calculadora de qué coche me puedo permitir.")],
None,
"""function calc(){const cap=v('p')-v('e'),i=v('t')/100/12,n=Math.max(1,Math.round(v('m'))),fv=v('vf'),com=cap*v('ca')/100;
const q=i? (cap-fv/Math.pow(1+i,n))*i/(1-Math.pow(1+i,-n)) : (cap-fv)/n,tot=q*n+fv+com;
const pv=r=>{let x=0;for(let k=1;k<=n;k++)x+=q/Math.pow(1+r,k);return x+fv/Math.pow(1+r,n);};let lo=0,hi=0.1;for(let k=0;k<100;k++){const mi=(lo+hi)/2;pv(mi)>cap-com?lo=mi:hi=mi;}const tae=Math.pow(1+lo,12)-1;
show('r','Cuota mensual:<b class="big">'+eur(q)+'</b>Importe financiado: '+eur(cap)+' · Comisión: '+eur(com)+'<br>TAE aproximada: <b>'+nf(tae*100,2)+' %</b> (TIN '+nf(v('t'),2)+' %)<br>Intereses: <b>'+eur(q*n+fv-cap)+'</b> · Total a pagar (con entrada): <b>'+eur(tot+v('e'))+'</b>');}"""))

# --- Historial por matrícula (datos oficiales de etiqueta + fecha por serie de letras + ITV) ---
INFORME_URL = "https://www.carvertical.com/es"   # cambiar por el enlace de afiliado cuando lo tengas
S['tools'].insert(1, ("historial-coche-matricula", "Historial de un coche por matrícula", "Fecha de matriculación, antigüedad, etiqueta DGT y próxima ITV con solo la matrícula.", "Historial"))
S['aff']["historial-coche-matricula"] = ext(INFORME_URL, "Informe completo con propietarios, km y cargas") + SEG
P.append(("historial-coche-matricula", "Historial de un coche por matrícula gratis: año, etiqueta e ITV | CocheCuentas",
"Escribe la matrícula y consulta gratis la fecha aproximada de matriculación, la antigüedad, la etiqueta DGT oficial y cuándo le toca la ITV a cualquier coche o moto.",
"""<p class="lead">Escribe la matrícula de cualquier coche o moto y te damos al momento lo que se sabe de él. Ideal antes de comprar un coche de segunda mano.</p>
<div class="card"><label for="m">Matrícula</label><input id="m" placeholder="1234 KLM" autocapitalize="characters" autocomplete="off" enterkeyhint="search" onkeydown="if(event.key==='Enter')calc()" style="font-size:1.5rem;letter-spacing:3px;text-transform:uppercase;text-align:center">
<button onclick="calc()">Ver historial</button><p class="note" id="rec" style="margin:10px 0 0"></p><div class="res" id="r"></div></div>
<div class="card" id="inf" style="display:none;border-color:#c2410c"><b style="font-size:1.1rem">¿Quieres ver los propietarios, los kilómetros y si tiene cargas?</b>
<p style="margin:8px 0">El informe completo del vehículo incluye el número de dueños, fechas de cada cambio, kilometraje en las ITV, embargos y si consta como robado. Pídelo antes de pagar un coche usado.</p>
<a class="afl" href=\"""" + INFORME_URL + """\" rel="sponsored nofollow noopener" target="_blank" style="background:#c2410c;color:#fff;border-color:#c2410c">Ver informe completo →</a></div>
<h2>Qué te dice la matrícula de un coche</h2><p>Las matrículas españolas actuales se asignan en orden desde septiembre de 2000, así que sus tres letras indican la fecha aproximada en que el coche se matriculó por primera vez en España. Con esa fecha sabemos su antigüedad y su calendario de ITV. La etiqueta medioambiental sale del registro oficial de la DGT, que actualizamos cada día.</p>
<h2>Calendario de ITV de un turismo particular</h2><table><tr><th>Antigüedad</th><th>Frecuencia</th></tr><tr><td>Menos de 4 años</td><td>Exento</td></tr><tr><td>De 4 a 10 años</td><td>Cada 2 años</td></tr><tr><td>Más de 10 años</td><td>Cada año</td></tr></table>
<p>¿Quieres el calendario completo de tus próximas inspecciones, también para motos y ciclomotores, y saber desde qué día puedes adelantarla sin perder validez? Usa la calculadora de <a href="cuando-pasar-itv.html">cuándo pasar la ITV</a>.</p>
<h2>Qué revisar antes de comprar un coche usado</h2><ul><li>Que la fecha de matriculación cuadre con lo que dice el anuncio.</li><li>Que la ITV esté en vigor y los kilómetros sean coherentes con la antigüedad (unos 15.000 km al año de media).</li><li>Número de propietarios, cargas o embargos: vienen en el informe completo del vehículo.</li><li>La etiqueta medioambiental, si vas a circular por zonas de bajas emisiones.</li></ul>
<p class="note">La fecha es aproximada (margen de pocas semanas) y corresponde a la matriculación en España: un coche importado puede ser más antiguo. La ITV es orientativa; la fecha exacta está en la tarjeta ITV o en la pegatina del parabrisas. Etiqueta: fichero abierto de distintivos ambientales de la DGT.</p>""",
[("¿Cómo saber el año de un coche por la matrícula?", "En las matrículas actuales (1234 BCD) las tres letras avanzan en orden desde el año 2000, así que indican el mes y año aproximados de matriculación. Escríbela arriba y te lo calculamos."),
 ("¿Se pueden ver los propietarios de un coche por la matrícula?", "El número de propietarios, las fechas de cada cambio y si fue particular o empresa vienen en el informe completo del vehículo, que se pide con la matrícula. Aquí tienes el enlace para solicitarlo."),
 ("¿Cada cuánto pasa la ITV un coche?", "Un turismo particular está exento los primeros 4 años, después pasa cada 2 años hasta los 10 y, a partir de ahí, cada año.")],
"Historial de un coche por matrícula",
"""const LET='BCDFGHJKLMNPRSTVWXYZ';
const K=[['BBB',2000+8.5/12],['BDR',2001],['BRT',2002],['CDC',2003],['CRC',2004],['DFF',2005],['DVB',2006],['FKC',2007],['FYY',2008],['GKH',2009],['GSR',2010],['HBG',2011],['HHT',2012],['HNK',2013],['HVF',2014],['JBY',2015],['JKZ',2016],['JVZ',2017],['KGN',2018],['KSS',2019],['LDR',2020],['LMC',2021],['LVV',2022],['MDF',2023],['MMN',2024],['MXP',2025],['NJS',2026],['NRY',2026+8/12]];
const ix=s=>LET.indexOf(s[0])*400+LET.indexOf(s[1])*20+LET.indexOf(s[2]);
function fecha(l){const x=ix(l);for(let i=0;i<K.length-1;i++){const a=ix(K[i][0]),b=ix(K[i+1][0]);if(x>=a&&x<b)return K[i][1]+(K[i+1][1]-K[i][1])*(x-a)/(b-a);}return x>=ix(K[K.length-1][0])?K[K.length-1][1]:null;}
const MES=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];
const fm=f=>{const y=Math.floor(f);return MES[Math.min(11,Math.floor((f-y)*12))]+' de '+y;};
const E={1:['B','#f59f00'],2:['C','#37b24d'],3:['ECO','#2f9e44'],4:['0 EMISIONES','#1c7ed6'],5:['SIN ETIQUETA','#868e96']};E[6]=E[1];E[7]=E[2];E[8]=E[3];E[9]=E[4];
function itv(f,moto){const now=new Date(),t=now.getFullYear()+now.getMonth()/12,a=t-f;let n;
if(moto){n=a<4?f+4:f+4+2*Math.ceil((a-4)/2);}else if(a<4)n=f+4;else if(a<10){n=f+4+2*Math.ceil((a-4)/2);if(n>f+10)n=f+10;}else{n=f+Math.ceil(a);}
return a<4?'Exento hasta aprox. <b>'+fm(n)+'</b> (primera ITV)':'Próxima aprox. <b>'+fm(n)+'</b>'+(a>=10&&!moto?' (anual)':' (cada 2 años)');}
async function calc(){const raw=document.getElementById('m').value.toUpperCase().replace(/[^A-Z0-9]/g,'');
if(!raw){document.getElementById('r').style.display='none';return;}
show('r','Buscando '+raw+'…');let v=0,m,f=null,prov=false;
try{if(m=raw.match(/^(\\d{4})([B-DF-HJ-NP-TV-Z]{3})$/)){f=fecha(m[2]);const r=await fetch('dgt/m/'+m[2]+'.bin');if(r.ok){const b=new Uint8Array(await r.arrayBuffer());const n=+m[1],x=b[n>>1]||0;v=n&1?x>>4:x&15;}}
else if(m=raw.match(/^([A-Z]{1,2})(\\d{3,})([A-Z]*)$/)){prov=!(m[1]=='C'&&m[3].length==3);const r=await fetch('dgt/o/'+m[1]+m[2].slice(0,2)+'.txt');if(r.ok){const k=m[2].slice(2)+m[3]+':';const l=(await r.text()).split('\\n').find(x=>x.startsWith(k));if(l)v=+l.slice(k.length);}}
else{show('r','Escribe una matrícula válida, por ejemplo <b>1234 KLM</b>.');return;}}
catch(e){show('r','No hemos podido consultar ahora mismo. Inténtalo de nuevo en unos segundos.');return;}
if(!E[v]){show('r','No encontramos la matrícula <b>'+raw+'</b> en el registro de la DGT. Revisa que esté bien escrita.');document.getElementById('inf').style.display='none';return;}
const moto=v>=6,now=new Date(),t=now.getFullYear()+now.getMonth()/12;const a=f!==null?t-f:(prov?27:null);
let h='<div class="ficha"><div class="pegatina" style="background:'+E[v][1]+'">'+(v==5?'SIN<br>ETIQ.':E[v][0].replace(' EMISIONES',''))+'</div><div><div class="placa">'+raw.replace(/^(\\d{4})([A-Z]{3})$/,'$1 $2')+'</div><div class="note">'+(moto?'Moto o ciclomotor':'Coche, furgoneta u otro vehículo')+' · Etiqueta DGT oficial: <b>'+E[v][0]+'</b></div></div></div><table>';
if(f!==null){h+='<tr><td>Matriculado en España</td><td><b>'+fm(f)+'</b> (aprox.)</td></tr><tr><td>Antigüedad</td><td><b>'+(a<1?Math.max(1,Math.round(a*12))+' meses':Math.floor(a)+' años')+'</b></td></tr><tr><td>ITV</td><td>'+itv(f,moto)+'</td></tr>';
 if(!moto&&a>=1){const km=Math.round(a*15000/1000)*1000;h+='<tr><td>Km normales para su edad</td><td>Unos <b>'+km.toLocaleString('es-ES')+' km</b> (media de 15.000 km/año)</td></tr>';}}
else if(prov){h+='<tr><td>Matriculado</td><td><b>Antes de septiembre de 2000</b> (matrícula provincial)</td></tr><tr><td>ITV</td><td>Cada año</td></tr>';}
h+='</table>';
let av=[];if(v==5)av.push('No tiene etiqueta: puede tener prohibida la entrada en zonas de bajas emisiones de muchas ciudades.');
if(a!==null&&a>=10&&!moto)av.push('Tiene más de 10 años: debe pasar la ITV cada año. Pide al vendedor la tarjeta ITV y las facturas de mantenimiento.');
if(f!==null&&a<4)av.push('Coche casi nuevo: puede seguir en garantía del fabricante. Pide el libro de mantenimiento sellado.');
av.push('Antes de pagar, comprueba los propietarios, los kilómetros registrados en las ITV y que no tenga embargos ni conste como robado.');
h+='<div class="avisos"><b>Si vas a comprarlo:</b><ul>'+av.map(x=>'<li>'+x+'</li>').join('')+'</ul></div>';
const txt='La matrícula '+raw+' tiene etiqueta '+E[v][0]+(f!==null?' y es de '+fm(f):'')+'. Consulta la tuya gratis: '+location.href.split('#')[0];
h+='<div class="share" style="margin:12px 0 0"><a href="https://wa.me/?text='+encodeURIComponent(txt)+'" rel="noopener" target="_blank">Compartir por WhatsApp</a><a href="#" onclick="otra();return false">Consultar otra</a></div>';
show('r',h);document.getElementById('inf').style.display='block';guarda(raw);}
function guarda(p){try{let l=JSON.parse(localStorage.getItem('hist')||'[]').filter(x=>x!=p);l.unshift(p);l=l.slice(0,5);localStorage.setItem('hist',JSON.stringify(l));pinta();}catch(e){}}
function pinta(){try{const l=JSON.parse(localStorage.getItem('hist')||'[]');const c=document.getElementById('rec');if(!c)return;c.innerHTML=l.length?'Últimas consultas: '+l.map(p=>'<a href="#" data-p="'+p+'" onclick="usar(this.dataset.p);return false">'+p+'</a>').join(' '):'';}catch(e){}}
function otra(){document.getElementById('m').value='';document.getElementById('r').style.display='none';document.getElementById('inf').style.display='none';document.getElementById('m').focus();}
function usar(p){document.getElementById('m').value=p;calc();}
try{const q=new URLSearchParams(location.search).get('m');if(q)document.getElementById('m').value=q;}catch(e){}
pinta();"""))

# --- Comparador de gasolineras con mapa (datos del Ministerio; carb/ lo genera el workflow del repo Cochecuentas) ---
# Leaflet va alojado en la propia web (lib/leaflet), copiado desde _generador/vendor/leaflet
import os, shutil as _sh
os.makedirs(S['dir'] + "/lib/leaflet/images", exist_ok=True)
for _f in ("leaflet.js", "leaflet.css", "images/layers.png", "images/layers-2x.png", "images/marker-icon.png", "images/marker-icon-2x.png", "images/marker-shadow.png"):
    _sh.copyfile("vendor/leaflet/" + _f, S['dir'] + "/lib/leaflet/" + _f)
S['tools'].insert(2, ("gasolineras-baratas", "Gasolineras más baratas cerca de ti", "Precios de hoy de todas las gasolineras de España, ordenadas por precio y distancia.", "Gasolineras"))
S['aff']["gasolineras-baratas"] = amz("soporte movil coche", "Soporte de móvil para el coche") + amz("compresor aire coche portatil", "Compresor para neumáticos")
P.append(("gasolineras-baratas", "Gasolineras más baratas cerca de mí: mapa y precios de hoy | CocheCuentas",
"Comparador de precios de gasolineras de toda España en un mapa: gasolina 95, diésel, 98, GLP y GNC con los datos oficiales de hoy. Las más baratas cerca de ti y abiertas ahora.",
"""<style>
#map{height:440px;border-radius:12px;border:1px solid #e2e8f0;background:#eef2f6;z-index:0}
@media(max-width:640px){#map{height:360px}}
.mw{position:relative;margin-top:14px}
#zb{position:absolute;top:10px;left:50%;transform:translateX(-50%);z-index:500;width:auto;margin:0;padding:8px 14px;font-size:.9rem;box-shadow:0 4px 12px rgba(0,0,0,.25)}
.ctl{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:0 12px}
.bts{display:grid;grid-template-columns:1fr auto;gap:10px;align-items:end}.bts button{margin-top:12px}
.b2{width:auto;background:#fff;color:#0f172a;border:1px solid #cfd3df;font-weight:600;font-size:.95rem;padding:12px 14px}
.sgb{display:block;width:100%;text-align:left;background:#fff;color:#0f172a;border:1px solid #e2e8f0;margin:4px 0 0;padding:10px 12px;font-weight:500;font-size:.95rem}.sgb small{color:#64748b}
.gs{display:flex;justify-content:space-between;gap:10px;padding:12px 14px;border:1px solid #e2e8f0;border-radius:12px;background:#fff;margin-bottom:8px}
.gs p{margin:2px 0;font-size:.9rem;color:#475569}.gs .pr{font-size:1.25rem;font-weight:800;white-space:nowrap;text-align:right}
.gs a,.gs .lk{font-size:.88rem;font-weight:600;background:none;border:0;padding:0;margin:0 0 0 10px;width:auto;color:#c2410c;cursor:pointer}
.dot{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:6px;vertical-align:middle}
.lg{display:flex;gap:14px;font-size:.85rem;color:#64748b;margin-top:8px;flex-wrap:wrap}
.tag{display:inline-block;font-size:.75rem;font-weight:700;padding:1px 7px;border-radius:999px;margin-left:6px}.tag.ok{background:#d3f9d8;color:#2b8a3e}.tag.no{background:#ffe3e3;color:#c92a2a}
.ptp{background:transparent;border:0;box-shadow:none;color:#fff;font-weight:800;font-size:10px;padding:0}.ptp:before,.pp:before{display:none}
.pp{background:#fff;border:1px solid #94a3b8;font-weight:800;font-size:11px;padding:0 4px;border-radius:6px;box-shadow:0 1px 3px rgba(0,0,0,.25)}
.pop{font-size:.85rem;line-height:1.35}.pop table{font-size:.82rem;margin:4px 0}.leaflet-popup-content{margin:10px 12px}.pop td{padding:2px 6px 2px 0;border:0}
#info b{color:#0f172a}#tp tr{cursor:pointer}
</style>
<p class="lead">Compara los precios de hoy de las más de 11.000 gasolineras de España en un mapa. Pulsa «Cerca de mí» o escribe tu municipio o código postal: verás las más baratas, cuánto ahorras por depósito y cuáles están abiertas ahora.</p>
<div class="card">
<div class="ctl"><div><label for="cb">Combustible</label><select id="cb"><option value="g95">Gasolina 95</option><option value="gA">Diésel (gasóleo A)</option><option value="g98">Gasolina 98</option><option value="gP">Diésel premium</option><option value="glp">GLP (autogás)</option><option value="gnc">GNC (gas natural)</option></select></div>
<div><label for="km">Distancia</label><select id="km"><option value="2">2 km</option><option value="5">5 km</option><option value="10" selected>10 km</option><option value="25">25 km</option><option value="50">50 km</option></select></div></div>
<label for="q2">Municipio o código postal</label><input id="q2" placeholder="Ej.: Málaga o 29013" autocomplete="off" enterkeyhint="search"><div id="sg"></div>
<div class="bts"><button id="ub" type="button">📍 Cerca de mí</button><button id="es" type="button" class="b2">España</button></div>
<div class="mw"><div id="map" role="region" aria-label="Mapa de gasolineras"></div><button id="zb" type="button" hidden>Buscar en esta zona</button></div>
<div class="lg"><span><i class="dot" style="background:#2f9e44"></i>Más baratas de la zona</span><span><i class="dot" style="background:#f08c00"></i>Precio medio</span><span><i class="dot" style="background:#e03131"></i>Más caras</span></div>
<div class="ctl" style="margin-top:4px"><div><label for="or">Ordenar por</label><select id="or"><option value="p">Precio más bajo</option><option value="d">Más cerca</option></select></div>
<div><label for="ab">Horario</label><select id="ab"><option value="">Todas</option><option value="ab">Abiertas ahora</option><option value="24">Abiertas 24 horas</option></select></div>
<div><label for="mq">Marca (opcional)</label><input id="mq" placeholder="Ej.: Repsol, Ballenoil" autocomplete="off"></div></div>
<p class="note" id="info" style="margin:12px 0 0;font-size:.95rem">Cargando precios de hoy…</p><div id="lst" style="margin-top:12px"></div></div>
<h2>Precio medio de la gasolina y el diésel hoy por provincia</h2><p>Precio mediano del combustible elegido arriba en cada provincia (la mitad de las gasolineras están por debajo). Toca una provincia para ver sus gasolineras en el mapa.</p>
<div style="overflow-x:auto"><table id="tp"><tr><td>Cargando…</td></tr></table></div>
<h2>Cómo funciona el comparador</h2><p>Todas las gasolineras de España están obligadas a comunicar sus precios al Ministerio para la Transición Ecológica cada vez que los cambian. Descargamos esos datos oficiales dos veces al día y los mostramos en el mapa con un color según su precio frente al resto de gasolineras de tu zona: <b>verde</b> si están entre la tercera parte más barata, <b>naranja</b> en la media y <b>rojo</b> si están entre las más caras. Las 12 más baratas llevan el precio encima.</p>
<p>Al tocar una gasolinera ves todos sus precios, el horario y cómo llegar. El filtro «Abiertas ahora» lee el horario que cada estación declara al Ministerio y lo compara con la hora de tu móvil. Si mueves el mapa, pulsa «Buscar en esta zona» para comparar las gasolineras de otro sitio, por ejemplo las de tu ruta.</p>
<p class="note">Fuente: <a href="https://geoportalgasolineras.es/" target="_blank" rel="noopener">Geoportal de gasolineras</a> del Ministerio para la Transición Ecológica y el Reto Demográfico (precios comunicados por las estaciones de servicio de venta al público). Mapa: © OpenStreetMap. Tu ubicación solo se usa en tu móvil para calcular distancias: no la guardamos ni la enviamos.</p>""",
[("¿Dónde está la gasolinera más barata cerca de mí?", "Pulsa «Cerca de mí» y verás en el mapa y en la lista las gasolineras del radio que elijas ordenadas de más barata a más cara, con la distancia, el horario y cuánto ahorras por depósito."),
 ("¿De dónde salen los precios y cada cuánto se actualizan?", "Del Geoportal de gasolineras del Ministerio para la Transición Ecológica, al que todas las estaciones de servicio están obligadas a comunicar sus precios. Los descargamos dos veces al día; la fecha exacta aparece encima de la lista."),
 ("¿Puedo ver solo las gasolineras abiertas ahora o 24 horas?", "Sí. En «Horario» elige «Abiertas ahora» o «Abiertas 24 horas». Usamos el horario que cada gasolinera declara al Ministerio."),
 ("¿Por qué el precio de la gasolinera es distinto al del mapa?", "Porque la gasolinera puede haber cambiado el precio después de nuestra última actualización, o aplicar descuentos de su app o tarjeta que no se comunican al Ministerio. Mira siempre el precio del surtidor antes de repostar.")],
"Gasolineras más baratas cerca de ti: mapa y precios de hoy",
r"""const FK={g95:5,gA:6,g98:7,glp:8,gP:10,gnc:11},FN={g95:'Gasolina 95',gA:'Diésel',g98:'Gasolina 98',glp:'GLP',gP:'Diésel premium',gnc:'GNC'};
const $=id=>document.getElementById(id);
const eu=x=>x.toLocaleString('es-ES',{minimumFractionDigits:3,maximumFractionDigits:3})+' €/l';
const pc=x=>x.toFixed(3).replace('.',',');
const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const norm=s=>String(s).normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
function dist(a,b,c,d){const R=6371,r=Math.PI/180,x=(c-a)*r,y=(d-b)*r,h=Math.sin(x/2)**2+Math.cos(a*r)*Math.cos(c*r)*Math.sin(y/2)**2;return 2*R*Math.asin(Math.sqrt(h));}
function sv(k,v){try{localStorage.setItem(k,v)}catch(e){}}function gv(k){try{return localStorage.getItem(k)}catch(e){return null}}
let IDX=null,LUG=null,CE={},C=null,CN='',MAP=null,LY=null,PL=null,LIST=[],SH=30,MED=0,SKIP=0;
const fuel=()=>$('cb').value;
function info(h){$('info').innerHTML=h;}
let LP=null;function leaf(){if(window.L)return Promise.resolve();if(LP)return LP;LP=new Promise((ok,ko)=>{const l=document.createElement('link');l.rel='stylesheet';l.href='lib/leaflet/leaflet.css';document.head.appendChild(l);const s=document.createElement('script');s.src='lib/leaflet/leaflet.js';s.onload=ok;s.onerror=ko;document.head.appendChild(s);});return LP;}
async function initMap(){try{await leaf();}catch(e){$('map').innerHTML='<p class="note" style="padding:16px">No se ha podido cargar el mapa. La lista de abajo funciona igual.</p>';return;}if(MAP)return;
MAP=L.map('map',{preferCanvas:true,scrollWheelZoom:false}).setView([40.1,-3.7],5);
L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,attribution:'© <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a>'}).addTo(MAP);
MAP.on('click focus',()=>MAP.scrollWheelZoom.enable());LY=L.layerGroup().addTo(MAP);PL=L.layerGroup().addTo(MAP);MAP.on('moveend',zona);dibuja(true);}
function es24(h){return /L-D\s*:\s*24H/i.test(h||'');}
function abierta(h,now){now=now||new Date();if(!h)return null;const D='LMXJVSD',wd=(now.getDay()+6)%7,mi=now.getHours()*60+now.getMinutes();let kn=false,op=false;
h.split(';').forEach(sg=>{const m=sg.trim().match(/^([LMXJVSD])(?:\s*-\s*([LMXJVSD]))?\s*:\s*(.+)$/i);if(!m)return;kn=true;const a=D.indexOf(m[1].toUpperCase()),b=m[2]?D.indexOf(m[2].toUpperCase()):a;const inD=d=>a<=b?(d>=a&&d<=b):(d>=a||d<=b);
if(/24H/i.test(m[3])){if(inD(wd))op=true;return;}const re=/(\d{1,2}):(\d{2})\s*-\s*(\d{1,2}):(\d{2})/g;let t;
while((t=re.exec(m[3]))){const o=+t[1]*60+ +t[2],c=+t[3]*60+ +t[4];if(c>o){if(inD(wd)&&mi>=o&&mi<c)op=true;}else{if(inD(wd)&&mi>=o)op=true;if(inD((wd+6)%7)&&mi<c)op=true;}}});
return kn?op:null;}
function celdas(c,R){const dl=R/111,dn=R/(111*Math.cos(c[0]*Math.PI/180)),k=[];for(let a=Math.floor(c[0]-dl);a<=Math.floor(c[0]+dl);a++)for(let b=Math.floor(c[1]-dn);b<=Math.floor(c[1]+dn);b++)k.push(a+'_'+b);return k.filter(x=>IDX.celdas.indexOf(x)>-1);}
function ir(lat,lon,nom,fit){C=[lat,lon];CN=nom;sv('cc',JSON.stringify([lat,lon,nom]));$('sg').innerHTML='';carga(fit!==false);}
async function carga(fit){if(!C||!IDX)return;info('Cargando gasolineras…');const need=celdas(C,+$('km').value).filter(k=>!CE[k]);
try{await Promise.all(need.map(k=>fetch('carb/g/'+k+'.json').then(r=>{if(!r.ok)throw 0;return r.json();}).then(j=>{CE[k]=j;})));}catch(e){info('No hemos podido cargar los precios. Inténtalo en unos minutos.');return;}
pinta(fit);}
function pinta(fit){if(!IDX)return;if(!C){portada();return;}const k=fuel(),i=FK[k],R=+$('km').value,f=$('ab').value,mq=norm($('mq').value.trim()),now=new Date();let A=[];
celdas(C,R).forEach(c=>(CE[c]||[]).forEach(e=>{if(!e[i])return;const d=dist(C[0],C[1],e[3],e[4]);if(d>R)return;const ab=abierta(e[9],now);if(f==='24'&&!es24(e[9]))return;if(f==='ab'&&ab===false)return;if(mq&&norm(e[0]).indexOf(mq)<0)return;A.push({e:e,d:d,p:e[i],ab:ab});}));
const ps=A.map(x=>x.p).sort((a,b)=>a-b),q1=ps[Math.floor((ps.length-1)/3)],q2=ps[Math.floor((ps.length-1)*2/3)];MED=ps.length?ps[Math.floor((ps.length-1)/2)]:0;
A.forEach(x=>{x.c=x.p<=q1?'#2f9e44':x.p<=q2?'#f08c00':'#e03131';});A.sort($('or').value==='d'?(a,b)=>a.d-b.d:(a,b)=>a.p-b.p||a.d-b.d);LIST=A;SH=30;
const nac=IDX.medianas[k];
if(!A.length)info('No hay gasolineras con '+FN[k]+' a menos de '+R+' km de '+esc(CN)+(f||mq?' con esos filtros':'')+'. Amplía la distancia'+(f||mq?' o quita filtros':'')+'.');
else{const b=A.reduce((m,x)=>x.p<m.p?x:m,A[0]),ah=(MED-b.p)*50;info('<b>'+A.length+'</b> gasolineras con '+FN[k]+' a menos de '+R+' km de '+esc(CN)+'. La más barata: <b>'+esc(b.e[0])+'</b> a <b>'+eu(b.p)+'</b>'+(ah>=0.5?', que te ahorra <b>'+(ah.toFixed(2).replace('.',','))+' €</b> por depósito de 50 l frente al precio mediano de la zona ('+eu(MED)+')':'')+'. Mediana en España: '+eu(nac)+'. Datos del '+esc(IDX.fecha)+'.');}
lista();dibuja(fit);}
function fila(x,n){const e=x.e,ah=(MED-x.p)*50;return '<div class="gs"><div><b><i class="dot" style="background:'+x.c+'"></i>'+n+'. '+esc(e[0])+'</b>'+(x.ab===true?'<span class="tag ok">Abierta</span>':x.ab===false?'<span class="tag no">Cerrada</span>':'')+'<p>'+esc(e[1])+', '+esc(e[2])+' · <b>'+x.d.toFixed(1).replace('.',',')+' km</b></p><p class="note">'+esc(e[9])+'</p></div><div><div class="pr" style="color:'+x.c+'">'+eu(x.p)+'</div><p class="note" style="text-align:right">'+(ah>=0.5?'Ahorras '+ah.toFixed(2).replace('.',',')+' €/depósito':'&nbsp;')+'</p><p style="text-align:right;white-space:nowrap">'+(MAP?'<button type="button" class="lk" data-v="'+(n-1)+'">Mapa</button>':'')+'<a href="https://www.google.com/maps/dir/?api=1&destination='+e[3]+','+e[4]+'" target="_blank" rel="noopener">Cómo llegar</a></p></div></div>';}
function lista(){$('lst').innerHTML=LIST.slice(0,SH).map((x,n)=>fila(x,n+1)).join('')+(LIST.length>SH?'<button type="button" class="b2" id="mas" style="width:100%">Ver más gasolineras ('+(LIST.length-SH)+')</button>':'');}
function pop(x){const e=x.e,k=fuel();let h='<div class="pop"><b>'+esc(e[0])+'</b><br>'+esc(e[1])+', '+esc(e[2])+'<br><span class="note">'+x.d.toFixed(1).replace('.',',')+' km'+(x.ab===true?' · abierta ahora':x.ab===false?' · cerrada ahora':'')+'</span><table>';
Object.keys(FK).forEach(f=>{const v=e[FK[f]];if(v)h+='<tr'+(f===k?' style="font-weight:800"':'')+'><td>'+FN[f]+'</td><td>'+eu(v)+'</td></tr>';});
const ah=(MED-x.p)*50;return h+'</table><span class="note">'+esc(e[9])+'</span>'+(ah>=0.5?'<br><b style="color:#2f9e44">Ahorras '+ah.toFixed(2).replace('.',',')+' € por depósito</b>':'')+'<br><a href="https://www.google.com/maps/dir/?api=1&destination='+e[3]+','+e[4]+'" target="_blank" rel="noopener">Cómo llegar</a></div>';}
function dibuja(fit){if(!MAP||!IDX)return;LY.clearLayers();PL.clearLayers();$('zb').hidden=true;
if(!C){const k=fuel(),nm=IDX.medianas[k];IDX.provincias.forEach(p=>{const m=p[5][k];if(!m)return;L.circleMarker([p[2],p[3]],{radius:19,color:'#fff',weight:2,fillColor:m<=nm-0.015?'#2f9e44':m>=nm+0.015?'#e03131':'#f08c00',fillOpacity:.92}).bindTooltip(pc(m),{permanent:true,direction:'center',className:'ptp'}).on('click',()=>ir(p[2],p[3],p[1],true)).addTo(PL);});
if(fit){SKIP=Date.now();MAP.setView([40.1,-3.7],5);}return;}
const R=+$('km').value,ch=new Set(LIST.slice().sort((a,b)=>a.p-b.p).slice(0,12));
const ci=L.circle(C,{radius:R*1000,color:'#c2410c',weight:1.5,fill:false,dashArray:'5 5',interactive:false}).addTo(LY);
L.circleMarker(C,{radius:7,color:'#fff',weight:3,fillColor:'#1c7ed6',fillOpacity:1,interactive:false}).addTo(LY);
LIST.slice().reverse().forEach(x=>{const m=L.circleMarker([x.e[3],x.e[4]],{radius:ch.has(x)?9:6,color:'#fff',weight:1.5,fillColor:x.c,fillOpacity:.95}).bindPopup(()=>pop(x),{maxWidth:260,autoPanPaddingTopLeft:[56,12],autoPanPaddingBottomRight:[12,12]});
if(ch.has(x))m.bindTooltip(pc(x.p),{permanent:true,direction:'top',offset:[0,-7],className:'pp'});x.m=m;m.addTo(LY);});
if(fit){SKIP=Date.now();MAP.fitBounds(ci.getBounds(),{padding:[8,8]});}}
function zona(){if(Date.now()-SKIP<1200)return;if(!C||!MAP)return;const c=MAP.getCenter();$('zb').hidden=dist(C[0],C[1],c.lat,c.lng)<Math.max(1,+$('km').value*0.35);}
function portada(){const k=fuel(),t=(IDX.top[k]||[]);MED=0;LIST=[];
info('Mediana de '+FN[k]+' en España hoy: <b>'+eu(IDX.medianas[k])+'</b> ('+IDX.total.toLocaleString('es-ES')+' gasolineras, datos del '+esc(IDX.fecha)+'). Pulsa <b>Cerca de mí</b> o escribe tu municipio. Estas son las más baratas de España ahora mismo:');
$('lst').innerHTML=t.map((r,n)=>'<div class="gs"><div><b>'+(n+1)+'. '+esc(r[1])+'</b><p>'+esc(r[2])+' ('+esc(r[3])+')</p></div><div><div class="pr" style="color:#2f9e44">'+eu(r[0])+'</div><p style="text-align:right"><button type="button" class="lk" data-t="'+n+'">Ver la zona</button></p></div></div>').join('');dibuja(true);}
function tabla(){const k=fuel(),P=IDX.provincias.filter(p=>p[5][k]).sort((a,b)=>a[5][k]-b[5][k]);
$('tp').innerHTML='<tr><th>Provincia</th><th>'+FN[k]+' (mediana)</th><th>Gasolineras</th></tr>'+P.map(p=>'<tr data-p="'+p[0]+'"><td><a href="#map">'+esc(p[1])+'</a></td><td><b>'+eu(p[5][k])+'</b></td><td>'+p[4].toLocaleString('es-ES')+'</td></tr>').join('');}
async function lug(){if(!LUG){LUG=await fetch('carb/lugares.json').then(r=>r.json());LUG.n=LUG.m.map(m=>norm(m[0]));}return LUG;}
let SGR=[];async function sug(){const t=norm($('q2').value.trim());if(t.length<2){$('sg').innerHTML='';SGR=[];return;}try{await lug();}catch(e){return;}
let R=[];if(/^\d{5}$/.test(t)){if(LUG.cp[t])R=[[t,'código postal'].concat(LUG.cp[t])];}else{const s=[],c=[];LUG.n.forEach((n,i)=>{if(n.indexOf(t)===0)s.push(LUG.m[i]);else if(n.indexOf(t)>0)c.push(LUG.m[i]);});R=s.concat(c).slice(0,8);}
SGR=R;$('sg').innerHTML=R.length?R.map((m,i)=>'<button type="button" class="sgb" data-s="'+i+'">'+esc(m[0])+' <small>'+esc(m[1])+'</small></button>').join(''):(/^\d{1,4}$/.test(t)?'':'<p class="note">No encontramos ese municipio o código postal con gasolineras.</p>');}
function elige(i){const m=SGR[i];if(!m)return;$('q2').value=m[0];$('q2').blur();ir(m[2],m[3],m[0],true);}
function ubica(){if(!navigator.geolocation){info('Tu navegador no permite usar la ubicación. Escribe tu municipio o código postal.');return;}info('Buscando tu ubicación…');
navigator.geolocation.getCurrentPosition(p=>{$('q2').value='';ir(p.coords.latitude,p.coords.longitude,'tu ubicación',true);},()=>info('No hemos podido obtener tu ubicación. Revisa el permiso del navegador o escribe tu municipio o código postal.'),{timeout:12000,maximumAge:300000});}
$('ub').onclick=ubica;$('es').onclick=()=>{C=null;sv('cc','');$('q2').value='';pinta(true);};
$('cb').onchange=()=>{sv('cf',fuel());tabla();pinta(false);};$('km').onchange=()=>{if(C)carga(true);};
['or','ab'].forEach(id=>$(id).onchange=()=>pinta(false));$('mq').oninput=()=>pinta(false);
$('q2').oninput=sug;$('q2').onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();if(SGR.length)elige(0);else sug().then(()=>elige(0));}};
$('sg').onclick=e=>{const b=e.target.closest('[data-s]');if(b)elige(+b.dataset.s);};
$('zb').onclick=()=>{const c=MAP.getCenter();ir(c.lat,c.lng,'esta zona',false);};
$('lst').onclick=e=>{const b=e.target.closest('button');if(!b)return;if(b.id==='mas'){SH+=30;lista();return;}
if(b.dataset.t!==undefined){const r=IDX.top[fuel()][+b.dataset.t];$('km').value='10';ir(r[4],r[5],r[2],true);$('map').scrollIntoView({behavior:'smooth',block:'center'});return;}
const x=LIST[+b.dataset.v];if(x&&x.m&&MAP){$('map').scrollIntoView({behavior:'smooth',block:'center'});SKIP=Date.now();MAP.setView([x.e[3],x.e[4]],Math.max(MAP.getZoom(),15),{animate:false});setTimeout(()=>{x.m.openPopup();},250);}};
$('tp').onclick=e=>{const r=e.target.closest('[data-p]');if(!r)return;e.preventDefault();const p=IDX.provincias.find(q=>q[0]===r.dataset.p);if(p){$('km').value='25';ir(p[2],p[3],p[1],true);$('map').scrollIntoView({behavior:'smooth',block:'center'});}};
(function(){const f=gv('cf');if(f&&FK[f])$('cb').value=f;})();
fetch('carb/index.json').then(r=>r.json()).then(j=>{IDX=j;tabla();let s=null;try{s=JSON.parse(gv('cc')||'null');}catch(e){}if(s&&s.length===3){C=[s[0],s[1]];CN=s[2];carga(true);}else portada();
const io=('IntersectionObserver' in window)?new IntersectionObserver(es=>{if(es.some(x=>x.isIntersecting)){io.disconnect();initMap();}},{rootMargin:'300px'}):null;if(io)io.observe($('map'));else initMap();})
.catch(()=>info('No hemos podido cargar los precios. Inténtalo en unos minutos.'));"""))

# --- Última matrícula (dgt/ultima.json lo genera el workflow a partir del fichero de la DGT) ---
S['tools'].append(("ultima-matricula", "¿Por qué letra van las matrículas?", "Última matrícula asignada en España, ritmo de matriculaciones y cuándo llegará la siguiente letra.", ""))
S['aff']["ultima-matricula"] = amz("portamatriculas coche", "Portamatrículas") + SEG
P.append(("ultima-matricula", "Última matrícula en España: ¿por qué letra van las matrículas hoy? | CocheCuentas",
"Consulta por qué letra van las matrículas en España hoy, la última serie asignada según el registro de la DGT, cuántas matrículas se asignan al mes y cuándo llegará la siguiente letra.",
"""<p class="lead">La serie de letras más reciente que aparece en el registro de vehículos de la DGT, actualizada cada día.</p>
<div class="card" id="um">Cargando…</div>
<h2>Cómo avanzan las matrículas en España</h2><p>Desde septiembre de 2000 las matrículas siguen un orden único para todo el país: cuatro números del 0000 al 9999 y tres letras que empiezan en BBB. Cuando una serie llega al 9999, pasa a la siguiente combinación de letras. No se usan vocales ni las letras Ñ y Q, para evitar confusiones y palabras malsonantes.</p>
<h2>¿De qué año es un coche por su matrícula?</h2><p>Como el orden es correlativo, las letras indican la fecha aproximada de matriculación. Consulta cualquier matrícula en nuestra herramienta de <a href="historial-coche-matricula.html">historial de un coche por matrícula</a> y te diremos su año, su etiqueta y su próxima ITV.</p>
<p class="note">Fuente: fichero abierto de distintivos ambientales del parque de vehículos de la DGT. Mostramos la serie más alta con vehículos registrados en el último fichero publicado; puede ir uno o dos días por detrás de la última placa entregada.</p>""",
[("¿Por qué letra van las matrículas?", "Arriba tienes la última serie registrada en el fichero oficial de la DGT, que actualizamos cada día."),
 ("¿Cuándo llegará la letra P a las matrículas?", "Lo estimamos arriba según el ritmo de matriculaciones del último año. Depende de cuántos coches se vendan, así que la fecha puede adelantarse o retrasarse unos meses."),
 ("¿Qué letras no se usan en las matrículas?", "No se usan las vocales (A, E, I, O, U) ni las letras Ñ y Q.")],
"¿Por qué letra van las matrículas?",
"""const LET='BCDFGHJKLMNPRSTVWXYZ';const ix=s=>LET.indexOf(s[0])*400+LET.indexOf(s[1])*20+LET.indexOf(s[2]);const sx=i=>LET[Math.floor(i/400)]+LET[Math.floor(i/20)%20]+LET[i%20];
const Y=[['BBB',2000],['BDR',2001],['BRT',2002],['CDC',2003],['CRC',2004],['DFF',2005],['DVB',2006],['FKC',2007],['FYY',2008],['GKH',2009],['GSR',2010],['HBG',2011],['HHT',2012],['HNK',2013],['HVF',2014],['JBY',2015],['JKZ',2016],['JVZ',2017],['KGN',2018],['KSS',2019],['LDR',2020],['LMC',2021],['LVV',2022],['MDF',2023],['MMN',2024],['MXP',2025],['NJS',2026]];
fetch('dgt/ultima.json',{cache:'no-store'}).then(r=>r.json()).then(u=>{const cur=ix(u.serie),pm=(ix('NJS')-ix('MXP'))/12;const nl=LET[LET.indexOf(u.serie[0])+1];const nxt=nl+'BB';const meses=(ix(nxt)-cur)/pm;const f=new Date();f.setMonth(f.getMonth()+Math.round(meses));
document.getElementById('um').innerHTML='<p>Última matrícula registrada en la DGT</p><div class="placa" style="font-size:2rem">'+(u.numero!==null?String(u.numero).padStart(4,'0')+' ':'')+u.serie+'</div><p class="note">Dato del fichero de la DGT del '+u.fecha+'</p>'+
'<table><tr><td>Matrículas al mes (último año)</td><td><b>unas '+Math.round(pm*10000).toLocaleString('es-ES')+'</b> ('+pm.toFixed(1).replace('.',',')+' series de letras)</td></tr><tr><td>Llegada de la letra '+nl+' ('+nxt+')</td><td><b>'+f.toLocaleDateString('es-ES',{month:'long',year:'numeric'})+'</b> (estimación)</td></tr></table>'+
'<h3>Primera serie de cada año</h3><table><tr><th>Año</th><th>Letras</th></tr>'+Y.slice().reverse().map(y=>'<tr><td>'+y[1]+'</td><td>'+y[0]+'</td></tr>').join('')+'</table>';}).catch(()=>{document.getElementById('um').textContent='No hemos podido cargar el dato. Inténtalo en unos minutos.';});"""))

# --- Impuesto de matriculación (IEDMT) ---
S['tools'].insert(5, ("impuesto-matriculacion", "Impuesto de matriculación", "Cuánto pagarás al matricular un coche nuevo o importado según su CO2 y tu comunidad.", ""))
S['aff']["impuesto-matriculacion"] = SEG + amz("portamatriculas coche", "Portamatrículas")
P.append(("impuesto-matriculacion", "Impuesto de matriculación 2026: calculadora por CO2 y comunidad | CocheCuentas",
"Calcula el impuesto de matriculación de tu coche nuevo o importado: tramos de CO2 WLTP, tipos de cada comunidad, Canarias, familia numerosa y coches usados de importación.",
"""<p class="lead">Mete el precio, las emisiones de CO2 y tu comunidad, y te mostramos qué tramo te toca y cuánto pagarás en el modelo 576.</p>
<div class="card"><label for="t">¿Qué vas a matricular?</label><select id="t" onchange="modo();calc()"><option value="n">Coche nuevo comprado en España</option><option value="u">Coche usado importado (valor de tablas de Hacienda)</option></select>
<div class="row"><div id="bn"><label for="pr">Precio sin IVA (€)</label><input id="pr" inputmode="decimal" value="28000"></div>
<div id="bu1" style="display:none"><label for="vt">Valor de tablas del modelo nuevo (€)</label><input id="vt" inputmode="decimal" value="35000"></div>
<div id="bu2" style="display:none"><label for="an">Antigüedad (años desde la 1.ª matriculación)</label><input id="an" inputmode="decimal" value="4"></div>
<div><label for="co">Emisiones CO2 WLTP (g/km)</label><input id="co" inputmode="numeric" value="135"></div>
<div><label for="ca">Comunidad donde lo matriculas</label><select id="ca">
<option value="g">Aragón, Castilla y León, Castilla-La Mancha, Extremadura, Galicia, Madrid, La Rioja</option>
<option value="16.9">Andalucía</option>
<option value="16">Asturias, Baleares, Cataluña o Comunidad Valenciana</option><option value="15.9">Región de Murcia</option><option value="15">Cantabria</option>
<option value="c">Canarias</option><option value="0">Ceuta o Melilla</option></select></div>
<div><label class="chk" style="margin-top:34px"><input type="checkbox" id="fn"><span>Familia numerosa (5 a 9 plazas)</span></label></div></div>
<button onclick="calc()">Calcular impuesto</button><div class="res" id="r"></div></div>
<p class="note">El CO2 WLTP viene en la ficha técnica (casilla V.7) o en la ficha del modelo del concesionario. Los eléctricos puros y los coches de hasta 120 g/km pagan 0 €. Navarra y País Vasco tienen su propia Hacienda foral: confirma allí los tipos.</p>
<h2>Tramos y tipos en 2026</h2><table><tr><th>CO2 WLTP</th><th>Península y Baleares</th><th>Canarias</th></tr>
<tr><td>Hasta 120 g/km</td><td>0 %</td><td>0 %</td></tr><tr><td>Más de 120 y menos de 160</td><td>4,75 %</td><td>3,75 %</td></tr>
<tr><td>De 160 a menos de 200</td><td>9,75 %</td><td>8,75 %</td></tr><tr><td>200 g/km o más</td><td>14,75 %*</td><td>13,75 %</td></tr></table>
<p class="note">* En el último tramo, Andalucía aplica el 16,9 %; Asturias, Baleares, Cataluña y la Comunitat Valenciana aplican el 16 %, Murcia el 15,9 % y Cantabria el 15 %. En Ceuta y Melilla el tipo es 0 %. Fuente: artículo 70 de la Ley 38/1992 de Impuestos Especiales y leyes autonómicas de tributos cedidos.</p>
<h2>Cómo se calcula</h2><p>Impuesto = base imponible × tipo del tramo. En un <b>coche nuevo</b>, la base es el precio de venta sin IVA (incluidos extras y transporte, descontados los descuentos que aparezcan en factura). En un <b>coche usado importado</b> se paga sobre su valor de mercado: Hacienda toma el precio medio del modelo nuevo (Orden de precios medios de venta) y le aplica un porcentaje según los años: 100 % el primer año, 84 % hasta 2, 67 % hasta 3, 56 % hasta 4, 47 % hasta 5, 39 % hasta 6, 34 % hasta 7, 28 % hasta 8, 24 % hasta 9, 19 % hasta 10, 17 % hasta 11, 13 % hasta 12 y 10 % a partir de 12 años.</p>
<p><b>Ejemplo:</b> un SUV de gasolina de 28.000 € sin IVA y 135 g/km cae en el tramo del 4,75 %: paga 1.330 € de impuesto de matriculación. Si emitiera 118 g/km pagaría 0 €; por eso, al elegir versión, unos pocos gramos de CO2 pueden ahorrarte más de mil euros.</p>
<h2>Quién no paga o paga menos</h2><ul><li>Coches de hasta 120 g/km y eléctricos: 0 %.</li><li>Familias numerosas: base reducida al 50 % en vehículos de 5 a 9 plazas (con reconocimiento previo de Hacienda, modelo 05).</li><li>Personas con discapacidad, taxis, autoescuelas y empresas de alquiler: exentos con reconocimiento previo.</li><li>Traslado de residencia desde el extranjero: exento si cumples los requisitos de residencia y uso previo.</li><li>Coches de segunda mano ya matriculados en España: no pagan este impuesto, pagan el de transmisiones (ITP) al cambiar de dueño.</li></ul>
<p class="note">Se declara con el <a href="https://sede.agenciatributaria.gob.es/Sede/procedimientoini/GE03.shtml" rel="noopener" target="_blank">modelo 576 de la Agencia Tributaria</a> antes de matricular en la DGT. En un coche nuevo normalmente lo gestiona el concesionario y va incluido en el precio final.</p>""",
[("¿Cuánto es el impuesto de matriculación de un coche?", "Depende de sus emisiones de CO2 WLTP: 0 % hasta 120 g/km, 4,75 % por encima de 120 y por debajo de 160, 9,75 % de 160 a 199 y 14,75 % desde 200 g/km (entre el 15 % y el 16,9 % en Andalucía, Asturias, Baleares, Cantabria, Cataluña, Murcia y Comunitat Valenciana), aplicado sobre el precio sin IVA."),
 ("¿Los coches eléctricos pagan impuesto de matriculación?", "No. Los eléctricos puros y, en general, cualquier coche con 120 g/km de CO2 o menos tributan al 0 %."),
 ("¿Un coche de segunda mano paga impuesto de matriculación?", "Solo si viene del extranjero y se matricula por primera vez en España. Si ya tenía matrícula española, al comprarlo pagas el impuesto de transmisiones patrimoniales (ITP), no el de matriculación."),
 ("¿Cómo se calcula el impuesto de matriculación de un coche importado?", "Sobre el valor de mercado que fija Hacienda: el precio medio del modelo nuevo multiplicado por el porcentaje de su antigüedad (por ejemplo, 47 % con 4 a 5 años), y a ese valor se le aplica el tipo de su tramo de CO2.")],
"Calculadora del impuesto de matriculación",
"""const DEP=[100,84,67,56,47,39,34,28,24,19,17,13,10];
function modo(){const u=document.getElementById('t').value=='u';document.getElementById('bn').style.display=u?'none':'';document.getElementById('bu1').style.display=u?'':'none';document.getElementById('bu2').style.display=u?'':'none';}
function calc(){const u=document.getElementById('t').value=='u',co=v('co'),ca=document.getElementById('ca').value;
let base,txt='';if(u){const a=v('an'),i=a<=1?0:Math.min(12,Math.ceil(a)-1),p=DEP[i];base=v('vt')*p/100;txt='Valor fiscal: '+eur(v('vt'))+' × '+p+' % = <b>'+eur(base)+'</b><br>';}else base=v('pr');
if(document.getElementById('fn').checked){base/=2;txt+='Base reducida al 50 % por familia numerosa.<br>';}
const b=co<=120?0:co<160?1:co<200?2:3;let T=[0,4.75,9.75,14.75];if(ca=='c')T=[0,3.75,8.75,13.75];else if(ca=='0')T=[0,0,0,0];else if(ca!='g')T=[0,4.75,9.75,parseFloat(ca)];
const t=T[b],imp=base*t/100,TR=['hasta 120 g/km','de 121 a 159 g/km','de 160 a 199 g/km','200 g/km o más'];
let sig='';if(b>0&&ca!='0'){const lim=[0,120,159,199][b];sig='<br>Con '+lim+' g/km bajarías al tramo del '+nf(T[b-1])+' %: pagarías '+eur(base*T[b-1]/100)+' ('+eur(imp-base*T[b-1]/100)+' menos).';}
show('r','Impuesto de matriculación:<b class="big">'+eur(imp)+'</b>'+txt+'Tramo: <b>'+TR[b]+'</b> → tipo del <b>'+nf(t)+' %</b> sobre '+eur(base)+sig);}"""))

# --- Multa por exceso de velocidad (Anexo IV RDL 6/2015 + márgenes Orden ICT/155/2020) ---
S['tools'].insert(6, ("multa-exceso-velocidad", "Multa por exceso de velocidad", "Cuánto te multan y cuántos puntos pierdes, con el margen del radar ya descontado.", ""))
S['aff']["multa-exceso-velocidad"] = amz("navegador gps coche avisador radares", "Navegadores GPS con aviso de límites") + amz("camara coche dashcam", "Cámaras para coche (dashcam)")
P.append(("multa-exceso-velocidad", "Multa por exceso de velocidad: calculadora con margen del radar 2026 | CocheCuentas",
"Calcula la multa y los puntos por exceso de velocidad según la tabla de la DGT: descuenta el margen de error del radar fijo o móvil y te dice si es grave, muy grave o delito.",
"""<p class="lead">Pon el límite de la vía y la velocidad que marcó el radar. Descontamos el margen de error legal y calculamos la multa, los puntos y lo que pagarías con pronto pago.</p>
<div class="card"><div class="row"><div><label for="l">Límite de la vía (km/h)</label><select id="l"><option>20</option><option>30</option><option>40</option><option selected>50</option><option>60</option><option>70</option><option>80</option><option>90</option><option>100</option><option>110</option><option>120</option></select></div>
<div><label for="vm">Velocidad captada por el radar (km/h)</label><input id="vm" inputmode="numeric" value="78"></div></div>
<label for="rt">Tipo de radar</label><select id="rt"><option value="5">Fijo o de tramo (margen 5 km/h o 5 %)</option><option value="7" selected>Móvil: coche, trípode, helicóptero o dron (7 km/h o 7 %)</option><option value="0">Sin margen (velocidad ya corregida en la multa)</option></select>
<label for="vu">Tipo de vía</label><select id="vu"><option value="u">Urbana (dentro de poblado)</option><option value="i">Interurbana (carretera, autovía, autopista)</option></select>
<button onclick="calc()">Calcular multa</button><div class="res" id="r"></div></div>
<p class="note">En la notificación de la multa aparecen la velocidad medida y la «velocidad corregida» tras aplicar el margen: es esta última la que cuenta. Si ya la tienes, elige «Sin margen».</p>
<h2>Tabla de multas por velocidad de la DGT</h2>
<table><tr><th>Exceso sobre el límite</th><th>Vías de 20 a 50 km/h</th><th>Vías de 60 a 120 km/h</th><th>Multa</th><th>Puntos</th></tr>
<tr><td>Grave</td><td>hasta +20</td><td>hasta +30</td><td>100 €</td><td>0</td></tr>
<tr><td>Grave</td><td>+21 a +30</td><td>+31 a +50</td><td>300 €</td><td>2</td></tr>
<tr><td>Grave</td><td>+31 a +40</td><td>+51 a +60</td><td>400 €</td><td>4</td></tr>
<tr><td>Grave</td><td>+41 a +50</td><td>+61 a +70</td><td>500 €</td><td>6</td></tr>
<tr><td>Muy grave</td><td>más de +50</td><td>más de +70</td><td>600 €</td><td>6</td></tr></table>
<p class="note">Fuente: anexo IV del <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2015-11722" rel="noopener" target="_blank">texto refundido de la Ley de Tráfico (RDL 6/2015)</a>. Superar el límite en más de 60 km/h en vía urbana o en más de 80 km/h en interurbana es delito (artículo 379 del Código Penal).</p>
<h2>El margen de error de los radares</h2><p>Los cinemómetros tienen un margen de error legal (Orden ICT/155/2020) que se resta a la velocidad medida antes de aplicar la tabla. Para los radares en servicio con verificación periódica es de <b>5 km/h en los fijos y de tramo, y 7 km/h en los móviles, hasta 100 km/h</b>; por encima de 100 km/h se aplica un <b>5 % y un 7 %</b> respectivamente. La velocidad corregida se redondea a la baja.</p>
<p><b>Ejemplo:</b> un radar móvil capta 78 km/h en una calle de 50. Margen: 7 km/h, velocidad corregida 71 km/h, es decir, 21 km/h de exceso. Eso son <b>300 € y 2 puntos</b>, o 150 € si pagas en los 20 días naturales siguientes a la notificación. Si el radar fuera fijo, la velocidad corregida sería 73 km/h y la multa la misma; a 76 km/h medidos con radar móvil (69 corregidos) solo serían 100 € y ningún punto.</p>
<h2>Pronto pago y recursos</h2><p>Pagando en los <b>20 días naturales</b> desde la notificación la multa se reduce a la mitad, pero renuncias a presentar alegaciones y los puntos se pierden igual. Si crees que hay un error (matrícula, señalización o velocidad), puedes alegar en ese mismo plazo en la <a href="https://sede.dgt.gob.es/es/multas/" rel="noopener" target="_blank">sede electrónica de la DGT</a>.</p>
<p>¿La multa viene de un radar de tramo? Ahí cuenta tu velocidad media entre los dos arcos: calcúlala con la <a href="radar-de-tramo.html">calculadora de radar de tramo</a>.</p>
<p>¿Te preocupa lo que gastas en carretera? Mira cuánto ahorras bajando de 120 a 110 con la calculadora de <a href="coste-por-km.html">coste por kilómetro</a> o calcula el <a href="coste-viaje-coche.html">coste de tu viaje</a>.</p>""",
[("¿Cuánto es la multa por ir a 140 en una autovía de 120?", "Con radar fijo se descuenta un 5 % (7 km/h) y queda en 133 km/h; con radar móvil un 7 % (9,8 km/h) y queda en 130. Son 13 o 10 km/h de exceso: 100 € (50 € con pronto pago) y sin pérdida de puntos."),
 ("¿A partir de cuántos km/h te quitan puntos?", "En vías de 60 km/h o más, a partir de 31 km/h por encima del límite (ya descontado el margen del radar). En vías de 50 km/h o menos, a partir de 21 km/h por encima."),
 ("¿Cuál es el margen de error de los radares?", "Para radares en servicio, 5 km/h los fijos y de tramo y 7 km/h los móviles hasta 100 km/h; por encima de 100 km/h, el 5 % y el 7 %. Los radares nuevos en fase de pruebas tienen márgenes menores (3 km/h o 3 % y 5 km/h o 5 %)."),
 ("¿Cuándo es delito el exceso de velocidad?", "Cuando superas el límite en más de 60 km/h en vía urbana o en más de 80 km/h en vía interurbana. Puede castigarse con prisión de 3 a 6 meses o multa, trabajos en beneficio de la comunidad y la retirada del carné de 1 a 4 años.")],
"Calculadora de multas por exceso de velocidad",
"""function calc(){const L=+document.getElementById('l').value,m=v('vm'),mg=+document.getElementById('rt').value,urb=document.getElementById('vu').value=='u';
const marg=mg==0?0:(m>100?m*mg/100:mg),c=Math.floor(m-marg+1e-9),ex=c-L;
if(ex<=0){show('r','Velocidad corregida: <b class="big">'+c+' km/h</b>No superas el límite de '+L+' km/h una vez descontado el margen de '+nf(marg,1)+' km/h: <b>no hay multa</b>.');return;}
const B=L<=50?[20,30,40,50]:[30,50,60,70],F=[[100,0],[300,2],[400,4],[500,6],[600,6]];let i=0;while(i<4&&ex>B[i])i++;
const f=F[i],del=ex>(urb?60:80),vc='Velocidad corregida: <b>'+c+' km/h</b> (margen de '+nf(marg,1)+' km/h) → <b>'+ex+' km/h</b> por encima del límite de '+L+'.';
if(del){show('r','Resultado:<b class="big">Delito contra la seguridad vial</b>'+vc+'<br>Superar el límite en más de '+(urb?60:80)+' km/h en vía '+(urb?'urbana':'interurbana')+' no se sanciona con multa de tráfico sino por la vía penal (art. 379 del Código Penal): prisión de 3 a 6 meses o multa de 6 a 12 meses o trabajos en beneficio de la comunidad, y siempre retirada del carné de 1 a 4 años. No hay pronto pago.');return;}
let h='Multa:<b class="big">'+eur(f[0])+(f[1]?' y '+f[1]+' puntos':' sin puntos')+'</b>'+vc+'<br>Infracción <b>'+(i==4?'muy grave':'grave')+'</b>. Con pronto pago: <b>'+eur(f[0]/2)+'</b>'+(f[1]?' (los puntos se pierden igual)':'')+'.';
if(i<4){const sig=L+B[i]+1,med=mg==0?sig:Math.ceil(sig>100?sig/(1-mg/100):sig+mg);h+='<br>El siguiente tramo ('+eur(F[i+1][0])+') empieza en '+sig+' km/h corregidos'+(mg?', unos '+med+' km/h medidos':'')+'.';}
if(i==4)h+='<br>A partir de '+(L+(urb?61:81))+' km/h corregidos sería delito (art. 379 del Código Penal).';
show('r',h);}"""))

# --- Impuesto de circulación (IVTM, art. 95 RDL 2/2004) y caballos fiscales (anexo V RD 2822/1998) ---
S['tools'].insert(6, ("impuesto-circulacion", "Impuesto de circulación y caballos fiscales", "Calcula los CV fiscales de tu coche y cuánto pagarás de IVTM según tu ayuntamiento.", ""))
S['aff']["impuesto-circulacion"] = SEG + amz("soporte etiqueta dgt parabrisas", "Porta-etiquetas DGT")
P.append(("impuesto-circulacion", "Impuesto de circulación: calculadora con caballos fiscales (IVTM) | CocheCuentas",
"Calcula los caballos fiscales de tu coche a partir de la cilindrada o los kW y cuánto pagarás de impuesto de circulación (IVTM): cuota legal mínima y máxima, coeficiente de tu ayuntamiento y bonificaciones.",
"""<p class="lead">Con la cilindrada y el número de cilindros (o los kW si es eléctrico) calculamos los caballos fiscales con la fórmula oficial y lo que pagarás de impuesto de circulación según el coeficiente de tu ayuntamiento.</p>
<div class="card"><label for="mo">Tipo de motor</label><select id="mo" onchange="modo();calc()"><option value="4">Gasolina o diésel (4 tiempos)</option><option value="2">Motor de 2 tiempos</option><option value="e">Eléctrico</option><option value="c">Ya sé los caballos fiscales</option></select>
<div class="row" id="rc"><div><label for="cc">Cilindrada (cm³)</label><input id="cc" inputmode="numeric" value="1498"></div><div><label for="ci">Número de cilindros</label><input id="ci" inputmode="numeric" value="4"></div></div>
<div id="re" style="display:none"><label for="kw">Potencia efectiva (kW)</label><input id="kw" inputmode="decimal" value="70"><p class="note">Es la potencia máxima sostenida (30 minutos) que figura en la ficha técnica, no la potencia de pico que anuncia la marca.</p></div>
<div id="rf" style="display:none"><label for="cf">Caballos fiscales (CVF)</label><input id="cf" inputmode="decimal" value="11,5"><p class="note">Aparecen en la ficha técnica del vehículo (tarjeta ITV) como potencia fiscal.</p></div>
<div class="row"><div><label for="co">Coeficiente de tu ayuntamiento (1 a 2)</label><input id="co" inputmode="decimal" value="2"></div>
<div><label for="bo">Bonificación de tu ayuntamiento</label><select id="bo"><option value="0">Ninguna</option><option value="50">50 %</option><option value="75">75 % (habitual en eléctricos)</option><option value="100">100 % (históricos)</option></select></div></div>
<button onclick="calc()">Calcular impuesto</button><div class="res" id="r" aria-live="polite"></div></div>
<p class="note">El coeficiente lo fija cada ayuntamiento en su ordenanza fiscal del impuesto sobre vehículos de tracción mecánica: la ley permite entre 1 (cuota mínima) y 2 (el doble). Si en tu ordenanza aparece directamente la tabla en euros, elige la fila de tus caballos fiscales.</p>
<h2>Tarifas mínimas del impuesto de circulación (turismos)</h2>
<table><tr><th>Caballos fiscales</th><th>Cuota mínima (coef. 1)</th><th>Cuota máxima (coef. 2)</th></tr>
<tr><td>Menos de 8</td><td>12,62 €</td><td>25,24 €</td></tr><tr><td>De 8 a 11,99</td><td>34,08 €</td><td>68,16 €</td></tr>
<tr><td>De 12 a 15,99</td><td>71,94 €</td><td>143,88 €</td></tr><tr><td>De 16 a 19,99</td><td>89,61 €</td><td>179,22 €</td></tr><tr><td>20 o más</td><td>112,00 €</td><td>224,00 €</td></tr></table>
<p class="note">Fuente: artículo 95 del <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2004-4214" rel="noopener" target="_blank">texto refundido de la Ley de Haciendas Locales (RDL 2/2004)</a>. Las ordenanzas pueden bonificar hasta el 75 % según el carburante o el motor y hasta el 100 % a los vehículos con 25 años o más.</p>
<h2>Cómo se calculan los caballos fiscales</h2><p>La fórmula oficial está en el anexo V del <a href="https://www.boe.es/buscar/act.php?id=BOE-A-1999-1826" rel="noopener" target="_blank">Reglamento General de Vehículos</a>. Para motores de 4 tiempos: <b>CVF = 0,08 × (0,785 × D² × R)<sup>0,6</sup> × N</b>, donde D es el diámetro del cilindro y R la carrera del pistón en centímetros, y N el número de cilindros. Como 0,785 × D² × R es la cilindrada de cada cilindro, basta con dividir la cilindrada total entre el número de cilindros. En motores de 2 tiempos el coeficiente es 0,11, y en eléctricos <b>CVF = potencia efectiva en kW ÷ 5,152</b>. El resultado se redondea a la baja con dos decimales.</p>
<p><b>Ejemplo:</b> un 1.5 gasolina de 4 cilindros (1.498 cm³) tiene 374,5 cm³ por cilindro: 0,08 × 374,5<sup>0,6</sup> × 4 = <b>11,20 CVF</b>, en el tramo de 8 a 11,99. Paga entre 34,08 € y 68,16 € según el ayuntamiento. El mismo coche con un motor de 1.598 cm³ pasaría a 11,64 CVF y seguiría en el mismo tramo; un 2.0 de 4 cilindros (1.995 cm³) ya tiene 13,30 CVF y paga entre 71,94 € y 143,88 €.</p>
<h2>Quién paga y cuándo</h2><p>Paga quien figure como titular del coche el <b>1 de enero</b>, aunque lo venda en febrero. Solo se prorratea por trimestres en el año de la primera matriculación y en el de la baja definitiva. ¿Vas a comprar? Calcula también el <a href="impuesto-matriculacion.html">impuesto de matriculación</a>, el <a href="coste-anual-coche.html">coste anual real del coche</a> o consulta la <a href="etiqueta-dgt.html">etiqueta DGT por matrícula</a>, que en muchas ciudades da derecho a bonificaciones.</p>""",
[("¿Cuánto se paga de impuesto de circulación?", "Depende de los caballos fiscales y del ayuntamiento. Para turismos, entre 12,62 € y 25,24 € al año con menos de 8 CVF, y entre 112 € y 224 € con 20 CVF o más. La mayoría de coches de 1.2 a 1.6 están en el tramo de 8 a 11,99 CVF: entre 34,08 € y 68,16 €."),
 ("¿Cómo calculo los caballos fiscales de mi coche?", "Con la fórmula del Reglamento General de Vehículos: 0,08 × (cilindrada ÷ cilindros)^0,6 × cilindros para motores de 4 tiempos. En eléctricos se divide la potencia efectiva en kW entre 5,152. También vienen en la ficha técnica."),
 ("¿Los coches eléctricos pagan impuesto de circulación?", "Sí, pero la ley permite a los ayuntamientos bonificar hasta el 75 % según el motor o el carburante, y muchas ciudades, como Madrid o Barcelona, lo aplican a los eléctricos. Revisa la ordenanza fiscal de tu municipio."),
 ("¿Quién paga el impuesto de circulación si vendo el coche?", "El que era titular el 1 de enero paga el año entero. La ley solo prorratea por trimestres en el año de la primera matriculación y en el de la baja definitiva, así que en una venta se suele pactar el reparto entre comprador y vendedor.")],
"Calculadora del impuesto de circulación y los caballos fiscales",
"""function modo(){const m=document.getElementById('mo').value;document.getElementById('rc').style.display=(m=='4'||m=='2')?'':'none';document.getElementById('re').style.display=m=='e'?'':'none';document.getElementById('rf').style.display=m=='c'?'':'none';}
function calc(){const m=document.getElementById('mo').value;let cvf,how='';
if(m=='e'){cvf=v('kw')/5.152;how=nf(v('kw'),1)+' kW ÷ 5,152';}
else if(m=='c'){cvf=v('cf');}
else{const cc=v('cc'),n=Math.max(1,Math.round(v('ci')));cvf=(m=='2'?0.11:0.08)*Math.pow(cc/n,0.6)*n;how=(m=='2'?'0,11':'0,08')+' × ('+nf(cc,0)+' ÷ '+n+')<sup>0,6</sup> × '+n;}
cvf=Math.floor(cvf*100+1e-6)/100;if(!(cvf>0)){show('r','Revisa los datos del motor.');return;}
const T=[[8,12.62,'menos de 8'],[12,34.08,'de 8 a 11,99'],[16,71.94,'de 12 a 15,99'],[20,89.61,'de 16 a 19,99'],[1e9,112,'20 o más']];
let i=0;while(cvf>=T[i][0])i++;const b=T[i][1],co=Math.min(2,Math.max(1,v('co')||1)),bo=+document.getElementById('bo').value,c=b*co*(1-bo/100);
let h='Impuesto de circulación al año:<b class="big">'+eur(c)+'</b>Potencia fiscal: <b>'+nf(cvf,2)+' CVF</b>'+(how?' ('+how+')':'')+' → tramo <b>'+T[i][2]+'</b> caballos fiscales.';
h+='<br>Según el ayuntamiento, entre <b>'+eur(b)+'</b> (coeficiente 1) y <b>'+eur(b*2)+'</b> (coeficiente 2). Con coeficiente '+nf(co,2)+(bo?' y bonificación del '+bo+' %':'')+': '+eur(c)+'.';
if(i<4){const lim=T[i][0];h+='<br>A partir de '+nf(lim,0)+' CVF cambiarías al tramo siguiente ('+eur(T[i+1][1]*co*(1-bo/100))+' con tu coeficiente).';}
show('r',h);}
modo();"""))

# --- ¿Qué coche me puedo permitir? Presupuesto según ingresos, gastos de uso y financiación (combustible: media oficial de carb/index.json) ---
S['tools'].insert(3, ("que-coche-me-puedo-permitir", "¿Qué coche me puedo permitir?", "El precio máximo de coche según tu sueldo, la entrada y lo que cuesta mantenerlo.", "Presupuesto"))
S['aff']["que-coche-me-puedo-permitir"] = SEG + ext("https://www.bde.es/wbe/es/para-ciudadanos/", "Guía del Banco de España sobre préstamos")
P.append(("que-coche-me-puedo-permitir", "¿Qué coche me puedo permitir según mi sueldo? Calculadora | CocheCuentas",
"Calcula el precio máximo de coche que puedes pagar con tu sueldo: cuota máxima, entrada, financiación y gastos reales de seguro, gasolina, mantenimiento e impuesto.",
"""<p class="lead">Pon tus ingresos netos, lo que tienes ahorrado para la entrada y cuánto vas a usar el coche. Verás la cuota que puedes asumir y el <b>precio máximo</b> de coche que encaja en tu bolsillo, contando lo que cuesta mantenerlo.</p>
<div class="card"><div class="row"><div><label for="in">Ingresos netos al mes del hogar (€)</label><input id="in" inputmode="decimal" value="2000"></div>
<div><label for="pc">Máximo para el coche, todo incluido (% de ingresos)</label><input id="pc" inputmode="decimal" value="20"></div>
<div><label for="en">Entrada o ahorro disponible (€)</label><input id="en" inputmode="decimal" value="3000"></div>
<div><label for="ti">TIN de la financiación (%)</label><input id="ti" inputmode="decimal" value="8"></div>
<div><label for="pl">Plazo (meses)</label><select id="pl"><option>36</option><option>48</option><option selected>60</option><option>72</option><option>84</option></select></div>
<div><label for="km">Kilómetros al año</label><input id="km" inputmode="numeric" value="12000"></div>
<div><label for="co">Consumo (l/100 km)</label><input id="co" inputmode="decimal" value="6"></div>
<div><label for="cb">Precio del combustible (€/l)</label><input id="cb" inputmode="decimal" value="1,55"></div>
<div><label for="se">Seguro al año (€)</label><input id="se" inputmode="decimal" value="450"></div>
<div><label for="ma">Mantenimiento, ITV y neumáticos al año (€)</label><input id="ma" inputmode="decimal" value="400"></div>
<div><label for="iv">Impuesto de circulación y aparcamiento al año (€)</label><input id="iv" inputmode="decimal" value="80"></div></div>
<p class="note" id="pn">Precio del combustible: media orientativa de gasolina 95.</p>
<button onclick="calc()">Calcular mi presupuesto</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>Cómo se calcula</h2><p>Primero fijamos lo que puedes destinar al coche cada mes: un porcentaje de tus ingresos netos. Muchos asesores financieros recomiendan que el coste <b>total</b> del coche (cuota, combustible, seguro, mantenimiento e impuestos) no supere el <b>15-20 %</b> de lo que entra en casa. Después restamos los gastos de uso y lo que queda es la <b>cuota máxima</b>. Con esa cuota, el TIN y el plazo calculamos el capital que puedes pedir (sistema francés) y le sumamos tu entrada.</p>
<p><b>Fórmulas:</b> cuota máxima = ingresos × % − gastos de uso ÷ 12. Capital = cuota × (1 − (1 + i)<sup>−n</sup>) ÷ i, con i = TIN ÷ 12. Precio máximo = capital + entrada.</p>
<p><b>Ejemplo:</b> con 2.000 € netos y un 20 %, tienes 400 € al mes. Un coche que hace 12.000 km al año gastando 6 l/100 km a 1,55 €/l consume 1.116 € de combustible; con 450 € de seguro, 400 € de mantenimiento y 80 € de impuesto, el uso cuesta unos 170 € al mes. Te quedan 229 € de cuota: a 60 meses y un 8 % TIN puedes financiar unos 11.300 €, así que con 3.000 € de entrada tu tope está en torno a <b>14.300 €</b>. A 84 meses el tope sube, pero pagarás bastante más en intereses.</p>
<table><tr><th>Ingresos netos/mes</th><th>Al coche (20 %)</th><th>Precio máximo orientativo*</th></tr>
<tr><td>1.500 €</td><td>300 €</td><td>≈ 9.400 €</td></tr><tr><td>2.000 €</td><td>400 €</td><td>≈ 14.300 €</td></tr>
<tr><td>2.500 €</td><td>500 €</td><td>≈ 19.200 €</td></tr><tr><td>3.500 €</td><td>700 €</td><td>≈ 29.100 €</td></tr></table>
<p class="note">* Con los gastos de uso del ejemplo (≈ 170 €/mes), 3.000 € de entrada, 60 meses y 8 % TIN.</p>
<h2>Antes de comprar</h2><ul><li>Compara la <b>TAE</b> y el coste total en la <a href="cuota-financiacion-coche.html">calculadora de financiación</a>: las comisiones cambian mucho el resultado.</li>
<li>Calcula lo que perderá de valor con la <a href="depreciacion-coche.html">calculadora de depreciación</a> y revisa el <a href="coste-anual-coche.html">coste anual completo</a>.</li>
<li>Si es de segunda mano, mira su <a href="historial-coche-matricula.html">historial por matrícula</a> y su <a href="etiqueta-dgt.html">etiqueta DGT</a>. Si lo vas a usar poco, quizá te compense el <a href="renting-vs-compra.html">renting</a>.</li></ul>""",
[("¿Qué porcentaje del sueldo debo gastar en el coche?", "Como referencia, el coste total del coche (cuota más gasolina, seguro, mantenimiento e impuestos) no debería pasar del 15-20 % de tus ingresos netos. Si ya pagas hipoteca o alquiler alto, mejor quedarte cerca del 15 %."),
 ("¿Qué coche me puedo permitir con 1.500 € de sueldo?", "Destinando el 20 % (300 € al mes) y con unos 170 € de gastos de uso, te quedan unos 130 € de cuota: a 60 meses y 8 % TIN son unos 6.400 € financiados. Con 3.000 € de entrada, un coche de unos 9.400 €."),
 ("¿Es mejor alargar el plazo para comprar un coche más caro?", "Alargar el plazo baja la cuota pero dispara los intereses y puedes acabar debiendo más de lo que vale el coche. Si necesitas 84 meses para que la cuota encaje, probablemente el coche es demasiado caro para tu presupuesto.")],
"¿Qué coche me puedo permitir según mi sueldo?",
"""function calc(){const ing=v('in'),pre=ing*v('pc')/100,i=v('ti')/100/12,n=+document.getElementById('pl').value,ent=v('en');
const comb=v('km')*v('co')/100*v('cb'),uso=(comb+v('se')+v('ma')+v('iv'))/12,q=pre-uso;
if(ing<=0){show('r','Escribe tus ingresos netos mensuales.');return;}
let h;if(q<=0){h='Con este presupuesto <b>no queda margen para cuota</b>:<b class="big">'+eur(ent)+'</b>Lo que destinas al coche ('+eur(pre)+' al mes) no cubre ni los gastos de uso ('+eur(uso)+' al mes). Busca un coche que puedas pagar al contado con tu ahorro, sube el porcentaje o reduce kilómetros y seguro.';}
else{const cap=i?q*(1-Math.pow(1+i,-n))/i:q*n,pm=cap+ent,int=q*n-cap;
h='Precio máximo de coche:<b class="big">'+eur(Math.floor(pm/100)*100)+'</b>Presupuesto para el coche: <b>'+eur(pre)+'</b> al mes · Gastos de uso: '+eur(uso)+' al mes (combustible '+eur(comb/12)+')<br>Cuota máxima: <b>'+eur(q)+'</b> durante '+n+' meses → puedes financiar '+eur(cap)+' (pagarás '+eur(int)+' de intereses) + '+eur(ent)+' de entrada.';
const al=[36,48,60,72,84].filter(x=>x!=n).map(m=>m+' meses: '+eur(Math.floor(((i?q*(1-Math.pow(1+i,-m))/i:q*m)+ent)/100)*100)).join(' · ');h+='<br><span class="note">Con otros plazos: '+al+'</span>';}
show('r',h);}
fetch('carb/index.json').then(r=>r.json()).then(j=>{if(!j.medias||!j.medias.g95)return;document.getElementById('cb').value=j.medias.g95.toFixed(3).replace('.',',');document.getElementById('pn').innerHTML='Precio del combustible: media de la gasolina 95 en España según el Ministerio para la Transición Ecológica ('+(j.fecha||'').split(' ')[0]+'). Si tu coche es diésel, cámbialo por el de tu <a href="gasolineras-baratas.html">gasolinera</a>.';calc();}).catch(()=>{});
calc();"""))

# --- Consumo real del coche (método del depósito lleno, varios repostajes) ---
S['tools'].insert(4, ("consumo-real-coche", "Consumo real de tu coche", "Calcula los l/100 km reales con tus repostajes y compáralo con el homologado.", "Consumo real"))
S['aff']["consumo-real-coche"] = amz("lector obd2 bluetooth", "Lectores OBD2 para ver el consumo") + amz("medidor presion neumaticos", "Medidores de presión de neumáticos")
P.append(("consumo-real-coche", "Calcular consumo real de un coche (l/100 km) con tus repostajes | CocheCuentas",
"Calcula el consumo real de tu coche en litros cada 100 km con el método del depósito lleno: uno o varios repostajes, coste por km, km por litro y CO2. Compáralo con el WLTP.",
"""<p class="lead">El ordenador de a bordo suele marcar menos de lo que gastas. Llena el depósito, apunta los kilómetros y en los siguientes repostajes anota los litros que entran hasta llenar: así sale tu consumo real.</p>
<div class="card"><table id="tb"><tr><th>Km del cuentakilómetros</th><th>Litros hasta llenar</th></tr></table>
<p class="note">Primera fila: el llenado de partida (no hace falta poner litros). Cada fila siguiente: kilómetros al volver a llenar y litros que han entrado. Llena siempre hasta que salte el surtidor.</p>
<button type="button" onclick="fila('','')" style="background:#fff;color:inherit;border:1px solid #cfd3df;margin-top:8px">+ Añadir repostaje</button>
<div class="row"><div><label for="cb">Combustible</label><select id="cb" onchange="pz()"><option value="g95">Gasolina</option><option value="gA">Diésel</option></select></div>
<div><label for="p">Precio por litro (€)</label><input id="p" inputmode="decimal" value="1,55"></div>
<div><label for="wl">Consumo homologado WLTP (l/100 km, opcional)</label><input id="wl" inputmode="decimal" value="5,6"></div></div>
<button onclick="calc()">Calcular consumo real</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>Cómo se calcula el consumo real</h2><p>Con el <b>método del depósito lleno</b>: si llenas el depósito, recorres unos kilómetros y vuelves a llenar, los litros que entran la segunda vez son exactamente lo que has gastado en ese recorrido.</p>
<p><b>Fórmula:</b> consumo (l/100 km) = litros repostados ÷ kilómetros recorridos × 100. Con varios repostajes se suman todos los litros (menos los del llenado de partida) y se dividen entre los kilómetros totales: así se corrigen los pequeños errores de cada llenado.</p>
<p><b>Ejemplo:</b> llenas con el cuentakilómetros en 45.200 km. Vuelves a llenar a los 45.780 (entran 36,2 l), a los 46.390 (38,9 l) y a los 46.950 (35,1 l). Has gastado 110,2 litros en 1.750 km: <b>6,30 l/100 km</b>, un 12 % más que los 5,6 homologados. A 1,55 €/l, cada 100 km te cuestan 9,76 €.</p>
<table><tr><th>Consumo real</th><th>Km con 1 litro</th><th>Coste cada 100 km (1,55 €/l)</th><th>Coste con 15.000 km/año</th></tr>
<tr><td>4,5 l/100 km</td><td>22,2 km</td><td>6,98 €</td><td>1.046 €</td></tr><tr><td>6 l/100 km</td><td>16,7 km</td><td>9,30 €</td><td>1.395 €</td></tr>
<tr><td>7,5 l/100 km</td><td>13,3 km</td><td>11,63 €</td><td>1.744 €</td></tr><tr><td>9 l/100 km</td><td>11,1 km</td><td>13,95 €</td><td>2.093 €</td></tr></table>
<h2>Por qué gastas más que el homologado</h2><ul><li>El ciclo <b>WLTP</b> se mide en laboratorio: en la práctica es normal gastar entre un 10 y un 20 % más, y más aún en ciudad o con frío.</li>
<li>En invierno el motor tarda en calentarse y los trayectos cortos disparan el consumo. Las ruedas con poca presión también suben el gasto.</li>
<li>A 120 km/h un coche gasta bastante más que a 100 km/h, porque la resistencia del aire crece con el cuadrado de la velocidad.</li></ul>
<p>Con tu consumo real ya puedes calcular el <a href="coste-viaje-coche.html">coste de un viaje en coche</a>, tu <a href="coste-por-km.html">coste por kilómetro</a> o si te compensa un <a href="electrico-vs-gasolina.html">coche eléctrico</a>. Y para pagar menos por litro, busca las <a href="gasolineras-baratas.html">gasolineras más baratas cerca de ti</a>.</p>""",
[("¿Cómo calculo el consumo real de mi coche?", "Llena el depósito y pon el cuentakilómetros parcial a cero. En el siguiente repostaje, vuelve a llenar y divide los litros que han entrado entre los kilómetros recorridos y multiplica por 100. Por ejemplo, 36 litros en 580 km son 6,2 l/100 km."),
 ("¿Es fiable el consumo que marca el ordenador de a bordo?", "Sirve como referencia, pero suele marcar entre un 3 y un 10 % menos que el consumo real. El método del depósito lleno con varios repostajes es el más exacto que puedes hacer en casa."),
 ("¿Cuánto es normal gastar más que el consumo homologado?", "Con el ciclo WLTP es habitual gastar entre un 10 y un 20 % más en uso real. Si gastas más de un 30 % por encima, revisa la presión de los neumáticos, los filtros y tu forma de conducir.")],
"Calcula el consumo real de tu coche",
"""const tb=document.getElementById('tb');
function fila(k,l){const r=tb.insertRow();r.innerHTML='<td><input inputmode="numeric" aria-label="Kilómetros" value="'+k+'"></td><td><input inputmode="decimal" aria-label="Litros" value="'+l+'"></td>';}
[['45200',''],['45780','36,2'],['46390','38,9'],['46950','35,1']].forEach(x=>fila(x[0],x[1]));
const num=s=>parseFloat(String(s).replace(/\\./g,'').replace(',','.'));
function calc(){const R=[...tb.querySelectorAll('tr')].slice(1).map(r=>{const i=r.querySelectorAll('input');return [num(i[0].value),parseFloat(String(i[1].value).replace(',','.'))];}).filter(x=>x[0]>0);
if(R.length<2){show('r','Añade al menos el llenado de partida y un repostaje.');return;}
let L=0,t='',ok=true;for(let k=1;k<R.length;k++){const d=R[k][0]-R[k-1][0],l=R[k][1];if(!(d>0)||!(l>0)){ok=false;break;}L+=l;t+='<tr><td>'+nf(R[k-1][0],0)+' → '+nf(R[k][0],0)+' km</td><td>'+nf(d,0)+' km</td><td>'+nf(l/d*100,2)+' l/100 km</td></tr>';}
if(!ok){show('r','Revisa los datos: los kilómetros deben ir aumentando y cada repostaje necesita sus litros.');return;}
const km=R[R.length-1][0]-R[0][0],c=L/km*100,p=v('p'),wl=v('wl'),f=document.getElementById('cb').value=='gA'?2.68:2.31;
let h='Consumo real:<b class="big">'+nf(c,2)+' l/100 km</b>'+nf(L,1)+' litros en '+nf(km,0)+' km · '+nf(km/L,1)+' km por litro<br>Coste: <b>'+eur(c*p)+' cada 100 km</b> ('+nf(c*p,2)+' céntimos por km) · CO<sub>2</sub>: unos '+nf(c*f*10,0)+' g/km';
if(wl>0){const dv=(c/wl-1)*100;h+='<br>Frente al homologado ('+nf(wl,1)+' l/100 km): <b>'+(dv>=0?'+':'')+nf(dv,0)+' %</b>'+(dv>30?'. Es bastante más de lo normal: revisa presiones, filtros y conducción.':dv>=0?'. Dentro de lo habitual en uso real.':'. Muy buena conducción.');}
if(R.length>2)h+='<table><tr><th>Tramo</th><th>Km</th><th>Consumo</th></tr>'+t+'</table>';
show('r',h);}
let MED=null;function pz(){const k=document.getElementById('cb').value;if(MED&&MED[k])document.getElementById('p').value=MED[k].toFixed(3).replace('.',',');calc();}
fetch('carb/index.json').then(r=>r.json()).then(j=>{if(j.medias){MED=j.medias;pz();}}).catch(()=>{});
calc();"""))

# --- Distancia de frenado y de detención según velocidad, firme y tiempo de reacción (física: d = v·t + v²/(2·μ·g)) ---
S['tools'].insert(7, ("distancia-frenado", "Distancia de frenado", "Cuántos metros necesitas para parar según la velocidad, la lluvia, la nieve o el hielo.", ""))
S['aff']["distancia-frenado"] = amz("cadenas nieve textiles coche", "Cadenas de nieve textiles") + amz("neumaticos invierno", "Neumáticos de invierno y all season") + amz("medidor profundidad dibujo neumatico", "Medidor de dibujo del neumático")
P.append(("distancia-frenado", "Distancia de frenado: calculadora con lluvia, nieve y hielo | CocheCuentas",
"Calcula cuántos metros necesitas para detener el coche según la velocidad, el tiempo de reacción y el firme (seco, mojado, nieve o hielo), y a qué velocidad chocarías si el obstáculo está más cerca.",
"""<p class="lead">Elige la velocidad y el estado de la carretera. Verás los metros que recorres mientras reaccionas, los que necesitas para frenar y, si pones a qué distancia aparece un obstáculo, si te daría tiempo a parar.</p>
<div class="card"><div class="row"><div><label for="ve">Velocidad (km/h)</label><input id="ve" inputmode="numeric" value="120"></div>
<div><label for="fi">Estado de la carretera</label><select id="fi"><option value="0.8">Asfalto seco</option><option value="0.5">Asfalto mojado</option><option value="0.35">Mojado con neumáticos gastados</option><option value="0.2">Nieve compacta</option><option value="0.1">Hielo</option></select></div>
<div><label for="tr">Tiempo de reacción (segundos)</label><select id="tr"><option value="1">1 s: conductor atento</option><option value="1.5">1,5 s: cansado o de noche</option><option value="2.5">2,5 s: mirando el móvil o con alcohol</option></select></div>
<div><label for="ob">Obstáculo a (metros, opcional)</label><input id="ob" inputmode="numeric" value="80"></div></div>
<button onclick="calc()">Calcular distancia</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>Cómo se calcula la distancia de detención</h2><p>La distancia total para parar tiene dos partes. La <b>distancia de reacción</b> es lo que recorres desde que ves el peligro hasta que pisas el freno: a velocidad constante, así que es la velocidad en m/s por el tiempo de reacción. La <b>distancia de frenado</b> depende del cuadrado de la velocidad y del agarre entre neumático y carretera (coeficiente de rozamiento μ).</p>
<p><b>Fórmula:</b> distancia de detención = v × t + v² ÷ (2 × μ × 9,81), con v en metros por segundo (km/h ÷ 3,6). Usamos μ = 0,8 en seco, 0,5 en mojado, 0,35 en mojado con neumáticos al límite, 0,2 en nieve compacta y 0,1 en hielo, valores típicos de un turismo con ABS. Son estimaciones: un coche cargado, una cuesta abajo o unos frenos en mal estado alargan la distancia.</p>
<div style="overflow-x:auto"><table><tr><th>Velocidad</th><th>Reacción (1 s)</th><th>Seco</th><th>Mojado</th><th>Nieve</th><th>Hielo</th></tr>
<tr><td>30 km/h</td><td>8 m</td><td>13 m</td><td>15 m</td><td>26 m</td><td>44 m</td></tr>
<tr><td>50 km/h</td><td>14 m</td><td>26 m</td><td>34 m</td><td>63 m</td><td>112 m</td></tr>
<tr><td>90 km/h</td><td>25 m</td><td>65 m</td><td>89 m</td><td>184 m</td><td>344 m</td></tr>
<tr><td>100 km/h</td><td>28 m</td><td>77 m</td><td>106 m</td><td>224 m</td><td>421 m</td></tr>
<tr><td>120 km/h</td><td>33 m</td><td>104 m</td><td>147 m</td><td>316 m</td><td>600 m</td></tr></table></div>
<p class="note">Distancia total de detención (reacción + frenado) con 1 segundo de reacción.</p>
<p><b>Ejemplo:</b> un peatón cruza a 35 metros en una calle seca. A 60 km/h paras justo a tiempo (34 m). A 70 km/h necesitas 40 m: llegas a él todavía a unos <b>42 km/h</b>. Diez kilómetros por hora de más convierten un susto en un atropello.</p>
<h2>La regla de la autoescuela: (velocidad ÷ 10)²</h2><p>En muchas autoescuelas se enseña un cálculo mental para la distancia total de detención: quita el cero a la velocidad y elévalo al cuadrado. A 50 km/h, 5² = 25 m; a 100 km/h, 10² = 100 m. Para la distancia de reacción se usa (velocidad ÷ 10) × 3: unos 30 m a 100 km/h. Es una buena aproximación en seco con un conductor atento (a 100 km/h nuestra calculadora da 77 m, y 106 m en mojado), pero se queda corta a velocidades altas y con lluvia, nieve o hielo, donde la frenada crece mucho más.</p>
<h2>Qué distancia dejar con el coche de delante</h2><p>La regla práctica que recomienda la DGT es la de los <b>dos segundos</b>: cuando el coche de delante pase por un punto fijo (una señal, un puente), cuenta «mil uno, mil dos»; si llegas a ese punto antes de terminar, vas demasiado cerca. Con lluvia, niebla o de noche, déjalo al menos en el doble, y con nieve o hielo mucho más. En estas fechas, antes de un viaje largo, revisa la profundidad del dibujo de los neumáticos (mínimo legal 1,6 mm) y lleva cadenas si vas a zonas de montaña.</p>
<p>Calcula también lo que te costaría una <a href="multa-exceso-velocidad.html">multa por exceso de velocidad</a>, tu <a href="calculadora-alcoholemia.html">tasa de alcoholemia estimada</a>, el <a href="coste-viaje-coche.html">coste de tu viaje en coche</a> con el precio de hoy del combustible o si una <a href="equivalencia-neumaticos.html">medida de neumático distinta</a> es compatible con tu coche.</p>""",
[("¿Cuántos metros necesita un coche para frenar a 120 km/h?", "En seco y con un conductor atento, unos 104 metros en total: 33 m mientras reacciona y 71 m frenando. Con la carretera mojada pasa a unos 147 metros, y con nieve a más de 300."),
 ("¿Cómo se calcula la distancia de frenado?", "Distancia de frenado = v² ÷ (2 × μ × 9,81), con la velocidad en m/s y μ el agarre del firme (0,8 en seco, 0,5 en mojado). Como depende del cuadrado de la velocidad, si vas el doble de rápido necesitas cuatro veces más metros para frenar."),
 ("¿Cuánto aumenta la distancia de frenado con lluvia?", "Alrededor de un 60 % solo en la parte de frenado, y más si los neumáticos tienen poco dibujo. Con nieve compacta se multiplica por cuatro y en hielo por ocho respecto al asfalto seco."),
 ("¿Qué es la regla de los dos segundos?", "Una forma sencilla de mantener la distancia de seguridad: entre que el coche de delante pasa por un punto y tú llegas a él deben pasar al menos dos segundos. Con lluvia o mala visibilidad, al menos el doble.")],
"Calculadora de distancia de frenado",
"""const FN={'0.8':'en seco','0.5':'en mojado','0.35':'en mojado con neumáticos gastados','0.2':'sobre nieve','0.1':'sobre hielo'};
function det(kmh,mu,t){const s=kmh/3.6;return [s*t,s*s/(2*mu*9.81)];}
function calc(){const kmh=v('ve'),fs=document.getElementById('fi').value,mu=parseFloat(fs),t=parseFloat(document.getElementById('tr').value),ob=v('ob');
if(kmh<=0){show('r','Escribe la velocidad.');return;}
const [dr,df]=det(kmh,mu,t),dt=dr+df,s=kmh/3.6;
let h='Distancia total para detenerte '+FN[fs]+':<b class="big">'+nf(dt,0)+' metros</b>Reacción: <b>'+nf(dr,0)+' m</b> ('+nf(t,1)+' s sin frenar) · Frenada: <b>'+nf(df,0)+' m</b> · Tardas unos '+nf(t+s/(mu*9.81),1)+' s en parar.';
if(fs!='0.8'){const [a,b]=det(kmh,0.8,t);h+='<br>En seco te bastarían '+nf(a+b,0)+' m: necesitas <b>'+nf(dt-a-b,0)+' m más</b>.';}
if(ob>0){if(ob>=dt)h+='<br>Con un obstáculo a '+nf(ob,0)+' m <b>te da tiempo a parar</b>, con '+nf(ob-dt,0)+' m de margen.';
else{const rest=ob-dr,vi=rest<=0?kmh:Math.sqrt(Math.max(0,s*s-2*mu*9.81*rest))*3.6;let vs=kmh;while(vs>0){const [x,y]=det(vs,mu,t);if(x+y<=ob)break;vs--;}
h+='<br>Con un obstáculo a '+nf(ob,0)+' m <b>no te da tiempo a parar</b>: llegarías a él a unos <b>'+nf(vi,0)+' km/h</b>'+(rest<=0?' (ni siquiera habrías empezado a frenar)':'')+'. Para poder detenerte tendrías que ir a '+(vs>0?nf(vs,0)+' km/h o menos':'muy poca velocidad')+'.';}}
h+='<br>Distancia de seguridad mínima con el coche de delante (regla de los 2 s): <b>'+nf(s*2*(fs=='0.8'?1:2),0)+' m</b>'+(fs=='0.8'?'':' (doblada por el mal estado del firme)')+'.';
const mx=Math.max(dt,ob||0),pc=x=>(x/mx*100).toFixed(1)+'%';
h+='<div aria-hidden="true" style="margin-top:12px;position:relative;height:26px;background:#fff;border-radius:6px;overflow:hidden;font-size:.75rem;color:#fff"><div style="position:absolute;left:0;top:0;bottom:0;width:'+pc(dr)+';background:#f08c00;padding:4px 6px;white-space:nowrap">Reacción</div><div style="position:absolute;left:'+pc(dr)+';top:0;bottom:0;width:'+pc(df)+';background:#c2410c;padding:4px 6px;white-space:nowrap;overflow:hidden">Frenada</div>'+(ob>0?'<div title="Obstáculo" style="position:absolute;left:calc('+pc(ob)+' - 3px);top:0;bottom:0;width:3px;background:#1d2433"></div>':'')+'</div>'+(ob>0?'<span class="note">La raya negra marca dónde está el obstáculo.</span>':'');
let tb='<table style="margin-top:10px;font-size:.9rem"><tr><th>Velocidad</th><th>Para en</th>'+(ob>0?'<th>Con obstáculo a '+nf(ob,0)+' m</th>':'')+'</tr>';
[kmh-20,kmh-10,kmh,kmh+10].filter(x=>x>0).forEach(x=>{const [a,b2]=det(x,mu,t),tt=a+b2;let c='';if(ob>0){if(tt<=ob)c='Paras';else{const r2=ob-a,s2=x/3.6;c='Chocas a '+nf(r2<=0?x:Math.sqrt(Math.max(0,s2*s2-2*mu*9.81*r2))*3.6,0)+' km/h';}}
tb+='<tr'+(x==kmh?' style="font-weight:700"':'')+'><td>'+nf(x,0)+' km/h</td><td>'+nf(tt,0)+' m</td>'+(ob>0?'<td>'+c+'</td>':'')+'</tr>';});
h+=tb+'</table>';
show('r',h);}
document.querySelectorAll('.card input,.card select').forEach(e=>e.addEventListener(e.tagName=='SELECT'||e.type=='checkbox'||e.type=='date'?'change':'input',()=>calc()));
calc();"""))

# --- Calculadora de alcoholemia (fórmula de Widmark) con límites y sanciones de la DGT ---
S['tools'].insert(8, ("calculadora-alcoholemia", "Calculadora de alcoholemia", "Tasa estimada de alcohol en sangre y aire, cuándo bajará y qué multa supone.", ""))
S['aff']["calculadora-alcoholemia"] = amz("alcoholimetro digital", "Alcoholímetros digitales") + ext("https://www.dgt.es/", "Normas y campañas de la DGT")
P.append(("calculadora-alcoholemia", "Calculadora de alcoholemia: tasa de alcohol en aire y sangre | CocheCuentas",
"Estima tu tasa de alcohol en sangre y en aire espirado según lo que has bebido, tu peso y el tiempo pasado, cuánto tardará en bajar y qué multa y puntos supone según la DGT.",
"""<p class="lead">Indica qué has bebido, tu peso y cuánto hace que empezaste. Te damos una estimación de tu tasa de alcohol en sangre y en aire espirado (la que mide el etilómetro de la Guardia Civil) y cuántas horas tardará en bajar.</p>
<div class="card" style="border-left:4px solid #c2410c"><p style="margin:0"><b>Importante:</b> es una estimación matemática. El alcohol afecta muy distinto a cada persona y depende de lo que hayas comido, de tu salud y de la medicación. <b>No la uses para decidir si puedes conducir:</b> si has bebido, no conduzcas. La única tasa segura es 0,0.</p></div>
<div class="card"><div class="row"><div><label for="sx">Sexo</label><select id="sx"><option value="0.68">Hombre</option><option value="0.55">Mujer</option></select></div>
<div><label for="pe">Peso (kg)</label><input id="pe" inputmode="numeric" value="75"></div>
<div><label for="b1">Cañas de cerveza (200 ml, 5 %)</label><input id="b1" type="number" min="0" value="2"></div>
<div><label for="b2">Tercios o latas de cerveza (330 ml, 5 %)</label><input id="b2" type="number" min="0" value="0"></div>
<div><label for="b3">Copas de vino (150 ml, 13 %)</label><input id="b3" type="number" min="0" value="2"></div>
<div><label for="b4">Copas de cava (100 ml, 11,5 %)</label><input id="b4" type="number" min="0" value="0"></div>
<div><label for="b5">Copas o cubatas (60 ml de destilado, 38 %)</label><input id="b5" type="number" min="0" value="0"></div>
<div><label for="b6">Chupitos (30 ml, 40 %)</label><input id="b6" type="number" min="0" value="0"></div>
<div><label for="h">Horas desde la primera copa</label><input id="h" inputmode="decimal" value="2"></div>
<div><label for="cd">Tipo de conductor</label><select id="cd"><option value="g">General</option><option value="n">Novel (menos de 2 años) o profesional</option></select></div></div>
<div class="res" id="r" aria-live="polite"></div></div>
<h2>Cómo se calcula la tasa de alcohol</h2><p>Usamos la <b>fórmula de Widmark</b>, la más empleada en medicina forense: tasa en sangre (g/l) = gramos de alcohol ÷ (peso × r) − 0,15 × horas. El factor r refleja el agua corporal en la que se reparte el alcohol: 0,68 en hombres y 0,55 en mujeres. El hígado elimina de media unos 0,15 g/l por hora, aunque varía entre 0,10 y 0,20. Los gramos de alcohol de una bebida son mililitros × graduación ÷ 100 × 0,8 (la densidad del alcohol).</p>
<p>En España el etilómetro mide el alcohol en <b>aire espirado</b>, en mg/l. La equivalencia legal es dividir la tasa en sangre entre dos: 0,5 g/l en sangre son 0,25 mg/l en aire.</p>
<p><b>Ejemplo:</b> un hombre de 75 kg toma dos cañas (8 g de alcohol cada una) y dos copas de vino (15,6 g cada una): 47,2 g. Su tasa máxima teórica es 47,2 ÷ (75 × 0,68) = 0,93 g/l. Dos horas después, tras eliminar 0,30 g/l, sigue en torno a <b>0,63 g/l en sangre, 0,31 mg/l en aire</b>: por encima del límite general. Necesitaría unas 4 horas más para eliminarlo todo.</p>
<h2>Límites y sanciones en España</h2><table><tr><th>Tasa en aire espirado</th><th>Conductor general</th><th>Novel o profesional</th></tr>
<tr><td>Hasta 0,15 mg/l</td><td>Permitido</td><td>Permitido</td></tr>
<tr><td>0,15 a 0,25 mg/l</td><td>Permitido</td><td>500 € y 4 puntos</td></tr>
<tr><td>0,25 a 0,30 mg/l</td><td>500 € y 4 puntos</td><td>500 € y 4 puntos</td></tr>
<tr><td>0,30 a 0,50 mg/l</td><td>500 € y 4 puntos</td><td>1.000 € y 6 puntos</td></tr>
<tr><td>0,50 a 0,60 mg/l</td><td>1.000 € y 6 puntos</td><td>1.000 € y 6 puntos</td></tr>
<tr><td>Más de 0,60 mg/l</td><td colspan="2">Delito (art. 379 del Código Penal): prisión de 3 a 6 meses o multa o trabajos para la comunidad, y retirada del carné de 1 a 4 años</td></tr></table>
<p class="note">La multa es de 1.000 € también si ya te sancionaron por alcohol en el año anterior. Negarse a la prueba es delito. En septiembre de 2026 el Congreso admitió a trámite una ley para bajar el límite general a 0,2 g/l en sangre (0,1 mg/l en aire); cuando se apruebe actualizaremos esta calculadora.</p>
<h2>Mitos que no bajan la tasa</h2><p>Ni el café, ni una ducha fría, ni los caramelos de menta, ni hacer ejercicio aceleran la eliminación del alcohol: solo el tiempo. Comer antes de beber retrasa la absorción y reduce algo el pico, pero no evita que el alcohol llegue a la sangre. En las comidas y cenas de Navidad, lo más sencillo es elegir quién conduce o volver en taxi o transporte público.</p>
<p>Consulta también qué supone una <a href="multa-exceso-velocidad.html">multa por exceso de velocidad</a>, la <a href="distancia-frenado.html">distancia de frenado</a> según tu velocidad (con alcohol, el tiempo de reacción se dispara) o el <a href="coste-viaje-coche.html">coste de tu viaje de Navidad en coche</a>.</p>""",
[("¿Cuál es la tasa de alcohol permitida para conducir?", "Para conductores en general, 0,5 g/l en sangre o 0,25 mg/l en aire espirado. Para noveles (menos de dos años de carné) y profesionales, 0,3 g/l en sangre o 0,15 mg/l en aire."),
 ("¿Cuánto tarda en bajar el alcohol?", "El hígado elimina de media 0,15 g/l por hora (0,075 mg/l en aire). Una tasa de 0,6 g/l tarda unas 4 horas en desaparecer. Ni el café ni dormir un rato lo aceleran."),
 ("¿Cuánto alcohol tiene una caña?", "Una caña de 200 ml de cerveza al 5 % tiene unos 8 gramos de alcohol, casi una unidad de bebida estándar (10 g). Una copa de vino tiene unos 15 g y un cubata, en torno a 18 g."),
 ("¿Qué multa hay por dar positivo en alcoholemia?", "Entre 0,25 y 0,50 mg/l en aire, 500 € y 4 puntos; más de 0,50 mg/l, 1.000 € y 6 puntos. Por encima de 0,60 mg/l es delito, con retirada del carné de 1 a 4 años.")],
"Calculadora de alcoholemia",
"""const BB=[[200,5],[330,5],[150,13],[100,11.5],[60,38],[30,40]];
function sanc(a,nov){if(a>0.6)return '<b>Delito</b>: prisión de 3 a 6 meses o multa o trabajos para la comunidad, y retirada del carné de 1 a 4 años';
if(a>0.5)return '<b>1.000 € y 6 puntos</b>';if(nov){if(a>0.3)return '<b>1.000 € y 6 puntos</b>';if(a>0.15)return '<b>500 € y 4 puntos</b>';}else if(a>0.25)return '<b>500 € y 4 puntos</b>';return '';}
const hm=x=>{const m=Math.round(x*60);return m<60?m+' min':Math.floor(m/60)+' h'+(m%60?' '+(m%60)+' min':'');};
function calc(){const r=parseFloat(document.getElementById('sx').value),p=v('pe'),t=Math.max(0,v('h')),nov=document.getElementById('cd').value=='n';
let g=0;BB.forEach((b,i)=>{g+=Math.max(0,v('b'+(i+1)))*b[0]*b[1]/100*0.8;});
if(p<30||p>250){show('r','Escribe tu peso en kilos.');return;}if(g<=0){show('r','Indica lo que has bebido.');return;}
const c0=g/(p*r),c=Math.max(0,c0-0.15*t),a=c/2,lim=nov?0.3:0.5;
const tl=Math.max(0,(c0-lim)/0.15-t),t0=Math.max(0,c0/0.15-t),s=sanc(a,nov);
let h='Tasa estimada ahora:<b class="big">'+nf(a,2)+' mg/l en aire</b>'+nf(c,2)+' g/l en sangre · Has tomado '+nf(g,0)+' g de alcohol ('+nf(g/10,1)+' unidades de bebida estándar) · Pico teórico: '+nf(c0,2)+' g/l';
if(c<=0)h+='<br>Según la fórmula, ya habrías eliminado el alcohol. Aun así, cada organismo es distinto.';
else{h+='<br>Límite para ti: '+nf(lim/2,2)+' mg/l en aire. '+(c>lim?'Estarías <b>por encima del límite</b>: '+s+'.':'Estarías por debajo del límite legal, pero el alcohol ya afecta a tus reflejos.');
const rg=(x,y)=>hm(Math.max(0,x/0.2-t))+' y '+hm(Math.max(0,x/0.1-t));
if(c>lim)h+='<br>Para bajar del límite necesitarías, según cada persona, entre <b>'+rg(c0-lim)+'</b> más (media: '+hm(tl)+').';h+='<br>Para eliminarlo del todo: entre <b>'+rg(c0)+'</b> más.';}
let tb='<table style="margin-top:10px;font-size:.9rem"><tr><th>Dentro de</th><th>Sangre</th><th>Aire</th></tr>';[0,1,2,3,4,6].forEach(x=>{const cx=Math.max(0,c0-0.15*(t+x));tb+='<tr><td>'+(x?x+' h':'Ahora')+'</td><td>'+nf(cx,2)+' g/l</td><td>'+(cx/2>lim/2?'<b>'+nf(cx/2,2)+' mg/l</b>':nf(cx/2,2)+' mg/l')+'</td></tr>';});
h+=tb+'</table><span class="note">Estimación orientativa con eliminación media de 0,15 g/l por hora. Si has bebido, no conduzcas.</span>';
show('r',h);}
document.querySelectorAll('.card input,.card select').forEach(e=>e.addEventListener(e.tagName=='SELECT'?'change':'input',()=>calc()));
calc();"""))

# --- Cuándo pasar la ITV: calendario de inspecciones según RD 920/2017 ---
S['tools'].insert(2, ("cuando-pasar-itv", "¿Cuándo me toca pasar la ITV?", "Fecha de tu próxima ITV y las siguientes, para coche, moto o ciclomotor, y desde cuándo puedes adelantarla.", "ITV"))
S['aff']["cuando-pasar-itv"] = amz("kit emergencia coche triangulos v16", "Luz V16 y kit de emergencia") + amz("lampara h7 coche", "Lámparas para faros") + amz("escobillas limpiaparabrisas", "Escobillas limpiaparabrisas")
P.append(("cuando-pasar-itv", "Cuándo pasar la ITV: calcula la fecha de tu próxima ITV | CocheCuentas",
"Cuándo toca pasar la ITV de tu coche, moto o ciclomotor según la fecha de matriculación: próxima inspección, desde qué día puedes adelantarla y calendario de las siguientes.",
"""<p class="lead">Elige el tipo de vehículo y la fecha de primera matriculación (viene en el permiso de circulación). Te mostramos cuándo te toca la ITV, desde qué día puedes pasarla sin perder días y las fechas de las siguientes.</p>
<div class="card"><div class="row"><div><label for="t">Tipo de vehículo</label><select id="t"><option value="c">Turismo (coche particular)</option><option value="m">Moto o cuatriciclo (quad)</option><option value="k">Ciclomotor</option></select></div>
<div><label for="a">Fecha de primera matriculación</label><input id="a" type="date" value="2018-03-15"></div>
<div><label for="u">Caducidad de tu ITV actual (opcional)</label><input id="u" type="date"></div>
<div><label for="h">Calcular a fecha de</label><input id="h" type="date" data-today></div></div>
<p class="note">Si alguna vez pasaste la ITV con retraso, las fechas se desplazan: pon la caducidad que aparece en tu tarjeta ITV o en la pegatina del parabrisas y calculamos a partir de ella.</p>
<div class="res" id="r" aria-live="polite"></div></div>
<h2>Cada cuánto se pasa la ITV</h2><table><tr><th>Vehículo</th><th>Primera ITV</th><th>Después</th></tr>
<tr><td>Turismo</td><td>A los 4 años</td><td>Cada 2 años hasta los 10; desde entonces, cada año</td></tr>
<tr><td>Moto y cuatriciclo</td><td>A los 4 años</td><td>Cada 2 años</td></tr>
<tr><td>Ciclomotor</td><td>A los 3 años</td><td>Cada 2 años</td></tr></table>
<p>Los años se cuentan desde la fecha de primera matriculación, según el Real Decreto 920/2017 (resumen oficial en <a href="https://administracion.gob.es/pag_Home/Tu-espacio-europeo/derechos-obligaciones/ciudadanos/vehiculos/itv.html" rel="noopener" target="_blank">administracion.gob.es</a>). Furgonetas, autocaravanas, remolques, taxis y vehículos de alquiler tienen otras frecuencias: consulta tu estación ITV.</p>
<p><b>Ejemplo:</b> un coche matriculado el 15 de marzo de 2018 pasó su primera ITV en 2022 y la siguiente en 2024. Le toca el 15 de marzo de 2026 y el 15 de marzo de 2028, que es su décimo aniversario. A partir de ahí, la pasará cada año: 2029, 2030, 2031…</p>
<h2>Puedes adelantarla 30 días sin perder nada</h2><p>Si pasas la inspección en los 30 días naturales anteriores a la fecha de caducidad, la siguiente se calcula desde la fecha de caducidad, no desde el día que fuiste. Así no pierdes ni un día de validez. Si la pasas tarde, en cambio, el plazo nuevo empieza a contar desde el día de la inspección.</p>
<h2>Qué pasa si circulas con la ITV caducada</h2><ul><li><b>Multa de 200 €</b> si te paran con la ITV caducada; puede ser de 500 € si el resultado de la última inspección fue negativo.</li><li>Si la ITV sale <b>desfavorable</b>, tienes dos meses para reparar y volver; con resultado <b>negativo</b>, el coche solo puede ir al taller o a la estación.</li><li>La ITV caducada no anula el seguro obligatorio, pero un accidente puede complicar la reclamación si el fallo influyó.</li></ul>
<p>Antes de ir, revisa luces, neumáticos (mínimo 1,6 mm de dibujo), limpiaparabrisas, frenos y testigos del cuadro. Lleva el permiso de circulación y la tarjeta ITV. ¿Vas a comprar un coche usado? Mira su <a href="historial-coche-matricula.html">historial por matrícula</a> y su <a href="etiqueta-dgt.html">etiqueta DGT</a>.</p>""",
[("¿Cuándo hay que pasar la primera ITV?", "Un coche particular, a los 4 años de su primera matriculación; las motos y quads, también a los 4 años; los ciclomotores, a los 3 años."),
 ("¿Cada cuánto se pasa la ITV un coche de más de 10 años?", "Cada año. Entre los 4 y los 10 años de antigüedad se pasa cada dos años, y a partir del décimo aniversario de la matriculación, anualmente."),
 ("¿Puedo pasar la ITV antes de que caduque?", "Sí. Si la pasas en los 30 días naturales anteriores a la caducidad, la fecha de la siguiente se mantiene como si la hubieras pasado el último día. Si la adelantas más, la siguiente se cuenta desde el día en que la pases."),
 ("¿Qué multa hay por llevar la ITV caducada?", "200 € por circular con la ITV caducada. Si la última inspección tuvo resultado negativo, la sanción puede llegar a 500 €. No se pierden puntos.")],
"¿Cuándo me toca pasar la ITV?",
"""const pd=id=>{const s=document.getElementById(id).value;if(!s)return null;const [y,m,d]=s.split('-').map(Number);return new Date(y,m-1,d);};
const fmt=d=>d.toLocaleDateString('es-ES',{weekday:'long',day:'numeric',month:'long',year:'numeric'}),fc=d=>d.toLocaleDateString('es-ES',{day:'numeric',month:'short',year:'numeric'});
const iso=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');document.querySelectorAll('input[type=date][data-today]').forEach(e=>e.value=iso(new Date()));
const dd=(a,b)=>Math.round((Date.UTC(b.getFullYear(),b.getMonth(),b.getDate())-Date.UTC(a.getFullYear(),a.getMonth(),a.getDate()))/864e5);
const addY=(d,n)=>{const x=new Date(d.getFullYear()+n,d.getMonth(),d.getDate());if(x.getDate()!=d.getDate())x.setDate(0);return x;};
function sched(t,m,n){const r=[];if(t=='c'){for(const y of [4,6,8,10])r.push([addY(m,y),y]);for(let y=11;r.length<n+40;y++)r.push([addY(m,y),y]);}else{const f=t=='k'?3:4;for(let y=f;r.length<n+40;y+=2)r.push([addY(m,y),y]);}return r;}
function step(t,m,d){const y=d.getFullYear()-m.getFullYear();return t=='c'&&y>=10?1:2;}
function calc(){const t=document.getElementById('t').value,m=pd('a'),h=pd('h')||new Date(),u=pd('u');if(!m){show('r','Escribe la fecha de primera matriculación.');return;}if(m>h){show('r','La fecha de matriculación tiene que ser anterior a hoy.');return;}
let L;if(u){L=[[u,u.getFullYear()-m.getFullYear()]];for(let i=0;i<8;i++){const p=L[L.length-1][0],s=step(t,m,p);const x=addY(p,s);L.push([x,x.getFullYear()-m.getFullYear()]);}}else L=sched(t,m,8);
const nx=L.find(x=>dd(h,x[0])>=0)||L[L.length-1],pv=L.filter(x=>dd(h,x[0])<0),last=pv[pv.length-1],f=dd(h,nx[0]),ini=new Date(nx[0]);ini.setDate(ini.getDate()-30);
const ant=new Date(h.getFullYear()-(h<new Date(h.getFullYear(),m.getMonth(),m.getDate())?1:0),m.getMonth(),m.getDate()),age=ant.getFullYear()-m.getFullYear();
let r='';if(u&&dd(h,u)<0){show('r','<b>Tu ITV caducó el '+fmt(u)+'.</b><br>Circular así puede costarte una multa de 200 €. Pide cita cuanto antes: como la pasarás tarde, la siguiente se contará desde el día de la inspección.');return;}
r+='Tu próxima ITV:<b class="big">'+fmt(nx[0])+'</b>';
r+=(f==0?'<b>Caduca hoy.</b> ':'Faltan <b>'+f+' días</b>. ')+'Puedes pasarla desde el <b>'+fc(ini)+'</b> sin perder días de validez.';
if(!u&&last&&dd(last[0],h)<=60&&dd(last[0],h)>0)r+='<br><b>Atención:</b> según la matriculación, te tocaba el '+fc(last[0])+'. Si no la has pasado, tu ITV está caducada y te pueden multar con 200 €: pide cita cuanto antes.';
r+='<br>Antigüedad: '+age+' años. ';const tt=t=='c'?'turismo':t=='m'?'moto o cuatriciclo':'ciclomotor';
if(t=='c')r+=age<4?'Hasta los 4 años un turismo no pasa la ITV.':age<10?'De los 4 a los 10 años, un turismo la pasa cada 2 años.':'Con más de 10 años, un turismo la pasa cada año.';else r+='Como '+tt+', la pasa cada 2 años'+(t=='k'?' desde los 3 años.':' desde los 4 años.');
const nxt=L.filter(x=>dd(h,x[0])>=0).slice(0,6);
r+='<table style="margin-top:12px;font-size:.92rem"><tr><th>ITV</th><th>Fecha límite</th><th>Desde</th></tr>'+nxt.map(x=>{const s=new Date(x[0]);s.setDate(s.getDate()-30);return '<tr><td>'+(x[1]>0?'A los '+x[1]+' años':'Actual')+'</td><td><b>'+fc(x[0])+'</b></td><td>'+fc(s)+'</td></tr>';}).join('')+'</table>';
show('r',r);}
document.querySelectorAll('.card input,.card select').forEach(e=>e.addEventListener(e.tagName=='SELECT'?'change':'input',()=>calc()));
calc();"""))

# --- Cuánto cuesta transferir un coche: ITP con el valor fiscal de Hacienda + tasa DGT ---
S['tools'].insert(3, ("transferencia-coche", "¿Cuánto cuesta transferir un coche?", "ITP con el valor fiscal de Hacienda, tasa de la DGT y total del cambio de nombre de un coche usado.", "Transferencia"))
S['aff']["transferencia-coche"] = SEG + ext(INFORME_URL, "Informe del historial antes de comprar") + amz("portadocumentos coche", "Portadocumentos para el coche")
P.append(("transferencia-coche", "Cuánto cuesta transferir un coche: calculadora de ITP y tasa DGT | CocheCuentas",
"Calcula cuánto cuesta el cambio de nombre de un coche de segunda mano: ITP sobre el valor fiscal de Hacienda o el precio de compra, tasa de la DGT de 55,70 € y gestoría. Con ejemplo y tabla por antigüedad.",
"""<p class="lead">Si compras un coche usado a un particular, el cambio de titularidad tiene dos gastos fijos: el <b>impuesto de transmisiones (ITP)</b> que pagas a tu comunidad y la <b>tasa de la DGT</b>. Mete el precio y la antigüedad del coche y calculamos cuánto pagarás en total.</p>
<div class="card"><div class="row"><div><label for="ve">¿A quién se lo compras?</label><select id="ve"><option value="p">A un particular</option><option value="e">A un concesionario o compraventa (con factura)</option></select></div>
<div><label for="tv">Tipo de vehículo</label><select id="tv"><option value="55.70">Coche, furgoneta o moto (tasa 55,70 €)</option><option value="27.85">Ciclomotor (tasa 27,85 €)</option></select></div>
<div><label for="pc">Precio de compra (€)</label><input id="pc" inputmode="decimal" value="8000"></div>
<div><label for="pn">Valor de tablas de Hacienda del modelo nuevo (€)</label><input id="pn" inputmode="decimal" value="22000"></div>
<div><label for="fm">Fecha de primera matriculación</label><input id="fm" type="date" value="2020-03-15"></div>
<div><label for="it">Tipo de ITP de tu comunidad (%)</label><input id="it" inputmode="decimal" value="4"></div>
<div><label for="ge">Gestoría (€, opcional)</label><input id="ge" inputmode="decimal" value="0"></div></div>
<button onclick="calc()">Calcular transferencia</button><div class="res" id="r" aria-live="polite"></div></div>
<p class="note">El valor de tablas es el «precio medio de venta» del modelo nuevo que publica Hacienda cada año en la Orden de precios medios (BOE). Lo encuentras en el programa de valoración de vehículos de la agencia tributaria de tu comunidad o en el propio modelo 620/621. La fecha de primera matriculación está en el permiso de circulación.</p>
<h2>Cómo se calcula el ITP de un coche usado</h2><p>Hacienda no se fía solo del precio que pones en el contrato. Calcula un <b>valor fiscal</b>: el precio medio del modelo nuevo × el porcentaje de su antigüedad. El impuesto se paga sobre la cantidad <b>mayor</b> entre ese valor y el precio de compra: <b>ITP = máx.(precio de compra, valor fiscal) × tipo de tu comunidad</b>. Si declaras un precio por debajo del valor de tablas, lo normal es que te llegue después una liquidación complementaria por la diferencia.</p>
<table><tr><th>Antigüedad</th><th>% del valor nuevo</th><th>Valor fiscal (modelo de 20.000 €)</th><th>ITP al 4 %</th></tr>
<tr><td>Hasta 1 año</td><td>100 %</td><td>20.000 €</td><td>800 €</td></tr>
<tr><td>Más de 1 y hasta 2</td><td>84 %</td><td>16.800 €</td><td>672 €</td></tr>
<tr><td>Más de 4 y hasta 5</td><td>47 %</td><td>9.400 €</td><td>376 €</td></tr>
<tr><td>Más de 7 y hasta 8</td><td>28 %</td><td>5.600 €</td><td>224 €</td></tr>
<tr><td>Más de 10 y hasta 11</td><td>17 %</td><td>3.400 €</td><td>136 €</td></tr>
<tr><td>Más de 12 años</td><td>10 %</td><td>2.000 €</td><td>80 €</td></tr></table>
<p class="note">Porcentajes de la tabla de antigüedad de la Orden de precios medios de venta de Hacienda: 100, 84, 67, 56, 47, 39, 34, 28, 24, 19, 17, 13 y 10 % a partir de 12 años.</p>
<p><b>Ejemplo:</b> compras por 8.000 € un compacto matriculado en marzo de 2020 cuyo modelo nuevo vale 22.000 € en las tablas. Con algo más de 6 años, Hacienda lo valora al 34 %: 7.480 €. Como pagaste más, el ITP se calcula sobre los 8.000 €: al 4 % son 320 €. Sumando la tasa de la DGT (55,70 €), el cambio de nombre te cuesta <b>375,70 €</b>, más la gestoría si no lo haces tú.</p>
<h2>¿Qué tipo de ITP aplica mi comunidad?</h2><p>El tipo general de la ley estatal para vehículos es el 4 %, y es el que ponemos por defecto, pero el ITP está cedido a las comunidades autónomas: varias aplican tipos distintos, y algunas tienen cuotas fijas o rebajas para coches antiguos o de poca cilindrada. Comprueba el tipo en la web de la agencia tributaria de la comunidad donde vives (es la del comprador, no la del vendedor) y escríbelo en la casilla.</p>
<h2>Pasos para hacer la transferencia</h2><ul><li><b>Contrato de compraventa</b> firmado por los dos, con fecha, precio, matrícula y bastidor.</li><li><b>Pago del ITP</b> con el modelo 620 o 621 de tu comunidad en el plazo de un mes desde la compra.</li><li><b>Tasa de la DGT</b> (55,70 € para turismos y motos; 27,85 € para ciclomotores) y solicitud de cambio de titularidad en la sede de la DGT, en una jefatura o con un gestor.</li><li>El vendedor debe <b>notificar la venta</b> a la DGT para que las multas y el impuesto de circulación dejen de llegarle.</li></ul>
<p>¿Necesitas el contrato? Rellena gratis el <a href="contrato-compraventa-coche.html">contrato de compraventa de coche</a> paso a paso, o el de <a href="contrato-senal-coche.html">señal o reserva</a> si aún no pagas todo. Antes de pagar, revisa el <a href="historial-coche-matricula.html">historial del coche por matrícula</a> y cuándo le toca la <a href="cuando-pasar-itv.html">próxima ITV</a>. Si vas a financiarlo, calcula la <a href="cuota-financiacion-coche.html">cuota del préstamo</a>, y mira cuánto <a href="depreciacion-coche.html">valdrá dentro de unos años</a>.</p>""",
[("¿Cuánto cuesta cambiar de nombre un coche de segunda mano?", "La tasa de la DGT (55,70 € en coches y motos) más el ITP, que en la mayoría de los casos es un porcentaje (el 4 % por defecto en la ley estatal) del precio de compra o del valor fiscal de Hacienda, el que sea mayor. En un coche de unos 8.000 € suele salir entre 350 y 400 € en total, más la gestoría si la usas."),
 ("¿Quién paga la transferencia del coche, el comprador o el vendedor?", "Salvo pacto en contrario, el ITP lo paga el comprador, que es quien adquiere el coche. La tasa de la DGT también la suele pagar el comprador, aunque se puede acordar otra cosa en el contrato."),
 ("¿Si compro en un concesionario pago ITP?", "No. Si el vendedor es un profesional que te da factura, la venta lleva IVA (ya incluido en el precio) y no pagas ITP. Solo pagas la tasa de la DGT, que muchas veces el concesionario incluye en el precio."),
 ("¿Qué pasa si pongo en el contrato un precio más bajo?", "El ITP se calcula sobre el mayor entre el precio declarado y el valor de tablas de Hacienda. Si declaras menos que ese valor, la comunidad puede reclamarte la diferencia con intereses.")],
"¿Cuánto cuesta transferir un coche?",
"""const DEP=[100,84,67,56,47,39,34,28,24,19,17,13,10];
function calc(){const e=document.getElementById('ve').value=='e',ta=parseFloat(document.getElementById('tv').value),pc=v('pc'),pn=v('pn'),it=v('it'),ge=v('ge');
const s=document.getElementById('fm').value;let a=0;if(s){const [y,m,d]=s.split('-').map(Number);a=(Date.now()-new Date(y,m-1,d))/31557600000;}if(a<0)a=0;
const i=a<=1?0:Math.min(12,Math.ceil(a)-1),p=DEP[i],vf=pn*p/100,base=Math.max(pc,vf),itp=e?0:base*it/100,tot=itp+ta+ge;
let h='Coste total de la transferencia:<b class="big">'+eur(tot)+'</b>';
if(e)h+='Compra a un profesional: <b>sin ITP</b> (la venta lleva IVA en la factura) · Tasa DGT: '+eur(ta)+(ge>0?' · Gestoría: '+eur(ge):'');
else{h+='ITP: <b>'+eur(itp)+'</b> · Tasa DGT: '+eur(ta)+(ge>0?' · Gestoría: '+eur(ge):'');
h+='<br>Antigüedad: '+nf(a,1)+' años → Hacienda lo valora al <b>'+p+' %</b> del modelo nuevo: valor fiscal '+eur(vf)+'.';
if(pn<=0)h+='<br>Sin valor de tablas, calculamos sobre el precio de compra.';
else if(pc<vf)h+='<br>Tu precio ('+eur(pc)+') es menor que el valor fiscal: el ITP se calcula sobre <b>'+eur(vf)+'</b>. Si lo declaras por el precio, podrían reclamarte '+eur((vf-pc)*it/100)+' más.';
else h+='<br>El precio de compra es mayor que el valor fiscal: el ITP se calcula sobre el precio, <b>'+eur(pc)+'</b>.';}
show('r',h);}
document.querySelectorAll('.card input,.card select').forEach(x=>x.addEventListener(x.tagName=='SELECT'?'change':'input',()=>calc()));
calc();"""))

# --- Portada: accesos a lo más buscado en temporada (Navidad e invierno) ---
S['home_intro'] += '<nav class="share" aria-label="Lo más buscado estos días"><span>Lo más buscado estos días:</span><a href="gasolineras-baratas.html">Gasolineras baratas</a><a href="coste-viaje-coche.html">Gasolina del viaje</a><a href="calculadora-alcoholemia.html">Alcoholemia</a><a href="distancia-frenado.html">Frenado con hielo</a><a href="etiqueta-dgt.html">Etiqueta DGT</a></nav>'

# --- Radar de tramo: velocidad media, multa y tiempo mínimo para no ser multado ---
S['tools'].insert(7, ("radar-de-tramo", "Calculadora de radar de tramo", "Tu velocidad media entre dos arcos, si te multan y el tiempo mínimo para pasar el tramo sin sanción.", "Radar de tramo"))
S['aff']["radar-de-tramo"] = amz("navegador gps coche avisador radares", "Navegadores GPS con aviso de radares") + amz("soporte movil coche", "Soportes de móvil para el coche")
P.append(("radar-de-tramo", "Radar de tramo: calculadora de velocidad media y multa | CocheCuentas",
"Calcula tu velocidad media en un radar de tramo con los km y el tiempo entre arcos, con el margen del radar descontado: multa, puntos y tiempo mínimo sin sanción.",
"""<p class="lead">Un radar de tramo no mide la velocidad en un punto: mide cuánto tardas entre dos arcos y calcula tu <b>velocidad media</b>. Pon la longitud del tramo y el tiempo que tardaste y sabrás si te multarían, cuánto y en cuántos minutos tienes que recorrerlo para ir tranquilo.</p>
<div class="card"><div class="row"><div><label for="km">Longitud del tramo (km)</label><input id="km" inputmode="decimal" value="10"></div>
<div><label for="l">Límite del tramo (km/h)</label><select id="l"><option>50</option><option>60</option><option>70</option><option>80</option><option>90</option><option>100</option><option>110</option><option selected>120</option></select></div>
<div><label for="mi">Tiempo: minutos</label><input id="mi" inputmode="numeric" value="4"></div>
<div><label for="se">Tiempo: segundos</label><input id="se" inputmode="numeric" value="30"></div></div>
<button onclick="calc()">Calcular velocidad media</button><div class="res" id="r" aria-live="polite"></div></div>
<p class="note">La longitud de cada tramo suele aparecer en la señal que lo anuncia y en el listado de radares de la DGT. Si no sabes el tiempo exacto, la calculadora te dice el mínimo para no pasar del límite.</p>
<h2>Cómo calcula la multa un radar de tramo</h2><p>Velocidad media = distancia ÷ tiempo. Si recorres 10 km en 4 minutos y 30 segundos (0,075 horas), tu media es de 133,3 km/h. Al ser un cinemómetro fijo, se descuenta el <b>margen de error legal de 5 km/h hasta 100 km/h y del 5 % por encima</b> (Orden ICT/155/2020): 133,3 − 6,7 = 126,6, que se redondea a la baja, <b>126 km/h</b>. En una vía de 120 son 6 km/h de exceso: <b>100 € sin pérdida de puntos</b> (50 € con pronto pago).</p>
<table><tr><th>Tramo de 10 km a 120 km/h</th><th>Velocidad media</th><th>Resultado</th></tr>
<tr><td>5 min 0 s</td><td>120 km/h</td><td>Sin multa</td></tr>
<tr><td>4 min 45 s</td><td>126,3 km/h</td><td>Sin multa (120 km/h corregidos)</td></tr>
<tr><td>4 min 40 s</td><td>128,6 km/h</td><td>122 km/h corregidos: 100 €</td></tr>
<tr><td>4 min 0 s</td><td>150 km/h</td><td>142 km/h corregidos: 100 €</td></tr>
<tr><td>3 min 30 s</td><td>171,4 km/h</td><td>162 km/h corregidos: 300 € y 2 puntos</td></tr></table>
<h2>Lo que conviene saber</h2><ul><li><b>Frenar justo antes del arco no sirve:</b> cuenta la media de todo el tramo, y en muchos tramos el arco también lleva un radar de punto que mide la velocidad instantánea.</li><li><b>Parar dentro del tramo baja la media</b>, pero lo que importa es no superar el límite en ningún punto.</li><li>La multa sigue la misma tabla que cualquier radar: grave a partir de 1 km/h de exceso corregido y pérdida de puntos desde 31 km/h por encima en vías de 60 o más.</li></ul>
<p>Si ya tienes la notificación con la velocidad de un radar de punto, usa la <a href="multa-exceso-velocidad.html">calculadora de multas por exceso de velocidad</a>. ¿Te vas de viaje estas fiestas? Calcula la <a href="coste-viaje-coche.html">gasolina del viaje</a>, busca las <a href="gasolineras-baratas.html">gasolineras más baratas</a> y revisa la <a href="distancia-frenado.html">distancia de frenado con lluvia o hielo</a>.</p>""",
[("¿Cómo se calcula la velocidad en un radar de tramo?", "Se divide la distancia entre los dos arcos por el tiempo que tardas en recorrerla. Por ejemplo, 10 km en 5 minutos son 120 km/h de media. Después se descuenta el margen del radar (5 km/h hasta 100 km/h y 5 % por encima) y se redondea a la baja."),
 ("¿Cuál es el margen de un radar de tramo?", "El mismo que un radar fijo: 5 km/h si la velocidad medida es de hasta 100 km/h y un 5 % si es mayor. En un tramo de 120, la multa empieza a partir de unos 127,4 km/h de media."),
 ("¿Cuánto tiempo hay que tardar en un tramo de 10 km a 120?", "Al menos 5 minutos para ir exactamente a 120 km/h de media. Con el margen del radar no habría multa hasta bajar de unos 4 min 43 s, pero lo seguro es no superar el límite en ningún momento."),
 ("¿Me pueden multar dos veces en el mismo tramo?", "Por la misma infracción de velocidad media, no: el tramo genera una sola denuncia. Pero si el arco tiene además un radar de punto y lo superas allí, es una medición distinta.")],
"Calculadora de radar de tramo",
"""function calc(){const km=v('km'),L=+document.getElementById('l').value,t=(v('mi')*60+v('se'))/3600;
if(km<=0){show('r','Escribe la longitud del tramo en km.');return;}
const tm=km/L*3600,tmin=Math.floor(tm/60)+' min '+Math.round(tm%60)+' s';
if(t<=0){show('r','Para ir a '+L+' km/h de media necesitas al menos <b>'+tmin+'</b> en este tramo.');return;}
const vm=km/t,mg=vm>100?vm*0.05:5,vc=Math.floor(vm-mg+1e-9),ex=vc-L;
const lim=L<=50?[20,30,40,50]:[30,50,60,70],del=L<=50?60:80;
let mu=0,pt=0,g='';if(ex>0){if(ex<=lim[0]){mu=100;}else if(ex<=lim[1]){mu=300;pt=2;}else if(ex<=lim[2]){mu=400;pt=4;}else if(ex<=lim[3]){mu=500;pt=6;}else{mu=600;pt=6;g='muy grave';}}
let h='Tu velocidad media:<b class="big">'+nf(vm,1)+' km/h</b>Con el margen del radar ('+(vm>100?'5 %':'5 km/h')+'): <b>'+vc+' km/h</b> corregidos en una vía de '+L+'.';
if(ex<=0)h+='<br><b>Sin multa.</b>';
else{h+='<br>Exceso de '+ex+' km/h: multa <b>'+mu+' €</b> ('+(mu/2)+' € con pronto pago)'+(pt?' y <b>'+pt+' puntos</b>':', sin perder puntos')+(g?' · infracción muy grave':'')+'.';if(ex>del)h+='<br><b>Atención:</b> superar el límite en más de '+del+' km/h es delito.';}
h+='<br>Tiempo mínimo para ir a '+L+' km/h de media: <b>'+tmin+'</b>.';show('r',h);}
document.querySelectorAll('.card input,.card select').forEach(x=>x.addEventListener(x.tagName=='SELECT'?'change':'input',()=>calc()));
calc();"""))

# =====================================================================
# --- Sección CONTRATOS: compraventa de coche (3 tipos) y señal/reserva, rellenables paso a paso ---
# =====================================================================
CSS_DOC = """<style>.st{border:0;padding:0;margin:0;min-width:0;display:none}.st.on{display:block}.st legend{font-weight:800;font-size:1.1rem;padding:0;margin-bottom:4px}
.pasos{display:flex;gap:4px;margin:0 0 14px}.pasos span{flex:1;height:6px;border-radius:3px;background:#e5e7ef}.pasos span.ok{background:#c2410c}
.navb{display:flex;gap:10px}.navb button{flex:1}.navb .sec{background:#fff;color:#c2410c;border:1px solid #c2410c}
.doc{background:#fff;border:1px solid #e5e7ef;border-radius:8px;padding:22px 18px;font-family:Georgia,'Times New Roman',serif;font-size:.93rem;line-height:1.6;color:#111;text-align:justify;overflow-wrap:anywhere}
.doc h3{text-align:center;font-size:1.05rem;margin:0 0 4px}.doc .sub{text-align:center;margin:0 0 14px;font-style:italic}.doc h4{text-align:center;font-size:.95rem;margin:16px 0 6px;letter-spacing:1px}
.doc .bl{color:#c92a2a;font-family:system-ui,sans-serif;font-size:.85em}.doc .fir{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:40px;text-align:center}.doc .fir div{border-top:1px solid #111;padding-top:6px}
.avisoc{margin:0 0 12px;padding:10px 12px;border-radius:8px;background:#fff4e6;font-size:.9rem}
@media print{body *{visibility:hidden!important}#doc,#doc *{visibility:visible!important}#doc{position:absolute;left:0;top:0;width:100%;border:0;padding:0;font-size:11pt}.doc .bl{color:#111}}@page{margin:2cm}</style>"""

CJS = r"""const $=id=>document.getElementById(id),val=id=>{const e=$(id);return e?String(e.value).trim():'';};
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const B=(s,w)=>s?esc(s):'<span class="bl">'+'_'.repeat(w||18)+'</span>';
const F=s=>{if(!s)return '';const [y,m,d]=s.split('-').map(Number);return new Date(y,m-1,d).toLocaleDateString('es-ES',{day:'numeric',month:'long',year:'numeric'});};
const num=id=>parseFloat(val(id).replace(/\./g,'').replace(',','.'))||0;
const E=n=>n.toLocaleString('es-ES',{minimumFractionDigits:2,maximumFractionDigits:2})+' €';
function letras(x){const U=['','uno','dos','tres','cuatro','cinco','seis','siete','ocho','nueve','diez','once','doce','trece','catorce','quince','dieciséis','diecisiete','dieciocho','diecinueve','veinte','veintiuno','veintidós','veintitrés','veinticuatro','veinticinco','veintiséis','veintisiete','veintiocho','veintinueve'],
D=['','','','treinta','cuarenta','cincuenta','sesenta','setenta','ochenta','noventa'],C=['','ciento','doscientos','trescientos','cuatrocientos','quinientos','seiscientos','setecientos','ochocientos','novecientos'];
const ap=s=>s.replace(/veintiuno$/,'veintiún').replace(/ uno$/,' un').replace(/^uno$/,'un');
const c=n=>{if(n==100)return 'cien';let s='';if(n>=100){s=C[Math.floor(n/100)];n%=100;if(n)s+=' ';}if(n<30)s+=U[n];else{s+=D[Math.floor(n/10)];if(n%10)s+=' y '+U[n%10];}return s;};
const ent=n=>{if(n===0)return 'cero';let s='';const mi=Math.floor(n/1e6),ml=Math.floor(n%1e6/1000),r=n%1000;
if(mi)s+=(mi==1?'un millón':ap(c(mi))+' millones')+' ';if(ml)s+=(ml==1?'mil':ap(c(ml))+' mil')+' ';if(r)s+=c(r);return s.trim();};
const e=Math.floor(x+1e-9),ct=Math.round((x-e)*100);const w=ap(ent(e));return (w+(e==1?' euro':(e>=1e6&&e%1e6==0?' de euros':' euros'))+(ct?' con '+ap(c(ct))+' céntimos':'')).toUpperCase();}
const IMP=n=>n>0?'<b>'+E(n)+'</b> ('+letras(n)+')':B('',12)+' euros';
let PASO=0;const ST=[...document.querySelectorAll('.st')];
function paso(n){PASO=Math.max(0,Math.min(ST.length-1,n));ST.forEach((s,i)=>s.classList.toggle('on',i==PASO));
$('pasos').innerHTML=ST.map((s,i)=>'<span class="'+(i<=PASO?'ok':'')+'"></span>').join('');
$('pt').textContent='Paso '+(PASO+1)+' de '+ST.length+': '+ST[PASO].querySelector('legend').textContent;
$('bant').style.visibility=PASO?'visible':'hidden';$('bsig').textContent=PASO==ST.length-1?'Imprimir o guardar en PDF':'Siguiente';}
function sig(){if(PASO==ST.length-1){imprimir();return;}paso(PASO+1);const c=$('pt');if(c&&c.scrollIntoView)c.scrollIntoView({block:'nearest'});}
function imprimir(){calc();window.print();}
function word(nom){calc();const h='<html><head><meta charset="utf-8"><title>'+nom+'</title></head><body style="font-family:Georgia,serif;font-size:11pt;line-height:1.5;text-align:justify">'+$('doc').innerHTML.replace(/<span class="bl">(_+)<\/span>/g,'$1')+'</body></html>';
const a=document.createElement('a');a.href=URL.createObjectURL(new Blob(['﻿',h],{type:'application/msword'}));a.download=nom+'.doc';document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove();},500);}
const iso=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
document.querySelectorAll('input[type=date][data-today]').forEach(x=>x.value=iso(new Date()));
"""

def _parte(p, quien):
    return f"""<fieldset class="st"><legend>{quien}</legend>
<div class="row"><div><label for="{p}n" id="{p}nl">Nombre y apellidos</label><input id="{p}n" autocomplete="off"></div>
<div><label for="{p}d" id="{p}dl">DNI o NIE</label><input id="{p}d" autocomplete="off" autocapitalize="characters"></div></div>
<label for="{p}o">Domicilio (calle, número, localidad y provincia)</label><input id="{p}o" autocomplete="off">
<div class="pro" id="{p}rw" style="display:none"><label for="{p}r">Representante de la empresa (nombre, DNI y cargo)</label><input id="{p}r" autocomplete="off"></div></fieldset>"""

VEH = """<fieldset class="st"><legend>Vehículo</legend><div class="row">
<div><label for="ma">Marca</label><input id="ma" autocomplete="off"></div><div><label for="mo">Modelo y versión</label><input id="mo" autocomplete="off"></div>
<div><label for="mt">Matrícula</label><input id="mt" autocomplete="off" autocapitalize="characters" placeholder="1234 KLM"></div><div><label for="bs">Número de bastidor (VIN, 17 caracteres)</label><input id="bs" autocomplete="off" autocapitalize="characters" maxlength="17"></div>
<div><label for="fm">Fecha de primera matriculación</label><input id="fm" type="date"></div><div><label for="km">Kilómetros actuales</label><input id="km" inputmode="numeric"></div></div>
<p class="note">El bastidor y la fecha de primera matriculación vienen en el permiso de circulación y en la ficha técnica. ¿Quieres comprobar el coche antes? Consulta su <a href="historial-coche-matricula.html">historial por matrícula</a>.</p></fieldset>"""

NAVB = """<p class="note" id="pt" style="margin:0 0 6px;font-weight:600"></p><div class="pasos" id="pasos"></div>{steps}
<div class="navb"><button type="button" class="sec" id="bant" onclick="paso(PASO-1)">Anterior</button><button type="button" id="bsig" onclick="sig()">Siguiente</button></div>
<div class="navb"><button type="button" class="sec" onclick="imprimir()">Imprimir o PDF</button><button type="button" class="sec" onclick="word({wn})">Descargar en Word</button></div>"""

# ---------- 1) Contrato de compraventa de coche ----------
S['tools'].append(("contrato-compraventa-coche", "Contrato de compraventa de coche", "Modelo rellenable paso a paso: entre particulares, venta a una compraventa o de profesional a particular. Listo para imprimir o en PDF.", "Contrato"))
S['aff']["contrato-compraventa-coche"] = ext(INFORME_URL, "Informe del historial antes de comprar") + SEG + amz("portadocumentos coche", "Portadocumentos para el coche")
_st_cv = ("""<fieldset class="st"><legend>Tipo de contrato</legend>
<label for="t">¿Quién vende y quién compra?</label><select id="t"><option value="pp">Entre particulares</option><option value="pv">Un particular vende a una compraventa o concesionario</option><option value="vp">Una compraventa o concesionario vende a un particular</option></select>
<div class="row"><div><label for="ci">Lugar de la firma (localidad)</label><input id="ci" autocomplete="off"></div><div><label for="fe">Fecha</label><input id="fe" type="date" data-today></div></div>
<label for="ho">Hora de la entrega (desde ella el comprador responde de multas y accidentes)</label><input id="ho" type="time" value="12:00"></fieldset>"""
+ _parte("v", "Vendedor") + _parte("c", "Comprador") + VEH +
"""<fieldset class="st"><legend>Precio y pago</legend><div class="row">
<div><label for="pr">Precio total (€)</label><input id="pr" inputmode="decimal"></div>
<div><label for="fp">Forma de pago</label><select id="fp"><option value="tr">Transferencia bancaria</option><option value="ch">Cheque bancario o conformado</option><option value="ef">Efectivo</option><option value="fi">Financiación (préstamo de una entidad)</option></select></div>
<div><label for="sn">Señal ya entregada (€, opcional)</label><input id="sn" inputmode="decimal" value="0"></div>
<div><label for="gt">Impuestos y tasa de la transferencia a cargo de</label><select id="gt"><option value="c">El comprador (lo habitual)</option><option value="v">El vendedor</option><option value="m">Ambos, a partes iguales</option></select></div></div>
<p class="note">Si compras a un particular pagarás el ITP de tu comunidad y la tasa de la DGT: <a href="transferencia-coche.html">calcula cuánto cuesta la transferencia</a>.</p></fieldset>
<fieldset class="st"><legend>Estado y entrega</legend>
<label for="de">Defectos o daños conocidos (déjalo vacío si no hay)</label><textarea id="de" rows="3" placeholder="Por ejemplo: arañazo en la puerta trasera derecha; aire acondicionado sin carga"></textarea>
<div class="row"><div><label for="iv">ITV en vigor hasta</label><input id="iv" type="date"></div><div><label for="ll">Número de llaves que se entregan</label><input id="ll" inputmode="numeric" value="2"></div></div>
<label class="chk"><input type="checkbox" id="lm" checked><span>Se entrega el libro de mantenimiento o las facturas de revisiones</span></label>
<div class="pro" id="gaw" style="display:none"><label for="ga">Garantía (meses, mínimo 12 por ley)</label><input id="ga" inputmode="numeric" value="12"></div></fieldset>
<fieldset class="st"><legend>Revisar y descargar</legend><p>Revisa el contrato de abajo. Lo que sale <span style="color:#c92a2a">en rojo</span> está sin rellenar. Imprime dos copias (o guárdalo en PDF) y firmad las dos, una para cada parte.</p></fieldset>""")
P.append(("contrato-compraventa-coche", "Contrato de compraventa de coche entre particulares: modelo para rellenar | CocheCuentas",
"Modelo de contrato de compraventa de vehículo para rellenar paso a paso: entre particulares, venta a una compraventa o de concesionario a particular. Con señal, cargas, multas y vicios ocultos. Gratis, en PDF o Word.",
CSS_DOC + """<p class="lead">Rellena los datos paso a paso y el contrato se escribe solo, abajo, mientras escribes. Al final lo imprimes, lo guardas en PDF o lo descargas en Word para editarlo. Elige el tipo: <b>entre particulares</b>, <b>un particular que vende a una compraventa</b> o <b>una compraventa que vende a un particular</b>.</p>
<div class="card">""" + NAVB.format(steps=_st_cv, wn="'contrato-compraventa-'+(val('mt').replace(/\\s/g,'')||'coche')") + """
<div class="res" id="r" style="background:none;padding:0;margin-top:18px"></div></div>
<p class="note">Todo se hace en tu navegador: los nombres, DNI y datos que escribes no se envían ni se guardan en ningún servidor. Es un modelo orientativo basado en la normativa general; para casos especiales (herencias, vehículos con reserva de dominio, empresas) consulta con una gestoría o un abogado.</p>
<h2>Qué tiene que llevar un contrato de compraventa de coche</h2><ul><li><b>Datos completos de las dos partes</b>: nombre, DNI o NIE y domicilio. Si una es empresa, su NIF y quién firma en su nombre.</li><li><b>Identificación del coche</b>: marca, modelo, matrícula, número de bastidor y kilómetros.</li><li><b>Precio y forma de pago</b>, y si ya se ha dado una señal.</li><li><b>Fecha y hora de la entrega</b>: desde ese momento las multas, los accidentes y el seguro son cosa del comprador. Por eso conviene escribir la hora.</li><li><b>Estado del coche y defectos conocidos</b>, que protegen a las dos partes si luego hay una reclamación.</li><li><b>Cargas</b>: el vendedor declara que el coche no tiene embargos ni reservas de dominio. Compruébalo antes con un informe de la DGT.</li></ul>
<h2>Particular, compraventa o concesionario: qué cambia</h2><p><b>Entre particulares</b> no hay garantía de la ley de consumo: el vendedor solo responde de los <b>vicios ocultos</b> (defectos graves que no se podían ver y que ya existían), y la acción para reclamar caduca a los <b>6 meses</b> de la entrega (artículos 1484 y 1490 del Código Civil). El comprador paga el ITP de su comunidad.</p>
<p><b>Si vende una compraventa o un concesionario</b> a un particular, se aplica la ley de consumidores: tiene que dar una garantía de al menos <b>1 año</b> en coches de segunda mano, emitir factura y no puede cobrar más de <b>1.000 € en efectivo</b> (Ley 11/2021). El comprador no paga ITP porque la venta ya lleva sus impuestos. <b>Si un particular vende a una compraventa</b>, el profesional es quien compra: el contrato sirve como justificante y para que conste la hora a partir de la cual el coche deja de ser tuyo.</p>
<h2>Después de firmar</h2><p>El comprador tiene que pedir el <b>cambio de titularidad</b> en la DGT (tasa de 55,70 €) con el contrato, el permiso de circulación y el justificante del ITP. Si eres el vendedor, haz una <b>notificación de venta</b> a la DGT para que conste la fecha y no te lleguen multas del nuevo dueño. Antes de comprar, revisa la <a href="cuando-pasar-itv.html">fecha de la próxima ITV</a>, la <a href="etiqueta-dgt.html">etiqueta DGT</a> y, si pides un préstamo, la <a href="cuota-financiacion-coche.html">cuota de la financiación</a>. ¿Vas a reservar el coche con una señal antes de pagarlo entero? Usa el <a href="contrato-senal-coche.html">contrato de señal o reserva</a>.</p>""",
[("¿Es obligatorio hacer un contrato para vender un coche?", "Para hacer la transferencia en la DGT hace falta un documento que acredite la venta: entre particulares es el contrato de compraventa firmado por los dos; si vende una empresa, vale la factura. Además, el contrato con fecha y hora te protege de multas o accidentes posteriores a la venta."),
 ("¿Quién paga el impuesto al comprar un coche de segunda mano?", "Entre particulares, salvo pacto en contrario, el comprador paga el impuesto de transmisiones (ITP) a su comunidad y la tasa de la DGT. Si compras a un profesional con factura no hay ITP, solo la tasa."),
 ("¿Puedo pagar un coche en efectivo?", "Entre particulares no hay un límite general, aunque es recomendable la transferencia para que quede constancia. Si una de las partes es una empresa o profesional, el pago en efectivo está limitado a 1.000 € (Ley 11/2021)."),
 ("¿Qué pasa si el coche tiene una avería después de comprarlo a un particular?", "Solo puedes reclamar si es un vicio oculto: un defecto grave que ya existía, que no se podía ver al revisarlo y que el contrato no recogía. Tienes 6 meses desde la entrega. Por eso conviene escribir en el contrato los defectos que sí se conocen.")],
"Contrato de compraventa de coche",
CJS + r"""const TT={pp:'ENTRE PARTICULARES',pv:'DE PARTICULAR A PROFESIONAL DE LA COMPRAVENTA DE VEHÍCULOS',vp:'DE PROFESIONAL A CONSUMIDOR'};
function parte(p,rol,pro){const n=val(p+'n'),d=val(p+'d'),o=val(p+'o'),r=val(p+'r');
return pro?'<b>'+B(n,26)+'</b>, con NIF '+B(d,12)+' y domicilio social en '+B(o,30)+', representada en este acto por '+B(r,26)+', como <b>'+rol+'</b>.'
:'D./D.ª <b>'+B(n,26)+'</b>, mayor de edad, con DNI/NIE '+B(d,12)+' y domicilio en '+B(o,30)+', como <b>'+rol+'</b>.';}
function calc(){const t=val('t'),pv=t=='pv',vp=t=='vp';
$('vrw').style.display=vp?'block':'none';$('crw').style.display=pv?'block':'none';$('gaw').style.display=vp?'block':'none';
$('vnl').textContent=vp?'Razón social de la empresa':'Nombre y apellidos';$('vdl').textContent=vp?'NIF de la empresa':'DNI o NIE';
$('cnl').textContent=pv?'Razón social de la empresa':'Nombre y apellidos';$('cdl').textContent=pv?'NIF de la empresa':'DNI o NIE';
const pr=num('pr'),sn=Math.min(num('sn'),pr),fp=val('fp'),bs=val('bs').toUpperCase(),ga=Math.max(12,parseInt(val('ga'))||12),de=val('de'),gt=val('gt');
const FP={tr:'transferencia bancaria a la cuenta del VENDEDOR',ch:'cheque bancario o conformado a nombre del VENDEDOR',ef:'dinero en efectivo',fi:'financiación concedida al COMPRADOR por una entidad financiera, que abonará el importe directamente al VENDEDOR'}[fp];
let av=[];if(bs&&bs.length!=17)av.push('El número de bastidor (VIN) tiene '+bs.length+' caracteres; debería tener 17. Cópialo del permiso de circulación.');
if(fp=='ef'&&t!='pp'&&pr-sn>1000)av.push('Si una de las partes es una empresa, no se pueden pagar más de 1.000 € en efectivo (Ley 11/2021). Elige transferencia o cheque.');
if(vp&&(parseInt(val('ga'))||0)<12)av.push('Un profesional debe dar al menos 12 meses de garantía en un coche usado; el contrato pone 12.');
let h=(av.length?'<div class="avisoc">'+av.join('<br>')+'</div>':'')+'<div class="doc" id="doc"><h3>CONTRATO DE COMPRAVENTA DE VEHÍCULO</h3><p class="sub">'+TT[t]+'</p>';
h+='<p>En '+B(val('ci'),16)+', a '+(F(val('fe'))||B('',16))+', a las '+B(val('ho'),5)+' horas.</p><h4>REUNIDOS</h4>';
h+='<p>De una parte, '+parte('v','VENDEDOR',vp)+'</p><p>De otra parte, '+parte('c','COMPRADOR',pv)+'</p>';
h+='<p>Ambas partes se reconocen mutuamente la capacidad legal necesaria para obligarse en este contrato y</p><h4>ACUERDAN</h4>';
h+='<p><b>PRIMERA. Objeto.</b> El VENDEDOR vende al COMPRADOR, que lo compra, el vehículo marca '+B(val('ma'),12)+', modelo '+B(val('mo'),18)+', matrícula <b>'+B(val('mt').toUpperCase(),10)+'</b>, número de bastidor '+B(bs,20)+', con fecha de primera matriculación '+(F(val('fm'))||B('',14))+' y '+B(val('km'),8)+' kilómetros en el cuentakilómetros, que el VENDEDOR declara reales según su leal saber.</p>';
h+='<p><b>SEGUNDA. Precio y forma de pago.</b> El precio de la compraventa es de '+IMP(pr)+(vp?', impuestos indirectos incluidos, por el que el VENDEDOR emitirá la correspondiente factura':'')+'. ';
if(sn>0)h+='El COMPRADOR entregó con anterioridad '+IMP(sn)+' en concepto de señal, que se descuenta del precio, y abona el resto, '+IMP(pr-sn)+', mediante '+FP+'. ';else h+='El COMPRADOR lo abona mediante '+FP+'. ';
h+=fp=='fi'?'El VENDEDOR no estará obligado a entregar el vehículo hasta haber recibido el precio íntegro.</p>':'El VENDEDOR declara haber recibido el importe a su satisfacción, y este documento sirve como carta de pago.</p>';
h+='<p><b>TERCERA. Estado del vehículo.</b> El COMPRADOR declara haber examinado y probado el vehículo y lo acepta en el estado en que se encuentra. El VENDEDOR declara que no conoce defectos ocultos'+(de?' distintos de los siguientes, que el COMPRADOR conoce y acepta: '+esc(de)+'.':'.')+' La inspección técnica (ITV) está en vigor hasta el '+(F(val('iv'))||B('',14))+'.</p>';
h+='<p><b>CUARTA. Cargas.</b> El VENDEDOR declara que el vehículo es de su propiedad, que está libre de cargas, embargos, reservas de dominio y de cualquier otra limitación que impida su venta, y que está al corriente del pago del Impuesto sobre Vehículos de Tracción Mecánica. Responderá frente al COMPRADOR de cualquier carga, deuda o sanción anterior a la fecha y hora de este contrato.</p>';
h+='<p><b>QUINTA. Entrega y documentación.</b> En este acto el VENDEDOR entrega el vehículo junto con el permiso de circulación, la tarjeta de inspección técnica, '+B(val('ll'),2)+' llave(s)'+($('lm').checked?' y el libro de mantenimiento o las facturas de las revisiones':'')+'.</p>';
h+='<p><b>SEXTA. Responsabilidad desde la entrega.</b> Desde la fecha y hora indicadas en este contrato, el COMPRADOR asume la responsabilidad civil, administrativa y de cualquier otro tipo derivada de la propiedad y la circulación del vehículo, incluidas las sanciones de tráfico, y se obliga a tenerlo asegurado. Las anteriores a ese momento corresponden al VENDEDOR.</p>';
const GT={c:'del COMPRADOR',v:'del VENDEDOR',m:'de ambas partes por mitades'}[gt];
h+='<p><b>SÉPTIMA. Transferencia y gastos.</b> '+(pv?'El COMPRADOR, como profesional de la compraventa de vehículos, realizará los trámites de comunicación de la adquisición ante la Dirección General de Tráfico conforme a la normativa aplicable.':'El COMPRADOR solicitará el cambio de titularidad ante la Dirección General de Tráfico en el plazo de treinta días desde la firma de este contrato.')+' Los impuestos que graven esta compraventa y las tasas de la transferencia serán a cargo '+GT+'. El VENDEDOR podrá notificar la venta a la Dirección General de Tráfico.</p>';
h+='<p><b>OCTAVA. Garantía.</b> '+(vp?'El VENDEDOR, como empresario, responde de las faltas de conformidad del vehículo que se manifiesten en un plazo de <b>'+ga+' meses</b> desde la entrega, conforme al texto refundido de la Ley General para la Defensa de los Consumidores y Usuarios y otras leyes complementarias.':'Al no actuar el VENDEDOR como empresario, no se aplica la garantía de la normativa de consumo. El VENDEDOR responde únicamente de los vicios o defectos ocultos conforme a los artículos 1484 y siguientes del Código Civil, con el plazo de seis meses desde la entrega previsto en su artículo 1490.')+'</p>';
h+='<p><b>NOVENA. Ley aplicable.</b> Este contrato se rige por la legislación española. Para cualquier controversia, las partes se someten a los juzgados y tribunales que resulten competentes conforme a la ley.</p>';
h+='<p>Y en prueba de conformidad, firman este contrato por duplicado y a un solo efecto en el lugar y la fecha indicados.</p>';
h+='<div class="fir"><div>EL VENDEDOR<br><br>Fdo.: '+B(val('vn'),18)+'</div><div>EL COMPRADOR<br><br>Fdo.: '+B(val('cn'),18)+'</div></div></div>';show('r',h);}
document.querySelectorAll('.card input,.card select,.card textarea').forEach(x=>x.addEventListener(x.tagName=='SELECT'||x.type=='checkbox'||x.type=='date'?'change':'input',()=>calc()));
(function(){const q=new URLSearchParams(location.search).get('t');if(q&&['pp','pv','vp'].includes(q))$('t').value=q;})();
paso(0);calc();"""))

# ---------- 2) Contrato de señal o reserva ----------
S['tools'].append(("contrato-senal-coche", "Contrato de señal o reserva de coche", "Reserva un coche con una señal (arras) por escrito: importe, plazo para completar la compra y qué pasa si alguien se echa atrás.", ""))
S['aff']["contrato-senal-coche"] = ext(INFORME_URL, "Informe del historial antes de reservar") + SEG
_st_sn = ("""<fieldset class="st"><legend>Lugar y fecha</legend>
<div class="row"><div><label for="ci">Lugar de la firma (localidad)</label><input id="ci" autocomplete="off"></div><div><label for="fe">Fecha</label><input id="fe" type="date" data-today></div></div>
<label for="t">¿Quién vende?</label><select id="t"><option value="p">Un particular</option><option value="e">Una compraventa o concesionario</option></select></fieldset>"""
+ _parte("v", "Vendedor") + _parte("c", "Comprador") + VEH +
"""<fieldset class="st"><legend>Señal y plazo</legend><div class="row">
<div><label for="pr">Precio total acordado (€)</label><input id="pr" inputmode="decimal"></div>
<div><label for="sn">Importe de la señal (€)</label><input id="sn" inputmode="decimal"></div>
<div><label for="fl">Fecha límite para completar la compra</label><input id="fl" type="date"></div>
<div><label for="fs">Cómo se paga la señal</label><select id="fs"><option value="transferencia bancaria">Transferencia bancaria</option><option value="dinero en efectivo">Efectivo</option><option value="Bizum">Bizum</option></select></div></div>
<label for="ar">Si alguien se echa atrás</label><select id="ar"><option value="pen">Arras penitenciales: el comprador pierde la señal o el vendedor la devuelve doble</option><option value="con">Arras confirmatorias: la señal es un pago a cuenta y se puede exigir la compra</option></select></fieldset>
<fieldset class="st"><legend>Revisar y descargar</legend><p>Revisa el documento. Lo que sale <span style="color:#c92a2a">en rojo</span> está sin rellenar. Firmad dos copias, una para cada parte. Cuando paguéis el resto, haced el <a href="contrato-compraventa-coche.html">contrato de compraventa</a> indicando la señal ya entregada.</p></fieldset>""")
P.append(("contrato-senal-coche", "Contrato de señal o reserva de coche: modelo de arras para rellenar | CocheCuentas",
"Modelo de contrato de señal o reserva para comprar un coche: importe de las arras, fecha límite y qué pasa si el comprador o el vendedor se echan atrás. Rellénalo paso a paso e imprímelo gratis.",
CSS_DOC + """<p class="lead">¿Has encontrado el coche pero aún no puedes pagarlo entero? Deja una señal por escrito. Rellena los datos paso a paso y el documento se escribe solo; al final lo imprimes, lo guardas en PDF o lo descargas en Word.</p>
<div class="card">""" + NAVB.format(steps=_st_sn, wn="'contrato-senal-'+(val('mt').replace(/\\s/g,'')||'coche')") + """
<div class="res" id="r" style="background:none;padding:0;margin-top:18px"></div></div>
<p class="note">Los datos que escribes no salen de tu navegador. Modelo orientativo basado en el Código Civil; si hay mucho dinero en juego o un caso especial, consulta con una gestoría o un abogado.</p>
<h2>Arras penitenciales o confirmatorias: cuál elegir</h2><p>La señal se llama legalmente <b>arras</b>. Con las <b>arras penitenciales</b> (artículo 1454 del Código Civil), cualquiera de los dos puede echarse atrás pagando un precio conocido: si es el comprador, <b>pierde la señal</b>; si es el vendedor, <b>devuelve el doble</b>. Es lo más habitual para reservar un coche, porque todo queda claro desde el principio. Con las <b>arras confirmatorias</b>, la señal es solo un adelanto del precio: si una parte no cumple, la otra puede exigir que se haga la venta o pedir que se anule con indemnización de los daños (artículo 1124). Si el documento no dice qué tipo son, los tribunales suelen considerarlas confirmatorias, por eso conviene escribirlo.</p>
<p><b>Ejemplo:</b> reservas un coche de 9.000 € con 500 € de señal penitencial y diez días para pagar el resto. Si el banco no te concede el préstamo y no compras, pierdes los 500 €. Si en esos diez días el vendedor se lo vende a otro, tiene que devolverte 1.000 €.</p>
<h2>Consejos antes de dar una señal</h2><ul><li>Paga la señal por transferencia o Bizum, para que quede constancia.</li><li>Antes de pagar, comprueba el <a href="historial-coche-matricula.html">historial del coche por matrícula</a> y que el vendedor es el titular que aparece en el permiso de circulación.</li><li>Pon una fecha límite realista: si necesitas financiación, calcula antes la <a href="cuota-financiacion-coche.html">cuota del préstamo</a>.</li><li>Calcula también lo que te costará la <a href="transferencia-coche.html">transferencia del coche</a>, para no llevarte sorpresas.</li></ul>""",
[("¿Cuánto se suele dejar de señal para reservar un coche?", "No hay un importe legal. Entre particulares suele ser una cantidad pequeña, de unos cientos de euros o en torno al 5-10 % del precio. Lo importante es que quede por escrito cuánto es, el plazo para pagar el resto y qué pasa si alguien se echa atrás."),
 ("¿Me devuelven la señal si al final no compro el coche?", "Depende de lo firmado. Con arras penitenciales, si eres tú quien se echa atrás, pierdes la señal. Si es el vendedor quien no cumple, tiene que devolverte el doble. Si el contrato no dice nada, la señal se considera un pago a cuenta y la devolución depende de quién incumplió."),
 ("¿El contrato de señal sirve para hacer la transferencia?", "No. Cuando pagues el resto tienes que firmar el contrato de compraventa (o recibir la factura, si vende una empresa), que es el documento que pide la DGT para el cambio de titularidad.")],
"Contrato de señal o reserva de coche",
CJS + r"""function parte(p,rol,pro){const n=val(p+'n'),d=val(p+'d'),o=val(p+'o'),r=val(p+'r');
return pro?'<b>'+B(n,26)+'</b>, con NIF '+B(d,12)+' y domicilio social en '+B(o,30)+', representada en este acto por '+B(r,26)+', como <b>'+rol+'</b>.'
:'D./D.ª <b>'+B(n,26)+'</b>, mayor de edad, con DNI/NIE '+B(d,12)+' y domicilio en '+B(o,30)+', como <b>'+rol+'</b>.';}
function calc(){const e=val('t')=='e';$('vrw').style.display=e?'block':'none';$('vnl').textContent=e?'Razón social de la empresa':'Nombre y apellidos';$('vdl').textContent=e?'NIF de la empresa':'DNI o NIE';
const pr=num('pr'),sn=num('sn'),pen=val('ar')=='pen',bs=val('bs').toUpperCase();let av=[];
if(sn>pr&&pr>0)av.push('La señal no puede ser mayor que el precio.');if(bs&&bs.length!=17)av.push('El bastidor (VIN) debería tener 17 caracteres.');
if(e&&val('fs')=='dinero en efectivo'&&sn>1000)av.push('Con una empresa, el pago en efectivo está limitado a 1.000 € (Ley 11/2021).');
let h=(av.length?'<div class="avisoc">'+av.join('<br>')+'</div>':'')+'<div class="doc" id="doc"><h3>CONTRATO DE SEÑAL Y RESERVA DE VEHÍCULO</h3><p class="sub">'+(pen?'Arras penitenciales (artículo 1454 del Código Civil)':'Arras confirmatorias')+'</p>';
h+='<p>En '+B(val('ci'),16)+', a '+(F(val('fe'))||B('',16))+'.</p><h4>REUNIDOS</h4><p>De una parte, '+parte('v','VENDEDOR',e)+'</p><p>De otra parte, '+parte('c','COMPRADOR',false)+'</p>';
h+='<p>Ambas partes se reconocen la capacidad legal necesaria para obligarse en este contrato y</p><h4>ACUERDAN</h4>';
h+='<p><b>PRIMERA. Objeto.</b> El VENDEDOR reserva al COMPRADOR, para su futura compraventa, el vehículo marca '+B(val('ma'),12)+', modelo '+B(val('mo'),18)+', matrícula <b>'+B(val('mt').toUpperCase(),10)+'</b>, número de bastidor '+B(bs,20)+', con fecha de primera matriculación '+(F(val('fm'))||B('',14))+' y '+B(val('km'),8)+' kilómetros, por un precio total de '+IMP(pr)+'.</p>';
h+='<p><b>SEGUNDA. Señal.</b> En este acto el COMPRADOR entrega al VENDEDOR, mediante '+esc(val('fs'))+', la cantidad de '+IMP(sn)+' en concepto de señal, de la que este documento sirve como recibo. Esta cantidad se descontará del precio en el momento de la compraventa, de modo que quedarán pendientes '+IMP(Math.max(0,pr-sn))+'.</p>';
h+='<p><b>TERCERA. Plazo.</b> Las partes firmarán el contrato de compraventa y el COMPRADOR pagará el resto del precio, con la entrega del vehículo y su documentación, no más tarde del '+(F(val('fl'))||B('',16))+'.</p>';
h+=pen?'<p><b>CUARTA. Naturaleza de la señal.</b> La señal se entrega como arras penitenciales conforme al artículo 1454 del Código Civil. Si el COMPRADOR desiste de la compra o no la completa en el plazo acordado por causa imputable a él, perderá la cantidad entregada. Si es el VENDEDOR quien desiste o no la completa, deberá devolver al COMPRADOR el doble de la señal recibida.</p>'
:'<p><b>CUARTA. Naturaleza de la señal.</b> La señal se entrega como arras confirmatorias y constituye un pago a cuenta del precio. Si una de las partes incumple, la otra podrá exigir el cumplimiento de la compraventa o su resolución, con la indemnización de daños y perjuicios que corresponda conforme al artículo 1124 del Código Civil.</p>';
h+='<p><b>QUINTA. Conservación del vehículo.</b> Hasta la fecha de la compraventa, el VENDEDOR se compromete a no vender ni reservar el vehículo a terceros, a conservarlo en el mismo estado en que el COMPRADOR lo ha visto y a no hacer con él un uso que aumente de forma apreciable su kilometraje. Si el vehículo sufre un daño en ese tiempo, el COMPRADOR podrá desistir y recuperar íntegramente la señal.</p>';
h+='<p><b>SEXTA. Ley aplicable.</b> Este contrato se rige por la legislación española y, para cualquier controversia, las partes se someten a los juzgados y tribunales competentes conforme a la ley.</p><p>Y en prueba de conformidad, firman este documento por duplicado en el lugar y la fecha indicados.</p>';
h+='<div class="fir"><div>EL VENDEDOR<br><br>Fdo.: '+B(val('vn'),18)+'</div><div>EL COMPRADOR<br><br>Fdo.: '+B(val('cn'),18)+'</div></div></div>';show('r',h);}
document.querySelectorAll('.card input,.card select,.card textarea').forEach(x=>x.addEventListener(x.tagName=='SELECT'||x.type=='checkbox'||x.type=='date'?'change':'input',()=>calc()));
paso(0);calc();"""))

# ---------- Sección "Contratos" en la portada ----------
S['home_extra'] = ('<h2 id="contratos">Contratos para comprar y vender coches</h2><p>Modelos gratuitos que se rellenan paso a paso y se imprimen, se guardan en PDF o se descargan en Word. Los datos no salen de tu navegador.</p><div class="grid">'
 '<a class="tool" href="contrato-compraventa-coche.html?t=pp"><h3>Compraventa entre particulares</h3><p>El contrato para vender o comprar un coche usado a otra persona, con vicios ocultos, cargas y hora de entrega.</p></a>'
 '<a class="tool" href="contrato-compraventa-coche.html?t=pv"><h3>Vender tu coche a una compraventa</h3><p>Particular que vende a una compraventa o concesionario: deja por escrito el precio y la hora desde la que el coche ya no es tuyo.</p></a>'
 '<a class="tool" href="contrato-compraventa-coche.html?t=vp"><h3>Compraventa o concesionario a particular</h3><p>Venta profesional con factura, garantía mínima de 1 año y límite de 1.000 € en efectivo.</p></a>'
 '<a class="tool" href="contrato-senal-coche.html"><h3>Señal o reserva de un coche</h3><p>Reserva el coche con arras por escrito: importe, plazo y qué pasa si alguien se echa atrás.</p></a>'
 '</div>') + S['home_extra']
S['home_intro'] = S['home_intro'].replace('<a href="etiqueta-dgt.html">Etiqueta DGT</a></nav>', '<a href="etiqueta-dgt.html">Etiqueta DGT</a><a href="#contratos">Contratos</a></nav>')

S['nav_extra'] = '<a href="/#contratos">Contratos</a>'

# --- Autonomía de un coche eléctrico en invierno: pérdida por frío, calefacción y autopista, y paradas para un viaje ---
S['tools'].insert(5, ("autonomia-coche-electrico-invierno", "Autonomía del eléctrico en invierno", "Cuántos km reales hace tu eléctrico con frío, con o sin bomba de calor, y cuántas paradas necesitas en un viaje.", "Eléctrico en invierno"))
S['aff']["autonomia-coche-electrico-invierno"] = amz("cable carga coche electrico tipo 2", "Cables de carga tipo 2") + amz("cargador portatil coche electrico schuko", "Cargadores portátiles") + amz("funda asiento calefactable coche 12v", "Fundas de asiento calefactables")
P.append(("autonomia-coche-electrico-invierno", "Autonomía de un coche eléctrico en invierno: cuántos km pierde con el frío | CocheCuentas",
"Calcula la autonomía real de tu coche eléctrico con frío: pérdida según la temperatura, con bomba de calor o resistencia, en ciudad o autopista, y cuántas paradas para cargar en tu viaje de Navidad.",
"""<p class="lead">Pon la autonomía homologada (WLTP) de tu coche, la temperatura que esperas y cómo vas a conducir. Te damos un rango realista de kilómetros y, si vas de viaje, cuántas veces tendrás que parar a cargar.</p>
<div class="card"><div class="row"><div><label for="w">Autonomía WLTP (km)</label><input id="w" inputmode="numeric" value="400"></div>
<div><label for="t">Temperatura exterior</label><select id="t"><option value="0,5">Más de 15 °C</option><option value="5,10">Entre 10 y 15 °C</option><option value="10,15">Entre 5 y 10 °C</option><option value="10,20" selected>Entre 0 y 5 °C</option><option value="20,30">Entre −5 y 0 °C</option><option value="25,40">Menos de −5 °C</option></select></div>
<div><label for="hp">Calefacción del coche</label><select id="hp"><option value="1">Bomba de calor</option><option value="0">Resistencia eléctrica (sin bomba de calor)</option></select></div>
<div><label for="u">Tipo de trayecto</label><select id="u"><option value="m">Mixto (carretera y ciudad)</option><option value="a" selected>Autopista a 110-120 km/h</option><option value="c">Trayectos cortos en ciudad (coche frío)</option></select></div>
<div><label for="km">Viaje: distancia total (km)</label><input id="km" inputmode="numeric" value="450"></div>
<div><label for="b">Batería al salir (%)</label><input id="b" inputmode="numeric" value="90"></div></div>
<button onclick="calc()">Calcular autonomía</button><div class="res" id="r" aria-live="polite"></div></div>
<p class="note">Estimación orientativa. Cada modelo se comporta distinto: si tu coche muestra el consumo medio en kWh/100 km de tus últimos trayectos con frío, divide la capacidad útil de la batería entre ese consumo para afinar.</p>
<h2>Por qué el frío reduce la autonomía</h2><p>Hay dos causas. La primera es la <b>batería</b>: con frío, la química de las celdas de iones de litio es más lenta, la resistencia interna sube y el coche gasta energía en calentarla; además, la frenada regenerativa se limita hasta que coge temperatura. La segunda es la <b>calefacción</b>: un coche de combustión aprovecha el calor que sobra del motor, pero un eléctrico tiene que producirlo con la batería. Con resistencias eléctricas, cada kW de calor cuesta un kW de batería; una <b>bomba de calor</b> da varios kW de calor por cada kW consumido, y por eso pierde bastante menos autonomía.</p>
<p>Los análisis publicados coinciden en el orden de magnitud: en inviernos moderados la autonomía suele bajar <b>entre un 10 % y un 20 %</b>, y con temperaturas bajo cero <b>entre un 20 % y un 40 %</b>, más en coches sin bomba de calor y en trayectos cortos con el coche frío. En autopista, además, la resistencia del aire crece con el cuadrado de la velocidad: a 120 km/h casi ningún eléctrico llega a su cifra WLTP ni en verano.</p>
<h2>Cómo calculamos el rango</h2><ol><li>Partimos de la autonomía WLTP.</li><li>Restamos la pérdida por frío de la franja de temperatura: la mitad baja del rango si el coche tiene bomba de calor y la mitad alta si calienta con resistencias.</li><li>En trayectos cortos con el coche frío sumamos de 5 a 10 puntos más (calentar el habitáculo y la batería pesa más en pocos kilómetros); en autopista a 110-120 km/h aplicamos de un 15 % a un 25 % menos por la aerodinámica.</li><li>Para el viaje, contamos lo que da tu carga de salida hasta llegar al 10 % y paradas que recargan del 10 % al 80 %, lo habitual en un cargador rápido.</li></ol>
<p><b>Ejemplo:</b> un eléctrico con 400 km WLTP y bomba de calor, a 2 °C por autopista, hace entre unos 255 y 305 km con la batería llena. Para un viaje de 450 km saliendo al 90 %, la primera carga da unos 200 km (pesimista) y cada parada de 10 a 80 % unos 180 km: hacen falta <b>2 paradas</b>.</p>
<h2>Consejos para viajar con frío</h2><ul><li><b>Preacondiciona el coche enchufado</b> antes de salir: calienta habitáculo y batería con la energía de la red, no con la de la batería.</li><li>Usa los <b>asientos y el volante calefactables</b>: gastan mucho menos que calentar todo el aire del habitáculo.</li><li>Si tu coche lo permite, activa el <b>precalentamiento de la batería</b> al poner un cargador rápido en el navegador: cargarás bastante más rápido.</li><li>Revisa la <b>presión de los neumáticos</b>: baja con el frío y sube el consumo.</li><li>Baja a 100-110 km/h si vas justo: a menudo es más rápido que parar una vez más.</li></ul>
<p>Si dudas entre eléctrico y combustión, compara el gasto anual en <a href="electrico-vs-gasolina.html">eléctrico frente a gasolina o diésel</a>. Calcula el coste de la carga en casa en GastoLuz con el <a href="https://gastoluz.es/coste-cargar-coche-electrico.html">coste de cargar un coche eléctrico</a> y, si vas en coche de combustión, la <a href="coste-viaje-coche.html">gasolina del viaje</a>.</p>""",
[("¿Cuánta autonomía pierde un coche eléctrico en invierno?", "En inviernos moderados, entre un 10 % y un 20 %; con temperaturas bajo cero, entre un 20 % y un 40 %. Los coches con bomba de calor están en la parte baja de esos rangos y los que calientan con resistencias, en la alta."),
 ("¿La calefacción gasta mucha batería en un coche eléctrico?", "Con resistencias eléctricas puede consumir varios kW mientras calienta el habitáculo, lo que en trayectos cortos supone una parte grande del consumo. Con bomba de calor el gasto es varias veces menor. Los asientos y el volante calefactables son la forma más eficiente de entrar en calor."),
 ("¿Se carga más despacio un coche eléctrico con frío?", "Sí, en carga rápida: con la batería fría el coche limita la potencia para protegerla. Por eso conviene llegar al cargador con la batería caliente, después de conducir un rato o usando el precalentamiento si el coche lo tiene."),
 ("¿Es mejor dejar el coche eléctrico enchufado cuando hace frío?", "Sí, si vas a preacondicionarlo: así calienta la batería y el habitáculo con energía de la red antes de salir. Además, mantener la carga por encima del 20 % evita sustos, porque con frío la autonomía disponible baja.")],
"Autonomía de un coche eléctrico en invierno",
"""function calc(){const W=v('w'),t=document.getElementById('t').value.split(',').map(Number),hp=document.getElementById('hp').value==='1',u=document.getElementById('u').value;
if(W<=0){show('r','Escribe la autonomía WLTP de tu coche.');return;}
const md=(t[0]+t[1])/2;let lo=hp?t[0]:md,hi=hp?md:t[1];if(u==='c'){lo+=5;hi+=10;}
let fmax=1-lo/100,fmin=1-hi/100;if(u==='a'){fmax*=0.85;fmin*=0.75;}
const rmin=W*fmin,rmax=W*fmax,km=v('km'),b=Math.min(100,Math.max(0,v('b')));
let h='Autonomía real estimada con la batería llena:<b class="big">'+nf(rmin,0)+' – '+nf(rmax,0)+' km</b>Entre un '+nf((1-fmax)*100,0)+' % y un '+nf((1-fmin)*100,0)+' % menos que los '+nf(W,0)+' km WLTP.';
if(km>0){const l1=rmin*Math.max(0,b-10)/100,leg=rmin*0.7,n=km<=l1?0:Math.ceil((km-l1)/leg);
h+='<br>Viaje de '+nf(km,0)+' km saliendo al '+nf(b,0)+' %: la primera carga da para unos <b>'+nf(l1,0)+' km</b> llegando al 10 %. '+(n===0?'<b>Llegas sin parar a cargar</b> (con margen pesimista).':'Necesitarás <b>'+n+' parada'+(n>1?'s':'')+'</b> de carga del 10 % al 80 % (unos '+nf(leg,0)+' km cada una, calculado con la autonomía más baja).');}
show('r',h);}
document.querySelectorAll('.card input,.card select').forEach(x=>x.addEventListener(x.tagName=='SELECT'?'change':'input',()=>calc()));
calc();"""))
# Enlaces internos desde páginas relacionadas
for _k, _t in enumerate(P):
    if _t[0] in ("electrico-vs-gasolina", "coste-viaje-coche", "distancia-frenado"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿Viajas en coche eléctrico con frío? Calcula cuántos km pierde y cuántas paradas necesitas con la <a href="autonomia-coche-electrico-invierno.html">autonomía del eléctrico en invierno</a>.</p>'
        P[_k] = tuple(_l)

# --- Mejora (27/11/2026): depreciación del coche con comparación con las tablas de Hacienda, ejemplo y más preguntas ---
for _k, _t in enumerate(P):
    if _t[0] == "depreciacion-coche":
        _l = list(_t)
        _l[1] = "Depreciación de un coche: cuánto valdrá dentro de 1, 3 o 5 años | CocheCuentas"
        _l[2] = "Calcula cuánto valdrá tu coche dentro de 1, 3 o 5 años, cuánto pierde cada año y compáralo con las tablas de Hacienda. Útil para vender, comprar seminuevo o elegir entre nuevo y usado."
        _l[3] = _l[3].replace('<button onclick="calc()">Calcular</button>', '<label for="tp">Punto de partida</label><select id="tp"><option value="20,12">Coche nuevo, marca generalista</option><option value="25,14">Coche nuevo con poca demanda o precio alto</option><option value="10,10">Seminuevo de 1-3 años</option><option value="8,8">Usado de más de 4 años</option><option value="">Personalizado (uso mis porcentajes)</option></select><button onclick="calc()">Calcular</button>', 1) + """
<h2>Cómo se calcula</h2><p>Un coche pierde valor sobre lo que vale cada año, no sobre su precio original: valor del año siguiente = valor actual × (1 − porcentaje de pérdida). Por eso la curva es más pronunciada al principio y se suaviza con el tiempo. El primer año es el más caro porque al matricularlo deja de ser nuevo: se pierden el margen del concesionario, parte de los impuestos y la «prima» de estrenar.</p>
<p><b>Ejemplo:</b> un coche de 25.000 € que pierde un 20 % el primer año y un 12 % los siguientes vale unos 20.000 € al cumplir un año, 17.600 € a los dos, 13.630 € a los cuatro y unos <b>12.000 € a los cinco</b>: ha perdido un 52 %, unos 2.600 € al año. Si lo compras con un año, te ahorras los 5.000 € del primer golpe y el resto de la curva es mucho más suave.</p>
<h2>Valor de mercado y valor fiscal de Hacienda</h2><p>Hacienda no usa el precio de mercado: aplica al precio del coche nuevo de sus tablas un porcentaje fijo según la antigüedad (100 % el primer año, 84 % con más de un año, 67 % con más de 2, 56 % con más de 3, 47 % con más de 4, 39 % con más de 5 y así hasta el 10 % a partir de 12 años). Ese <b>valor fiscal</b> es el que sirve para el impuesto de transmisiones cuando compras un usado a un particular, y suele ser más alto que el de mercado en los primeros años. Calcula lo que pagarás en la <a href="transferencia-coche.html">calculadora de transferencia de coche</a>.</p>
<table><tr><th>Antigüedad</th><th>Tablas de Hacienda (% del valor nuevo)</th><th>Mercado orientativo (20 % y 12 %)</th></tr>
<tr><td>Más de 1 año</td><td>84 %</td><td>80 %</td></tr><tr><td>Más de 2 años</td><td>67 %</td><td>70 %</td></tr><tr><td>Más de 3 años</td><td>56 %</td><td>62 %</td></tr><tr><td>Más de 5 años</td><td>39 %</td><td>48 %</td></tr><tr><td>Más de 8 años</td><td>24 %</td><td>33 %</td></tr></table>
<p class="note">La columna de mercado es orientativa: el precio real depende del modelo, los kilómetros y la demanda. Para vender o comprar, compara anuncios del mismo modelo, año y kilometraje.</p>
<p>Si estás decidiendo qué comprar, calcula también <a href="que-coche-me-puedo-permitir.html">qué coche te puedes permitir</a>, la <a href="cuota-financiacion-coche.html">cuota de la financiación</a>, si te compensa más el <a href="renting-vs-compra.html">renting o comprar</a> y el <a href="coste-anual-coche.html">coste anual completo</a> de tenerlo. Si vas a vender, prepara el <a href="contrato-compraventa-coche.html">contrato de compraventa</a>.</p>"""
        _l[4] = list(_l[4]) + [("¿Cuánto vale mi coche según Hacienda?", "El precio del modelo nuevo en las tablas de Hacienda multiplicado por el porcentaje de su antigüedad: 84 % con más de un año, 67 % con más de 2, 56 % con más de 3, 47 % con más de 4, 39 % con más de 5 y hasta el 10 % a partir de 12 años."),
                               ("¿Qué coches se deprecian menos?", "Los modelos con mucha demanda en el mercado de ocasión, con mantenimiento al día, pocos kilómetros, colores neutros y etiqueta ECO o C con motor fiable. Los que más pierden suelen ser los de precio alto, los de poca demanda y los que quedan desfasados tecnológicamente pronto.")]
        _l[6] = _l[6].replace("function calc(){", "function calc(){const tp=document.getElementById('tp');if(tp&&tp.value){const q=tp.value.split(',');document.getElementById('r1').value=q[0];document.getElementById('r2').value=q[1];}", 1) + "\ndocument.getElementById('tp').addEventListener('change',()=>calc());['r1','r2'].forEach(i=>document.getElementById(i).addEventListener('input',()=>{document.getElementById('tp').value='';}));document.querySelectorAll('#pv,#n,#r1,#r2').forEach(x=>x.addEventListener('input',()=>calc()));"
        P[_k] = tuple(_l)
S['home_intro'] = S['home_intro'].replace('<a href="distancia-frenado.html">Frenado con hielo</a>', '<a href="distancia-frenado.html">Frenado con hielo</a><a href="autonomia-coche-electrico-invierno.html">Eléctrico en invierno</a>', 1)

# --- Nueva (27/11/2026, 13:23): calculadora de anticongelante: proporción con agua, temperatura de protección y litros a cambiar ---
S['tools'].insert(6, ("calculadora-anticongelante", "Calculadora de anticongelante", "Qué proporción de anticongelante y agua necesitas para tu temperatura mínima y cuántos litros cambiar.", "Anticongelante"))
S['aff']["calculadora-anticongelante"] = amz("anticongelante concentrado", "Anticongelante concentrado") + amz("densimetro anticongelante refractometro", "Refractómetros y densímetros de anticongelante") + amz("embudo llenado radiador coche", "Embudos para llenar el radiador")
P.append(("calculadora-anticongelante", "Calculadora de anticongelante: proporción con agua y litros para tu coche | CocheCuentas",
"Calcula cuánto anticongelante y cuánta agua echar al radiador para proteger tu coche hasta -15, -25 o -35 °C, y cuántos litros vaciar si ya tiene mezcla. Tabla de proporciones y punto de congelación.",
"""<p class="lead">Pon la capacidad del circuito de refrigeración, la concentración que tiene ahora y la temperatura más baja que quieres soportar. Verás qué mezcla necesitas, cuántos litros vaciar y cuánto anticongelante comprar.</p>
<div class="card"><div class="row"><div><label for="cap">Capacidad del circuito (litros)</label><input id="cap" inputmode="decimal" value="6"></div>
<div><label for="tm">Temperatura mínima a proteger</label><select id="tm"><option value="-10">-10 °C (costa, clima suave)</option><option value="-15">-15 °C</option><option value="-20">-20 °C</option><option value="-25" selected>-25 °C (interior y montaña)</option><option value="-30">-30 °C</option><option value="-35">-35 °C (alta montaña)</option></select></div>
<div><label for="c0">Concentración actual del circuito (%)</label><input id="c0" inputmode="decimal" value="20"></div>
<div><label for="cp">Concentración del producto que añades (%)</label><select id="cp"><option value="100">Concentrado puro (100 %)</option><option value="50">Listo para usar al 50 %</option><option value="30">Listo para usar al 30 %</option></select></div></div>
<button onclick="calc()">Calcular mezcla</button><div class="res" id="r" aria-live="polite"></div></div>
<p class="note">La capacidad del circuito viene en el manual del coche (en un turismo suele estar entre 5 y 9 litros). La concentración actual se mide con un densímetro o un refractómetro de anticongelante; si solo lleva agua, pon 0. Usa siempre el tipo de refrigerante que indica el fabricante.</p>
<h2>Tabla de proporción anticongelante-agua</h2><p>El anticongelante para coches es casi siempre a base de <b>etilenglicol</b>. Mezclado con agua baja el punto de congelación de la mezcla; estos son los valores aproximados para mezclas en volumen:</p>
<table><tr><th>Anticongelante</th><th>Agua</th><th>Protege hasta</th><th>En 6 litros</th></tr>
<tr><td>20 %</td><td>80 %</td><td>-9 °C</td><td>1,2 l + 4,8 l de agua</td></tr><tr><td>30 %</td><td>70 %</td><td>-15 °C</td><td>1,8 l + 4,2 l</td></tr>
<tr><td>40 %</td><td>60 %</td><td>-24 °C</td><td>2,4 l + 3,6 l</td></tr><tr><td>50 %</td><td>50 %</td><td>-37 °C</td><td>3 l + 3 l</td></tr><tr><td>60 %</td><td>40 %</td><td>-52 °C</td><td>3,6 l + 2,4 l</td></tr></table>
<p class="note">Valores orientativos del etilenglicol en agua. Mira la tabla de la etiqueta de tu producto: los refrigerantes con propilenglicol protegen algo menos con la misma proporción.</p>
<h2>Cómo calculamos los litros a cambiar</h2><p>Si el circuito ya tiene algo de anticongelante, no hace falta vaciarlo entero: basta con sacar una parte y sustituirla por concentrado. Con <b>V</b> litros en el circuito, una concentración actual <b>c₀</b>, la deseada <b>c₁</b> y un producto de concentración <b>c<sub>p</sub></b>, los litros a vaciar y reponer son:</p>
<p><b>litros = V × (c₁ − c₀) ÷ (c<sub>p</sub> − c₀)</b></p>
<p><b>Ejemplo:</b> un circuito de 6 litros que protege hasta unos -9 °C (20 %) y quieres llegar a -25 °C (41 %). Vacías 6 × (0,41 − 0,20) ÷ (1 − 0,20) = <b>1,6 litros</b> y añades 1,6 litros de anticongelante concentrado. Con un producto ya mezclado al 50 % tendrías que cambiar 4,2 litros, casi todo el circuito: por eso, para subir mucho la protección, compensa el concentrado.</p>
<h2>Consejos antes de la ola de frío</h2><ul><li><b>No pases del 60 %</b>: con más anticongelante la mezcla vuelve a congelar antes y refrigera peor el motor. Entre el 33 % y el 50 % es lo recomendable en España.</li><li><b>Usa agua destilada o desmineralizada</b> para mezclar, no del grifo: la cal y las sales dañan el circuito.</li><li><b>No mezcles tipos distintos</b> (por ejemplo, orgánicos e inorgánicos): pueden formar lodos. El color no es una norma fiable; guíate por la especificación del manual.</li><li>Rellena siempre con el <b>motor frío</b> y hasta la marca entre MIN y MAX del vaso de expansión.</li><li>El refrigerante también pierde sus aditivos anticorrosión con los años: la mayoría de fabricantes piden cambiarlo cada 4-5 años o entre 60.000 y 150.000 km.</li></ul>
<p>Si vas a viajar por carreteras con nieve o hielo, mira también cuánto aumenta la <a href="distancia-frenado.html">distancia de frenado con hielo</a>, qué <a href="equivalencia-neumaticos.html">neumáticos de invierno y cadenas</a> te sirven y cuánto te cuesta el <a href="coste-viaje-coche.html">combustible del viaje</a>. Si tu coche es eléctrico, calcula su <a href="autonomia-coche-electrico-invierno.html">autonomía con frío</a>.</p>""",
[("¿Qué proporción de anticongelante y agua hay que echar?", "En España lo habitual es entre un 33 % y un 50 % de anticongelante. Al 33 % protege hasta unos -18 °C, suficiente para la mayoría de zonas; al 50 %, hasta unos -37 °C, para montaña y zonas muy frías. Nunca más del 60 %."),
 ("¿Cuántos litros de anticongelante lleva un coche?", "El circuito de refrigeración de un turismo suele tener entre 5 y 9 litros (mira el manual). Para una mezcla al 50 % en 6 litros necesitas 3 litros de concentrado y 3 de agua destilada."),
 ("¿Puedo echar solo agua al radiador?", "Solo en una emergencia y por poco tiempo. El agua sola se congela a 0 °C, puede reventar el radiador o el bloque y no protege contra la corrosión. Después hay que restablecer la proporción de anticongelante."),
 ("¿Cómo sé qué concentración tiene mi refrigerante?", "Con un densímetro de bolas o un refractómetro, que cuestan pocos euros y miden la temperatura de protección en segundos. En el taller lo comprueban gratis en muchas revisiones de invierno.")],
"Calculadora de anticongelante",
"""const TB=[[0,0],[10,-4],[20,-9],[30,-15],[40,-24],[50,-37],[60,-52]];
function pc(c){c=Math.max(0,Math.min(60,c));for(let i=1;i<TB.length;i++)if(c<=TB[i][0]){const a=TB[i-1],b=TB[i];return a[1]+(b[1]-a[1])*(c-a[0])/(b[0]-a[0]);}return -52;}
function cn(t){for(let i=1;i<TB.length;i++)if(t>=TB[i][1]){const a=TB[i-1],b=TB[i];return a[0]+(b[0]-a[0])*(t-a[1])/(b[1]-a[1]);}return 60;}
function calc(){const V=v('cap'),t=+document.getElementById('tm').value,c0=Math.max(0,Math.min(100,v('c0'))),cp=+document.getElementById('cp').value,c1=Math.ceil(cn(t));
if(V<=0){show('r','Escribe la capacidad del circuito.');return;}
let h='Mezcla necesaria:<b class="big">'+c1+' % de anticongelante</b>Protege hasta unos '+nf(pc(c1),0)+' °C. Ahora tu circuito protege hasta unos '+nf(pc(c0),0)+' °C.';
if(c0>=c1)h+='<br><b>No necesitas añadir nada</b>: tu mezcla actual ya protege hasta esa temperatura. Si te falta líquido, rellena con mezcla al '+c1+' %.';
else if(cp<=c1)h+='<br>Con un producto al '+cp+' % no puedes llegar al '+c1+' %: necesitas anticongelante más concentrado.';
else{const x=V*(c1-c0)/(cp-c0);h+='<br>Vacía <b>'+nf(x,1)+' litros</b> del circuito y añade <b>'+nf(x,1)+' litros</b> de anticongelante '+(cp==100?'concentrado':'al '+cp+' %')+'.';}
const pure=V*c1/100;h+='<br>Si vacías y rellenas todo el circuito: <b>'+nf(pure,1)+' l de concentrado + '+nf(V-pure,1)+' l de agua destilada</b>.';
show('r',h);}
calc();"""))
for _k, _t in enumerate(P):
    if _t[0] in ("distancia-frenado", "autonomia-coche-electrico-invierno", "equivalencia-neumaticos"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>Antes de las heladas, comprueba también que el refrigerante aguanta el frío de tu zona con la <a href="calculadora-anticongelante.html">calculadora de anticongelante</a>: proporción con agua y litros a cambiar.</p>'
        P[_k] = tuple(_l)
S['home_intro'] = S['home_intro'].replace('<a href="autonomia-coche-electrico-invierno.html">Eléctrico en invierno</a>', '<a href="calculadora-anticongelante.html">Anticongelante</a>', 1)

# --- Mejora (27/11/2026, 13:23): financiación de coche con ejemplo, tabla de cuotas por cada 10.000 €, multiopción y más FAQ ---
for _k, _t in enumerate(P):
    if _t[0] == "cuota-financiacion-coche":
        _l = list(_t)
        _l[1] = "Calculadora de financiación de coche: cuota mensual, TAE e intereses | CocheCuentas"
        _l[2] = "Calcula la cuota mensual al financiar un coche, la TAE real con comisión de apertura y cuánto pagas de intereses. Tabla de cuotas por cada 10.000 € a 3, 4, 5 y 7 años y financiación con cuota final."
        _l[3] = _l[3].replace('<p class="lead">Calcula la cuota y lo que pagarás en total al financiar tu coche.</p>',
            '<p class="lead">Pon el precio, la entrada, el interés (TIN) y el plazo que te ofrecen. Te mostramos la cuota mensual, la TAE real con la comisión de apertura y cuánto pagas en intereses, también si es una financiación con cuota final.</p>', 1)
        _l[3] = _l[3] + """<p><b>Ejemplo:</b> un coche de 20.000 € con 4.000 € de entrada, financiado a 60 meses al 8,5 % TIN con un 3 % de comisión de apertura. Financias 16.000 € y pagas <b>328,26 € al mes</b>; en intereses se van 3.696 € y la comisión suma 480 € más. La TAE resultante sube al <b>10,3 %</b>, casi dos puntos más que el 8,5 % anunciado.</p>
<h2>Cuota por cada 10.000 € financiados</h2><p>Para hacerte una idea rápida, multiplica por el número de decenas de miles que vas a financiar. Cuota mensual y, entre paréntesis, intereses totales (sin comisiones):</p>
<table><tr><th>TIN</th><th>36 meses</th><th>48 meses</th><th>60 meses</th><th>84 meses</th></tr>
<tr><td>5 %</td><td>299,71 € (790 €)</td><td>230,29 € (1.054 €)</td><td>188,71 € (1.323 €)</td><td>141,34 € (1.872 €)</td></tr>
<tr><td>7 %</td><td>308,77 € (1.116 €)</td><td>239,46 € (1.494 €)</td><td>198,01 € (1.881 €)</td><td>150,93 € (2.678 €)</td></tr>
<tr><td>9 %</td><td>318,00 € (1.448 €)</td><td>248,85 € (1.945 €)</td><td>207,58 € (2.455 €)</td><td>160,89 € (3.515 €)</td></tr>
<tr><td>11 %</td><td>327,39 € (1.786 €)</td><td>258,46 € (2.406 €)</td><td>217,42 € (3.045 €)</td><td>171,22 € (4.383 €)</td></tr></table>
<p>Alargar el plazo baja la cuota, pero encarece mucho el total: a 7 años pagas más del doble de intereses que a 3. Y el coche se deprecia mientras tanto; mira <a href="depreciacion-coche.html">cuánto valdrá dentro de unos años</a> para no deber más de lo que vale.</p>
<h2>Financiación con cuota final (multiopción)</h2><p>En estas ofertas una parte del precio, el <b>valor futuro garantizado</b>, se deja para el final. Las cuotas son más bajas porque solo amortizas la diferencia, pero pagas intereses sobre todo el importe durante todo el plazo. Al terminar puedes pagar la cuota final (o refinanciarla), devolver el coche si cumple los kilómetros y el estado pactados o cambiarlo por otro. Escribe esa cuota final en la calculadora para ver la TAE real y compárala con un <a href="renting-vs-compra.html">renting</a> o con la financiación clásica.</p>
<p>Al coste de la cuota súmale el seguro, el <a href="impuesto-circulacion.html">impuesto de circulación</a> y el mantenimiento: calcula el total en <a href="coste-anual-coche.html">cuánto cuesta mantener un coche al año</a>.</p>"""
        _l[4] = list(_l[4]) + [("¿Cuánto pago al mes por financiar 20.000 €?", "Depende del interés y el plazo. A 5 años (60 meses) y un 7 % TIN son unos 396 € al mes; al 9 %, unos 415 €. A 7 años la cuota baja a unos 302 € al 7 %, pero pagas casi 5.400 € de intereses."),
                               ("¿Puedo amortizar antes la financiación del coche?", "Sí. La ley de crédito al consumo permite devolverlo antes en cualquier momento; la entidad puede cobrar una compensación de hasta el 1 % de lo que amortizas si queda más de un año, o del 0,5 % si queda menos. Revisa también si perder un descuento por financiar te obliga a devolverlo.")]
        P[_k] = tuple(_l)

# --- Nueva (27/11/2026, 21:23): tiempo de viaje en coche con paradas cada 2 h o 200 km (recomendación DGT), hora de llegada y combustible con carb/index.json ---
S['tools'].insert(4, ("tiempo-viaje-coche", "Tiempo de viaje en coche con paradas", "Hora de llegada con descansos cada 2 horas o 200 km, parada para comer y gasolina del viaje.", "Tiempo de viaje"))
S['aff']["tiempo-viaje-coche"] = amz("soporte movil coche rejilla", "Soportes de móvil para el coche") + amz("cargador usb c coche", "Cargadores de coche USB-C") + amz("kit emergencia coche invierno", "Kit de invierno para el coche")
P.append(("tiempo-viaje-coche", "Calculadora de tiempo de viaje en coche con paradas: hora de llegada | CocheCuentas",
"Calcula cuánto se tarda en coche con las paradas para descansar cada 2 horas o 200 km que recomienda la DGT, la parada para comer, la hora de llegada y la gasolina del viaje. Ideal para los viajes de Navidad.",
"""<p class="lead">Pon los kilómetros, la hora de salida y por dónde vas. Calculamos a qué hora llegas contando las paradas para descansar cada 2 horas o 200 km, dónde te toca parar y cuánto gastas en combustible.</p>
<div class="card"><div class="row"><div><label for="km">Distancia (km)</label><input id="km" inputmode="numeric" value="500"></div>
<div><label for="hs">Hora de salida</label><input id="hs" type="time" value="08:00"></div>
<div><label for="vi">Tipo de recorrido</label><select id="vi"><option value="100" selected>Casi todo autovía o autopista</option><option value="85">Mezcla de autovía y carretera</option><option value="70">Carretera convencional</option><option value="">Escribo yo la velocidad media</option></select></div>
<div><label for="vm">Velocidad media real (km/h)</label><input id="vm" inputmode="decimal" value="100"></div>
<div><label for="cd">Parar como mucho cada (horas)</label><input id="cd" inputmode="decimal" value="2"></div>
<div><label for="pm">Minutos de cada parada</label><input id="pm" inputmode="numeric" value="20"></div>
<div><label for="c">Consumo (L/100 km)</label><input id="c" inputmode="decimal" value="6,5"></div>
<div><label for="cb">Combustible</label><select id="cb" onchange="pz()"><option value="g95">Gasolina 95</option><option value="gA">Diésel (gasóleo A)</option><option value="glp">GLP (autogás)</option></select></div>
<div><label for="p">Precio del litro (€)</label><input id="p" inputmode="decimal" value="1,55"></div>
<div><label for="pj">Peajes (€, opcional)</label><input id="pj" inputmode="decimal" value="0"></div></div>
<label class="chk"><input type="checkbox" id="co" checked><span>Parar una hora para comer si una parada cae entre las 13:00 y las 15:30</span></label>
<p class="note" id="pn">Precio del litro: escribe el de tu gasolinera.</p>
<button onclick="calc()">Calcular hora de llegada</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>Cómo calculamos el tiempo de viaje</h2><p><b>Tiempo al volante</b> = distancia ÷ velocidad media real. La velocidad media no es la máxima: por autovía, con adelantamientos, travesías, obras y algún atasco a la salida de las ciudades, lo normal es ir a una media de 90-105 km/h; por carretera convencional, a 65-75 km/h. Después sumamos las paradas: la DGT recomienda <b>descansar cada dos horas o cada 200 km</b>, lo que llegue antes, unos 20-30 minutos, para estirar las piernas, beber agua y tomar algo ligero. Si una parada cae a la hora de comer, la alargamos a una hora.</p>
<p><b>Ejemplo:</b> 500 km por autovía saliendo a las 8:00 a 100 km/h de media son 5 horas al volante. Paras a las 10:00 (km 200) y a las 12:20 (km 400), 20 minutos cada vez, y llegas a las <b>13:40</b>: 5 h 40 min de viaje. Con 6,5 L/100 km y el litro a 1,55 €, el combustible cuesta unos 50 €.</p>
<table><tr><th>Trayecto</th><th>Km aprox.</th><th>Al volante</th><th>Con paradas</th><th>Gasolina*</th></tr>
<tr><td>Barcelona–Valencia</td><td>350</td><td>3 h 30 min</td><td>3 h 50 min</td><td>35 €</td></tr>
<tr><td>Madrid–Valencia</td><td>355</td><td>3 h 33 min</td><td>3 h 53 min</td><td>36 €</td></tr>
<tr><td>Madrid–Bilbao</td><td>400</td><td>4 h</td><td>4 h 20 min</td><td>40 €</td></tr>
<tr><td>Madrid–Sevilla / Madrid–Málaga</td><td>530</td><td>5 h 18 min</td><td>5 h 58 min</td><td>53 €</td></tr>
<tr><td>Madrid–A Coruña</td><td>590</td><td>5 h 54 min</td><td>6 h 34 min</td><td>59 €</td></tr>
<tr><td>Madrid–Barcelona</td><td>620</td><td>6 h 12 min</td><td>7 h 12 min</td><td>62 €</td></tr></table>
<p class="note">* A 100 km/h de media por autovía, paradas de 20 minutos cada 2 horas o 200 km y un coche que gasta 6,5 L/100 km con el litro a 1,55 €. Distancias orientativas por la ruta más habitual.</p>
<h2>Consejos para un viaje largo en invierno</h2><ul><li><b>Duerme bien la noche anterior</b> y evita salir después de una jornada de trabajo: el cansancio y el sueño están detrás de muchos accidentes en carretera.</li><li>Si viajáis dos conductores, <b>turnaos en cada parada</b>. Aun así, no hagáis más de 8-9 horas de coche en un día si podéis evitarlo.</li><li>En invierno anochece pronto: sal temprano para hacer la mayor parte del viaje con luz y consulta el estado de las carreteras y la previsión de nieve antes de salir.</li><li>Comidas ligeras y <b>nada de alcohol</b>: comprueba con la <a href="calculadora-alcoholemia.html">calculadora de alcoholemia</a> por qué ni una copa en la comida compensa.</li><li>Revisa presiones, líquido limpiaparabrisas y <a href="calculadora-anticongelante.html">anticongelante</a>, y lleva cadenas o calcetines si vas a zonas de montaña.</li></ul>
<p>Calcula el gasto exacto con peajes y entre varios en el <a href="coste-viaje-coche.html">coste de un viaje en coche</a>, busca dónde repostar en las <a href="gasolineras-baratas.html">gasolineras más baratas cerca de ti</a> y, si vas en eléctrico, mira cuántas paradas para cargar necesitas con la <a href="autonomia-coche-electrico-invierno.html">autonomía del eléctrico en invierno</a>.</p>""",
[("¿Cada cuánto hay que parar a descansar conduciendo?", "La DGT recomienda parar cada dos horas o cada 200 kilómetros, lo que llegue antes, y descansar unos 20-30 minutos. Si notas sueño, bostezos o te cuesta mantener el carril, para antes: el café solo ayuda un rato."),
 ("¿Cómo se calcula el tiempo de un viaje en coche?", "Divide los kilómetros entre la velocidad media real (unos 100 km/h por autovía, 70 por carretera convencional) y suma las paradas. 500 km por autovía son unas 5 horas al volante y unas 5 h 40 min con dos paradas de 20 minutos."),
 ("¿Cuántas horas seguidas se puede conducir en un coche particular?", "Para coches particulares no hay un límite legal de horas como el de camiones y autobuses, pero conducir cansado es peligroso y puede sancionarse si afecta a la conducción. Lo recomendable es parar cada dos horas y no pasar de 8-9 horas al volante en un día."),
 ("¿A qué velocidad media se va por autovía?", "Aunque el límite sea 120 km/h, la media real de un viaje largo por autovía suele estar entre 90 y 105 km/h por la salida de las ciudades, obras, camiones y tráfico. Por eso los navegadores calculan algo más de una hora por cada 100 km.")],
"Calculadora de tiempo de viaje en coche con paradas",
"""let MED=null;function pz(){const k=document.getElementById('cb').value;if(MED&&MED[k])document.getElementById('p').value=MED[k].toFixed(3).replace('.',',');calc();}
function hm(m){m=Math.round(m);const h=Math.floor(m/60),x=m%60;return h+' h'+(x?' '+x+' min':'');}
function clk(t){t=Math.round(t);const dd=Math.floor(t/1440),r=((t%1440)+1440)%1440;return String(Math.floor(r/60)).padStart(2,'0')+':'+String(r%60).padStart(2,'0')+(dd>0?' (+'+dd+' día'+(dd>1?'s':'')+')':'');}
document.getElementById('vi').addEventListener('change',()=>{const x=document.getElementById('vi').value;if(x)document.getElementById('vm').value=x;calc();});
function calc(){const km=v('km'),vm=v('vm'),cd=Math.max(0.5,v('cd')),pm=Math.max(0,v('pm')),co=document.getElementById('co').checked,s=(document.getElementById('hs').value||'08:00').split(':').map(Number),t0=(s[0]||0)*60+(s[1]||0);
if(km<=0||vm<=0){show('r','Escribe la distancia y la velocidad media.');return;}
const dr=km/vm*60,sg=Math.min(cd*60,200/vm*60),n=Math.max(0,Math.ceil(dr/sg-1e-9)-1);let t=t0,st=0,lu=false,rows='';
for(let i=1;i<=n;i++){t+=sg;const loc=((Math.round(t)%1440)+1440)%1440;let du=pm;if(co&&!lu&&loc>=780&&loc<=930){du=Math.max(pm,60);lu=true;}
rows+='<tr><td>Parada '+i+(du>pm?' (comida)':'')+'</td><td>km '+nf(vm*sg*i/60,0)+'</td><td>'+clk(t)+'</td><td>'+du+' min</td></tr>';t+=du;st+=du;}
const ar=t0+dr+st,l=km*v('c')/100,cf=l*v('p'),pj=v('pj'),la=((Math.round(ar)%1440)+1440)%1440;
let h='Hora de llegada:<b class="big">'+clk(ar)+'</b>Tiempo al volante: <b>'+hm(dr)+'</b> · Paradas: <b>'+n+'</b> ('+hm(st)+') · Viaje total: <b>'+hm(dr+st)+'</b><br>Combustible: '+nf(l,1)+' litros, <b>'+eur(cf)+'</b>'+(pj>0?' · Con peajes: <b>'+eur(cf+pj)+'</b>':'');
if(n)h+='<table><tr><th>Parada</th><th>Dónde</th><th>Hora</th><th>Descanso</th></tr>'+rows+'</table>';
if(dr>540)h+='<br><b>Son más de 9 horas al volante:</b> si podéis, turnaos entre conductores o dividid el viaje en dos días.';
else if(la>=1320||la<360)h+='<br>Llegas de noche: valora salir antes, porque de noche se ve peor y el sueño aprieta más.';
show('r',h);}
document.querySelectorAll('.card input').forEach(x=>x.addEventListener(x.type=='checkbox'?'change':'input',()=>calc()));
fetch('carb/index.json').then(r=>r.json()).then(j=>{if(!j.medias)return;MED=j.medias;document.getElementById('pn').innerHTML='Precio: media de las gasolineras de España según el Ministerio para la Transición Ecológica ('+(j.fecha||'').split(' ')[0]+'). Busca la más barata de tu ruta en <a href="gasolineras-baratas.html">gasolineras baratas</a>.';pz();}).catch(()=>{});
calc();"""))
for _k, _t in enumerate(P):
    if _t[0] in ("coste-viaje-coche", "autonomia-coche-electrico-invierno", "calculadora-alcoholemia"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿Te vas de viaje largo? Calcula a qué hora llegas con las paradas cada 2 horas o 200 km que recomienda la DGT en el <a href="tiempo-viaje-coche.html">tiempo de viaje en coche con paradas</a>.</p>'
        P[_k] = tuple(_l)
S['home_intro'] = S['home_intro'].replace('<a href="distancia-frenado.html">Frenado con hielo</a>', '<a href="tiempo-viaje-coche.html">Tiempo de viaje</a>', 1)

# --- Mejora (27/11/2026, 21:23): coste por km con precio medio del Ministerio (carb/index.json), coste total por km, tabla y kilometraje de empresa (0,26 €/km) ---
for _k, _t in enumerate(P):
    if _t[0] == "coste-por-km":
        _l = list(_t)
        _l[1] = "Cuánto cuesta un km en coche: calculadora de coste por kilómetro | CocheCuentas"
        _l[2] = "Calcula cuánto te cuesta cada kilómetro en coche con gasolina, diésel o GLP al precio medio de hoy: en combustible y en total con seguro, mantenimiento y depreciación. Con tabla por consumo y el kilometraje de empresa a 0,26 €/km."
        _l[3] = """<p class="lead">Pon el consumo de tu coche y los kilómetros que haces. Con el precio medio del combustible de hoy sabrás lo que cuesta cada kilómetro en combustible y, si quieres, en total sumando el resto de gastos del coche.</p>
<div class="card"><div class="row"><div><label for="c">Consumo (L/100 km)</label><input id="c" inputmode="decimal" value="6,5"></div>
<div><label for="cb">Combustible</label><select id="cb" onchange="pz()"><option value="g95">Gasolina 95</option><option value="gA">Diésel (gasóleo A)</option><option value="glp">GLP (autogás)</option></select></div>
<div><label for="p">Precio del litro (€)</label><input id="p" inputmode="decimal" value="1,55"></div>
<div><label for="k">Kilómetros al año</label><input id="k" inputmode="numeric" value="15000"></div>
<div><label for="fx">Otros gastos al año (€): seguro, impuesto, ITV, taller, aparcamiento</label><input id="fx" inputmode="numeric" value="1200"></div>
<div><label for="dp">Pérdida de valor al año (€, opcional)</label><input id="dp" inputmode="numeric" value="1500"></div></div>
<p class="note" id="pn">Precio del litro: escribe el de tu gasolinera.</p>
<button onclick="calc()">Calcular</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>Cómo se calcula el coste por kilómetro</h2><p><b>Combustible por km</b> = consumo ÷ 100 × precio del litro. Si tu coche gasta 6,5 litros a los 100 km y el litro cuesta 1,55 €, cada kilómetro te sale a unos <b>0,10 €</b> de combustible. El consumo real suele ser entre un 10 % y un 25 % mayor que el homologado, sobre todo en ciudad y en invierno, así que usa el que marca tu ordenador de a bordo o calcúlalo con la <a href="consumo-real-coche.html">calculadora de consumo real</a>.</p>
<p><b>Coste total por km</b> = (combustible del año + gastos fijos + pérdida de valor) ÷ km al año. Los gastos fijos se pagan aunque no muevas el coche, por eso cuantos menos kilómetros haces, más caro sale cada uno. Con 15.000 km al año, 1.200 € de gastos fijos y 1.500 € de depreciación, el coche del ejemplo cuesta unos <b>0,28 € por km</b>.</p>
<table><tr><th>Consumo</th><th>A 1,45 €/L</th><th>A 1,55 €/L</th><th>A 1,65 €/L</th><th>Al año (15.000 km a 1,55 €)</th></tr>
<tr><td>4,5 L/100 km</td><td>0,065 €</td><td>0,070 €</td><td>0,074 €</td><td>1.046 €</td></tr>
<tr><td>5,5 L/100 km</td><td>0,080 €</td><td>0,085 €</td><td>0,091 €</td><td>1.279 €</td></tr>
<tr><td>6,5 L/100 km</td><td>0,094 €</td><td>0,101 €</td><td>0,107 €</td><td>1.511 €</td></tr>
<tr><td>8 L/100 km</td><td>0,116 €</td><td>0,124 €</td><td>0,132 €</td><td>1.860 €</td></tr>
<tr><td>10 L/100 km</td><td>0,145 €</td><td>0,155 €</td><td>0,165 €</td><td>2.325 €</td></tr></table>
<h2>Kilometraje de empresa: 0,26 € por km</h2><p>Si usas tu coche para trabajar, la empresa puede pagarte <b>hasta 0,26 € por kilómetro</b> sin que tributen en el IRPF (más peajes y aparcamiento justificados), según la Orden HFP/792/2023. Lo que te paguen por encima tributa como salario. Compara esa cifra con tu coste por km total: con un coche que gasta poco y muchos kilómetros al año, 0,26 € cubre de sobra el combustible, pero no siempre el desgaste completo del coche.</p>
<h2>Trucos para gastar menos</h2><ul><li>Revisa la presión de los neumáticos cada mes: con poca presión el consumo sube.</li><li>Conduce en marchas largas, anticipa las frenadas y no pases de 110-120 km/h: a partir de ahí el consumo se dispara.</li><li>Quita la baca o el cofre si no lo usas.</li><li>Compara precios: entre gasolineras de la misma zona puede haber más de 15 céntimos por litro de diferencia. Míralo en las <a href="gasolineras-baratas.html">gasolineras más baratas cerca de ti</a>.</li></ul>
<p>Para un viaje concreto usa el <a href="coste-viaje-coche.html">coste de un viaje en coche</a>; para todos los gastos del año, <a href="coste-anual-coche.html">cuánto cuesta mantener un coche</a>, y si dudas entre motores, el <a href="electrico-vs-gasolina.html">comparador eléctrico vs gasolina</a>.</p>"""
        _l[4] = [("¿Cuánto cuesta un kilómetro en coche?", "Solo en combustible, un turismo de gasolina que gasta 6,5 L/100 km con el litro a 1,55 € cuesta unos 0,10 € por km. Contando seguro, impuestos, mantenimiento y depreciación, el coste total suele estar entre 0,25 y 0,45 € por km según el coche y los km que hagas."),
                 ("¿Cuánto paga la empresa por kilómetro en 2026?", "Hasta 0,26 € por km están exentos de IRPF si usas tu coche para la empresa (Orden HFP/792/2023), más peajes y aparcamiento justificados. La empresa o el convenio pueden pagar más, pero el exceso tributa."),
                 ("¿Qué sale más barato por km, gasolina o diésel?", "El diésel suele gastar 1-1,5 litros menos a los 100 km, así que por km sale algo más barato en combustible, pero el coche cuesta más y su mantenimiento es más caro. Compensa si haces muchos kilómetros al año, sobre todo por carretera."),
                 ("¿Cómo sé el consumo real de mi coche?", "Llena el depósito, pon el parcial a cero y, en el siguiente repostaje, divide los litros repostados entre los km recorridos y multiplica por 100.")]
        _l[5] = "Calculadora de coste por kilómetro"
        _l[6] = """let MED=null;function pz(){const k=document.getElementById('cb').value;if(MED&&MED[k])document.getElementById('p').value=MED[k].toFixed(3).replace('.',',');calc();}
function calc(){const c=v('c'),p=v('p'),k=v('k'),km=c/100*p,fx=v('fx'),dp=v('dp');
if(c<=0||p<=0){show('r','Escribe el consumo y el precio del litro.');return;}
let h='Combustible por km:<b class="big">'+nf(km,3)+' €</b>Al mes: <b>'+eur(km*k/12)+'</b> · Al año: <b>'+eur(km*k)+'</b> · Litros al año: '+nf(c/100*k,0)+' · Cada 100 km: '+eur(km*100);
if(k>0&&(fx>0||dp>0)){const tot=km*k+fx+dp;h+='<br>Coste total por km (con gastos fijos y depreciación): <b>'+nf(tot/k,3)+' €</b> · '+eur(tot)+' al año, '+eur(tot/12)+' al mes';}
h+='<br>Kilometraje de empresa exento (0,26 €/km): '+(km<0.26?'cubre tu combustible y te deja '+nf(0.26-km,3)+' € por km para el resto de gastos.':'no llega a cubrir tu combustible.');
show('r',h);}
document.querySelectorAll('.card input').forEach(x=>x.addEventListener('input',()=>calc()));
fetch('carb/index.json').then(r=>r.json()).then(j=>{if(!j.medias)return;MED=j.medias;document.getElementById('pn').innerHTML='Precio: media de las gasolineras de España según el Ministerio para la Transición Ecológica ('+(j.fecha||'').split(' ')[0]+'). Si repostas en otra, escribe tu precio.';pz();}).catch(()=>{});
calc();"""
        P[_k] = tuple(_l)

# --- Nueva (28/11/2026, 6:23): cuándo cambiar los neumáticos: fecha DOT (semana y año), edad (ETRTO: no más de 10 años), km que les quedan hasta 1,6 mm (mínimo legal) y 3 mm ---
S['tools'].insert(8, ("cuando-cambiar-neumaticos", "¿Cuándo cambiar los neumáticos?", "Lee la fecha DOT, la edad de tus ruedas y los km que les quedan hasta el mínimo legal de 1,6 mm.", "Neumáticos"))
S['aff']["cuando-cambiar-neumaticos"] = amz("medidor profundidad dibujo neumatico", "Medidores de dibujo del neumático") + amz("neumaticos all season", "Neumáticos all season (todo tiempo)") + amz("compresor aire coche portatil", "Compresores portátiles") + amz("cadenas nieve textiles coche", "Cadenas de nieve textiles")
P.append(("cuando-cambiar-neumaticos", "¿Cuándo cambiar los neumáticos? Fecha DOT, edad y km que les quedan | CocheCuentas",
"Escribe las 4 cifras del código DOT y la profundidad del dibujo: verás la fecha de fabricación del neumático, su edad y cuántos km y meses le quedan hasta el mínimo legal de 1,6 mm y hasta los 3 mm recomendados en invierno.",
"""<p class="lead">Mira el flanco de la rueda: las 4 cifras dentro de un óvalo al final del código DOT son la semana y el año de fabricación. Escríbelas junto a la profundidad del dibujo y te mostramos cuántos años tiene el neumático y cuántos kilómetros le quedan.</p>
<div class="card"><div class="row"><div><label for="dot">Fecha DOT (4 cifras)</label><input id="dot" inputmode="numeric" maxlength="4" value="2321" style="font-size:1.3rem;letter-spacing:3px;text-align:center"></div>
<div><label for="pa">Profundidad actual del dibujo (mm)</label><input id="pa" inputmode="decimal" value="4,5"></div>
<div><label for="pn0">Profundidad cuando eran nuevos (mm)</label><input id="pn0" inputmode="decimal" value="8"></div>
<div><label for="kh">Km recorridos con estos neumáticos</label><input id="kh" inputmode="numeric" value="30000"></div>
<div><label for="ka">Km que haces al año</label><input id="ka" inputmode="numeric" value="12000"></div>
<div><label for="ti">Tipo de neumático</label><select id="ti"><option value="v">Verano (el normal)</option><option value="a">All season o todo tiempo</option><option value="i">Invierno</option></select></div></div>
<button onclick="calc()">Ver estado de mis neumáticos</button><div class="res" id="r" aria-live="polite"></div></div>
<p class="note">La profundidad se mide en las ranuras principales con un medidor de dibujo (cuesta pocos euros) o con los testigos de desgaste: unos tacos dentro de las ranuras, marcados en el flanco con un triángulo o «TWI», que quedan a ras cuando el dibujo llega a 1,6 mm. Un neumático nuevo de turismo tiene unos 7-8 mm; mira el de la otra rueda del mismo eje si no lo sabes.</p>
<h2>Cómo leer la fecha DOT de un neumático</h2><p>En el flanco aparece «DOT» seguido de letras y números. Las <b>cuatro últimas cifras</b>, normalmente dentro de un óvalo, son la fecha de fabricación: las dos primeras indican la <b>semana</b> y las dos últimas el <b>año</b>. Así, <b>2321</b> significa semana 23 de 2021, es decir, primeros de junio de 2021. A veces el código completo solo está en una cara: si no lo ves, mira el flanco interior.</p>
<table><tr><th>Código</th><th>Fabricado</th></tr><tr><td>0119</td><td>Semana 1 de 2019 (principios de enero)</td></tr><tr><td>2321</td><td>Semana 23 de 2021 (principios de junio)</td></tr><tr><td>4825</td><td>Semana 48 de 2025 (finales de noviembre)</td></tr><tr><td>3 cifras, p. ej. 389</td><td>Anterior al año 2000: cámbialo</td></tr></table>
<h2>¿Cuándo hay que cambiarlos?</h2><ul><li><b>Por desgaste:</b> la profundidad mínima legal en España es de <b>1,6 mm</b> en las ranuras principales. Por debajo, la ITV sale desfavorable y circular con ellos se sanciona con multa de 200 €. Con lluvia, nieve o barro el agarre empeora mucho antes, por eso se suele recomendar cambiarlos hacia los <b>3 mm</b>, y en neumáticos de invierno hacia los <b>4 mm</b>.</li>
<li><b>Por edad:</b> los neumáticos no tienen una fecha de caducidad legal, pero la goma se endurece con los años aunque apenas se usen. La asociación europea de fabricantes (ETRTO) recomienda no pasar de <b>10 años</b> desde la fecha de fabricación, y a partir de los 5 años conviene que un profesional los revise cada año.</li>
<li><b>Por daños:</b> grietas en el flanco, bultos o chichones, cortes o desgaste irregular son motivo para cambiarlos ya, tengan los años que tengan.</li></ul>
<p><b>Ejemplo:</b> unos neumáticos DOT 2321 con 4,5 mm que empezaron con 8 mm y llevan 30.000 km se gastan unos 0,12 mm cada 1.000 km. Les quedan unos <b>12.900 km hasta los 3 mm</b> (alrededor de un año a 12.000 km/año) y unos 24.900 km hasta el mínimo legal. Tienen 5 años: toca revisarlos cada año.</p>
<h2>Consejos para que duren más</h2><ul><li>Revisa la presión una vez al mes y antes de un viaje largo, con las ruedas en frío. Con poca presión se gastan por los hombros y el consumo sube.</li><li>Rota delanteras y traseras cada 10.000 km si el fabricante lo permite: en un tracción delantera las de delante se gastan bastante más rápido.</li><li>Si solo cambias dos, monta las <b>nuevas detrás</b>: evitan que el coche se vaya de atrás en mojado.</li><li>Haz la alineación si el coche tira hacia un lado o una rueda se gasta más por un borde.</li></ul>
<p>¿Quieres montar otra medida? Comprueba si es compatible con la <a href="equivalencia-neumaticos.html">equivalencia de neumáticos</a>. Mira cuánto más necesitas para parar con hielo en la <a href="distancia-frenado.html">distancia de frenado</a> y cuándo te toca la próxima inspección con <a href="cuando-pasar-itv.html">¿cuándo me toca pasar la ITV?</a></p>""",
[("¿Cómo sé de qué año es un neumático?", "Busca en el flanco el código DOT y mira sus 4 últimas cifras: las dos primeras son la semana y las dos últimas el año de fabricación. 1824 significa semana 18 de 2024 (finales de abril o principios de mayo de 2024)."),
 ("¿Cuál es la profundidad mínima legal de los neumáticos?", "1,6 mm en las ranuras principales de la banda de rodadura. Por debajo, la ITV es desfavorable y la multa por circular con neumáticos en mal estado es de 200 €. Para lluvia y nieve se recomienda cambiarlos antes, hacia los 3 mm."),
 ("¿Cada cuántos años hay que cambiar los neumáticos?", "No hay un plazo legal. Los fabricantes europeos (ETRTO) recomiendan no usarlos más de 10 años desde su fabricación y revisarlos cada año a partir de los 5, aunque tengan dibujo de sobra."),
 ("¿Cuántos kilómetros dura un neumático?", "Depende del coche, la conducción y el neumático: en turismos suele estar entre 30.000 y 50.000 km, menos en las ruedas de tracción. La forma fiable de saberlo es medir el dibujo y calcular cuánto se gasta cada 1.000 km, como hace esta calculadora.")],
"¿Cuándo cambiar los neumáticos?",
"""function semana(w,y){const j=new Date(y,0,4),m=new Date(j);m.setDate(j.getDate()-((j.getDay()+6)%7)+(w-1)*7);return m;}
function am(m){m=Math.max(0,Math.floor(m));const a=Math.floor(m/12),r=m%12;return (a?a+' año'+(a>1?'s':''):'')+(a&&r?' y ':'')+(r||!a?r+' mes'+(r==1?'':'es'):'');}
function calc(){const raw=String(document.getElementById('dot').value).replace(/\\D/g,''),hoy=new Date();let h='',edad=null;
if(raw.length==3){h+='Código de 3 cifras: <b>fabricado antes del año 2000</b>. Tiene más de 25 años: cámbialo ya aunque parezca nuevo.<br>';edad=300;}
else if(raw.length==4){const w=+raw.slice(0,2),y=2000+ +raw.slice(2);const f=semana(w,y);
if(w<1||w>53||f>hoy)h+='Revisa las 4 cifras: <b>'+raw+'</b> no es una fecha DOT válida (semana 01-53 y un año que ya haya pasado).<br>';
else{edad=(hoy-f)/(864e5*30.4375);h+='Fabricado la <b>semana '+w+' de '+y+'</b> (hacia el '+f.toLocaleDateString('es-ES',{day:'numeric',month:'long',year:'numeric'})+')<b class="big">'+am(edad)+'</b>';
h+=edad>=120?'<b style="color:#e03131">Más de 10 años: cámbialo.</b> Es el máximo que recomiendan los fabricantes, aunque le quede dibujo.':edad>=60?'Más de 5 años: que un profesional lo revise cada año (grietas, goma endurecida, deformaciones). Máximo recomendado: 10 años, en '+new Date(f.getFullYear()+10,f.getMonth(),f.getDate()).toLocaleDateString('es-ES',{month:'long',year:'numeric'})+'.':'Edad sin problema. Máximo recomendado: 10 años desde la fabricación.';h+='<br>';}}
else h+='Escribe las 4 cifras de la fecha DOT (por ejemplo 2321) para saber la edad del neumático.<br>';
const pa=v('pa'),p0=v('pn0'),kh=v('kh'),ka=v('ka'),ti=document.getElementById('ti').value,rec=ti=='i'?4:3;
if(pa>0){if(pa<=1.6)h+='<br><b style="color:#e03131">Dibujo de '+nf(pa,1)+' mm: por debajo o en el mínimo legal (1,6 mm).</b> Cámbialo cuanto antes: no pasa la ITV y la multa es de 200 €.';
else if(p0>pa&&kh>0){const g=(p0-pa)/kh,k1=(pa-1.6)/g,k3=Math.max(0,(pa-rec)/g),mes=k=>ka>0?k/ka*12:null;
h+='<br>Desgaste: <b>'+nf(g*1000,2)+' mm cada 1.000 km</b><table><tr><th>Hasta</th><th>Km que quedan</th><th>Tiempo aprox.</th></tr>';
h+='<tr><td>'+rec+' mm (recomendado'+(ti=='i'?' en invierno':' con lluvia')+')</td><td>'+(k3>0?nf(Math.round(k3/100)*100,0)+' km':'<b>ya</b>')+'</td><td>'+(k3>0&&ka>0?am(mes(k3)):'—')+'</td></tr>';
h+='<tr><td>1,6 mm (mínimo legal)</td><td>'+nf(Math.round(k1/100)*100,0)+' km</td><td>'+(ka>0?am(mes(k1)):'—')+'</td></tr></table>';
if(edad!==null&&ka>0&&edad+mes(k1)>120)h+='Ojo: cumplirá 10 años antes de gastarse del todo, así que el límite te lo marcará la edad.';
if(pa<=rec)h+='Ya está por debajo de '+rec+' mm: con lluvia o nieve frena bastante peor. Valora cambiarlo antes del invierno.';}
else h+='<br>Dibujo: '+nf(pa,1)+' mm. Pon la profundidad que tenía nuevo y los km recorridos para calcular cuánto le queda.';}
show('r',h);}
document.querySelectorAll('.card input,.card select').forEach(x=>x.addEventListener(x.tagName=='SELECT'?'change':'input',()=>calc()));
calc();"""))
for _k, _t in enumerate(P):
    if _t[0] in ("equivalencia-neumaticos", "distancia-frenado", "cuando-pasar-itv"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿Tus ruedas aguantan otro invierno? Lee la fecha DOT y calcula los km que les quedan hasta el mínimo legal en <a href="cuando-cambiar-neumaticos.html">¿cuándo cambiar los neumáticos?</a></p>'
        P[_k] = tuple(_l)
S['home_intro'] = S['home_intro'].replace('<a href="calculadora-anticongelante.html">Anticongelante</a>', '<a href="cuando-cambiar-neumaticos.html">Neumáticos en invierno</a>', 1)

# --- Mejora (28/11/2026, 6:23): eléctrico vs gasolina o diésel con combustible a elegir (medias del Ministerio), mezcla de carga en casa y en la calle, mantenimiento e impuesto, tabla por km al año y más FAQ ---
for _k, _t in enumerate(P):
    if _t[0] == "electrico-vs-gasolina":
        _l = list(_t)
        _l[1] = "¿Coche eléctrico o de gasolina? Calculadora de ahorro al año y cuándo compensa | CocheCuentas"
        _l[2] = "¿Compensa un coche eléctrico? Calcula cuánto ahorras al año frente a uno de gasolina o diésel con el precio medio de hoy, cargando en casa o en la calle, con mantenimiento e impuesto, y en cuántos años recuperas la diferencia de precio."
        _l[3] = """<p class="lead">Compara lo que gastas al año con un coche de gasolina o diésel frente a uno eléctrico: energía (cargando en casa y en la calle), mantenimiento e impuesto de circulación. Calculamos cuánto ahorras y en cuántos años recuperas lo que cuesta de más el eléctrico.</p>
<div class="card"><div class="row"><div><label for="k">Kilómetros al año</label><input id="k" inputmode="numeric" value="15000"></div>
<div><label for="cb">Tu coche de combustión</label><select id="cb" onchange="pz()"><option value="g95">Gasolina 95</option><option value="gA">Diésel (gasóleo A)</option></select></div>
<div><label for="cc">Consumo combustión (L/100 km)</label><input id="cc" inputmode="decimal" value="6,5"></div>
<div><label for="pc">Precio del litro (€)</label><input id="pc" inputmode="decimal" value="1,55"></div>
<div><label for="ce">Consumo eléctrico (kWh/100 km)</label><input id="ce" inputmode="decimal" value="17"></div>
<div><label for="ph">Precio del kWh cargando en casa (€)</label><input id="ph" inputmode="decimal" value="0,12"></div>
<div><label for="pp">Precio del kWh en cargadores públicos (€)</label><input id="pp" inputmode="decimal" value="0,45"></div>
<div><label for="pcasa">% de cargas en casa</label><input id="pcasa" inputmode="numeric" value="85"></div>
<div><label for="mt">Ahorro en mantenimiento al año (€)</label><input id="mt" inputmode="numeric" value="250"></div>
<div><label for="iv">Ahorro en impuesto de circulación al año (€)</label><input id="iv" inputmode="numeric" value="60"></div>
<div><label for="dp">El eléctrico cuesta más (€, ya con ayudas)</label><input id="dp" inputmode="numeric" value="5000"></div></div>
<p class="note" id="pn">Precio del litro: escribe el de tu gasolinera.</p><button onclick="calc()">Comparar</button><div class="res" id="r" aria-live="polite"></div></div>
<p class="note">Cargar en casa por la noche con una tarifa con horario valle o con el PVPC sale mucho más barato que en la calle; en cargadores rápidos de autovía el kWh puede costar 0,50-0,70 €. Mira cuánto cuesta llenar la batería en casa con la <a href="https://gastoluz.es/coste-cargar-coche-electrico.html">calculadora de carga del coche eléctrico</a> de GastoLuz.</p>
<h2>Cómo se calcula</h2><p><b>Coste por km de combustión</b> = litros/100 km ÷ 100 × precio del litro. <b>Coste por km eléctrico</b> = kWh/100 km ÷ 100 × precio medio del kWh, donde el precio medio mezcla lo que cargas en casa y en la calle. La diferencia por km, multiplicada por los km del año, es el ahorro en energía; a eso sumamos lo que dejas de pagar en taller (sin cambios de aceite, filtros, embrague ni correa de distribución, y frenos que duran más) y la bonificación del impuesto de circulación, que muchos ayuntamientos aplican a los eléctricos (hasta el 75 %).</p>
<p><b>Ejemplo:</b> 15.000 km al año con un gasolina de 6,5 L/100 km a 1,55 € el litro cuestan 1.511 € de combustible. Un eléctrico de 17 kWh/100 km cargando el 85 % en casa a 0,12 € y el resto a 0,45 € sale a 0,17 € el kWh de media: 432 € al año. Con 250 € menos de taller y 60 € de impuesto, el ahorro es de unos <b>1.390 € al año</b>, y 5.000 € de diferencia de precio se recuperan en unos 3 años y medio.</p>
<table><tr><th>Km al año</th><th>Gasolina (6,5 L a 1,55 €)</th><th>Eléctrico (17 kWh, carga en casa a 0,12 €)</th><th>Ahorro en energía</th></tr>
<tr><td>8.000</td><td>806 €</td><td>163 €</td><td>643 €</td></tr><tr><td>12.000</td><td>1.209 €</td><td>245 €</td><td>964 €</td></tr><tr><td>15.000</td><td>1.511 €</td><td>306 €</td><td>1.205 €</td></tr><tr><td>20.000</td><td>2.015 €</td><td>408 €</td><td>1.607 €</td></tr><tr><td>30.000</td><td>3.023 €</td><td>612 €</td><td>2.411 €</td></tr></table>
<h2>Cuándo compensa el eléctrico y cuándo no</h2><ul><li><b>Compensa</b> si puedes cargar en casa o en el trabajo, haces bastantes kilómetros al año y la mayoría de tus trayectos caben en la autonomía: el ahorro en energía es muy alto.</li><li><b>Compensa menos</b> si dependes de cargadores públicos rápidos: el kWh puede costar 3-5 veces más que en casa y el ahorro se reduce mucho.</li><li><b>En invierno</b> el eléctrico gasta más por la calefacción y el frío en la batería: calcula cuánto pierde con la <a href="autonomia-coche-electrico-invierno.html">autonomía del eléctrico en invierno</a>.</li><li><b>Otras ventajas</b>: etiqueta 0 emisiones para entrar en las zonas de bajas emisiones y, en muchas ciudades, aparcamiento regulado gratis o más barato. En contra, el seguro puede ser algo más caro y el valor de reventa es más incierto.</li></ul>
<p>Compara el coste completo de cada coche en <a href="coste-anual-coche.html">cuánto cuesta mantener un coche al año</a>, cuánto perderá de valor con la <a href="depreciacion-coche.html">calculadora de depreciación</a> y la cuota si lo financias en la <a href="cuota-financiacion-coche.html">calculadora de financiación de coche</a>.</p>"""
        _l[4] = [("¿Compensa comprar un coche eléctrico?", "Compensa sobre todo si puedes cargar en casa y haces bastantes kilómetros: con 15.000 km al año, un eléctrico que carga en casa ahorra alrededor de 1.200 € al año en energía frente a un gasolina de 6,5 L/100 km, más el ahorro en taller e impuesto. Si dependes de cargadores rápidos, el ahorro baja mucho."),
                 ("¿Cuánto cuesta hacer 100 km en un coche eléctrico?", "Con un consumo de 17 kWh/100 km, unos 2 € cargando en casa a 0,12 €/kWh, frente a unos 10 € de un gasolina que gaste 6,5 litros a 1,55 €/l. En cargadores rápidos de carretera, a 0,50-0,60 €/kWh, cuesta 8,50-10 €, casi lo mismo que la gasolina."),
                 ("¿Cuánto cuesta cargar un coche eléctrico en casa?", "Multiplica los kWh que cargas por el precio del kWh de tu tarifa. Una batería de 60 kWh de 10 a 80 % son unos 42 kWh más un 10 % de pérdidas: a 0,12 €/kWh, alrededor de 5,50 €."),
                 ("¿En cuántos años se amortiza un coche eléctrico?", "Divide lo que cuesta de más (ya restadas las ayudas) entre lo que ahorras cada año. Con 5.000 € de diferencia y unos 1.400 € de ahorro anual, en unos 3 años y medio. Con pocos kilómetros o carga pública, puede tardar más de 8-10 años."),
                 ("¿Qué gasta menos, un eléctrico o un híbrido?", "En energía, el eléctrico cargado en casa: un híbrido no enchufable gasta unos 4,5-5 L/100 km, unos 7-8 € cada 100 km, frente a unos 2 € del eléctrico. Puedes compararlo poniendo el consumo del híbrido en la casilla de combustión.")]
        _l[5] = "¿Coche eléctrico o de gasolina? Calculadora de ahorro"
        _l[6] = """let MED=null;function pz(){const k=document.getElementById('cb').value;if(MED&&MED[k])document.getElementById('pc').value=MED[k].toFixed(3).replace('.',',');calc();}
function calc(){const k=v('k'),ca=Math.min(100,Math.max(0,v('pcasa'))),pm=(v('ph')*ca+v('pp')*(100-ca))/100,e=v('ce')/100*pm,c=v('cc')/100*v('pc'),en=(c-e)*k,mt=v('mt'),iv=v('iv'),a=en+mt+iv,dp=v('dp');
if(k<=0||v('cc')<=0||v('ce')<=0){show('r','Escribe los km al año y los consumos de los dos coches.');return;}
let h='Ahorro al año con el eléctrico:<b class="big">'+eur(a)+'</b>Energía: combustión '+eur(c*k)+' ('+nf(c,3)+' €/km) · eléctrico '+eur(e*k)+' ('+nf(e,3)+' €/km, kWh medio a '+nf(pm,3)+' €)<br>Ahorro en energía: <b>'+eur(en)+'</b> · taller: '+eur(mt)+' · impuesto: '+eur(iv)+'<br>En 5 años: <b>'+eur(a*5)+'</b> · En 10 años: '+eur(a*10);
if(dp>0)h+=a>0?'<br>Recuperas los '+eur(dp)+' de diferencia en <b>'+nf(dp/a,1)+' años</b> (unos '+nf(Math.round(dp/a*k/1000)*1000,0)+' km).':'<br>Con estos datos el eléctrico no ahorra, así que la diferencia de precio no se recupera.';
if(e>=c)h+='<br>Con este precio de carga, el eléctrico gasta tanto o más que el de combustión: el ahorro está en cargar en casa.';
show('r',h);}
document.querySelectorAll('.card input').forEach(x=>x.addEventListener('input',()=>calc()));
fetch('carb/index.json').then(r=>r.json()).then(j=>{if(!j.medias)return;MED=j.medias;document.getElementById('pn').innerHTML='Precio del litro: media en España según el Ministerio para la Transición Ecológica ('+(j.fecha||'').split(' ')[0]+'). ¿No sabes cuánto gasta tu coche? Calcúlalo con tu <a href="consumo-real-coche.html">consumo real</a>.';pz();}).catch(()=>{});
calc();"""
        P[_k] = tuple(_l)

# --- Puntos del carnet: cuándo recuperas el saldo, curso de recuperación parcial (4 puntos) y pérdida total (fuentes: dgt.es, RACE y Mapfre, nov. 2026) ---
S['tools'].insert(9, ("recuperar-puntos-carnet", "¿Cuándo recupero los puntos del carnet?", "Fecha en la que vuelves a tener tus 12 puntos, cuánto te da el curso y qué pasa si los pierdes todos.", "Puntos del carnet"))
S['aff']["recuperar-puntos-carnet"] = ext("https://sede.dgt.gob.es/es/permisos-de-conducir/permiso-por-puntos/consulta-de-puntos/", "Consulta tus puntos en la sede de la DGT") + SEG + amz("kit emergencia coche triangulos v16", "Luz V16 homologada")
P.append(("recuperar-puntos-carnet", "¿Cuándo recupero los puntos del carnet? Calculadora de puntos DGT | CocheCuentas",
"Calcula en qué fecha recuperas los 12 puntos del carnet (2 años sin sanciones o 3 si fue muy grave), cuántos te devuelve el curso de recuperación parcial y qué pasa si los pierdes todos. Con la tabla de puntos por infracción.",
"""<p class="lead">Dinos cuántos puntos te quedan y la fecha en que fue firme tu última sanción con pérdida de puntos. Verás el día en que recuperas tu saldo completo, cuántos puntos te devuelve el curso y, si los has perdido todos, cuándo podrás volver a conducir.</p>
<div class="card"><div class="row"><div><label for="pa">Puntos que te quedan</label><input id="pa" inputmode="numeric" value="7"></div>
<div><label for="si">Tu saldo inicial</label><select id="si"><option value="12">12 puntos (más de 3 años de carnet)</option><option value="8">8 puntos (carnet de menos de 3 años o recuperado tras perderlo)</option></select></div>
<div><label for="fs">Fecha en que fue firme la última sanción con puntos</label><input id="fs" type="date"></div>
<div><label for="gr">Esa sanción fue por</label><select id="gr"><option value="2">Infracción grave</option><option value="3">Infracción muy grave</option></select></div>
<div><label for="pr">¿Eres conductor profesional?</label><select id="pr"><option value="0">No</option><option value="1">Sí (camión, autobús, taxi, VTC…)</option></select></div>
<div><label for="re">¿Has perdido antes todos los puntos?</label><select id="re"><option value="0">No, nunca</option><option value="1">Sí, ya me pasó otra vez</option></select></div></div>
<button onclick="calc()">Calcular mis puntos</button><div class="res" id="r" aria-live="polite"></div></div>
<p class="note">Tu saldo y la fecha de cada sanción aparecen en la <a href="https://sede.dgt.gob.es/es/permisos-de-conducir/permiso-por-puntos/consulta-de-puntos/" rel="noopener" target="_blank">consulta de puntos de la sede de la DGT</a> (con certificado, Cl@ve o en la app miDGT). La fecha que cuenta no es la de la multa, sino la de la <b>firmeza</b> de la sanción en vía administrativa: cuando ya no se puede recurrir o se ha pagado.</p>
<h2>Cómo se recuperan los puntos</h2><ul><li><b>Por tiempo:</b> si pasas <b>2 años sin sanciones firmes que te quiten puntos</b>, recuperas tu saldo inicial completo (12 puntos, u 8 si tu carnet tiene menos de 3 años). Si la última pérdida fue por una <b>infracción muy grave</b>, el plazo es de <b>3 años</b>. Cada nueva sanción con puntos reinicia la cuenta.</li>
<li><b>Con el curso de recuperación parcial</b> (curso de sensibilización y reeducación vial): devuelve <b>hasta 4 puntos</b>, sin pasar nunca de tu saldo inicial. Dura 10 horas en un centro autorizado por la DGT y se puede hacer <b>una vez cada 2 años</b> (una vez al año los conductores profesionales). El precio lo fija cada centro: según el RACE, suele estar entre 200 y 400 €.</li>
<li><b>Puntos extra:</b> sin infracciones con pérdida de puntos se puede llegar a un máximo de 15 puntos, y los cursos voluntarios de conducción segura y eficiente reconocidos por la DGT suman 2 puntos, también hasta 15.</li></ul>
<p><b>Ejemplo:</b> te quedan 7 de 12 puntos y tu última sanción (grave) fue firme el 15 de marzo de 2026. Si no vuelves a perder puntos, recuperas los 12 el <b>15 de marzo de 2028</b>. Si antes haces el curso de recuperación parcial, sube a 11 puntos en cuanto la DGT lo anote.</p>
<h2>Si pierdes todos los puntos</h2><p>La DGT declara la pérdida de vigencia del permiso y no puedes sacar uno nuevo hasta pasados <b>6 meses</b> (3 meses si eres conductor profesional), o <b>12 meses</b> (6 para profesionales) si ya lo habías perdido antes. Para recuperarlo tienes que hacer el <b>curso de recuperación total</b> de 20 horas, pasar el reconocimiento médico en un centro de conductores y aprobar un examen teórico en Tráfico. Vuelves a conducir con <b>8 puntos</b>.</p>
<h2>Cuántos puntos quita cada infracción</h2><table><tr><th>Infracción</th><th>Puntos</th></tr>
<tr><td>Alcohol por encima de 0,50 mg/l en aire (0,30 en noveles y profesionales) o conducir con drogas</td><td>6</td></tr>
<tr><td>Alcohol entre 0,25 y 0,50 mg/l en aire (0,15 a 0,30 en noveles y profesionales)</td><td>4</td></tr>
<tr><td>Usar el móvil sujetándolo con la mano</td><td>6</td></tr>
<tr><td>Llevar detectores o inhibidores de radar</td><td>6</td></tr>
<tr><td>Conducción temeraria, circular en sentido contrario o participar en carreras</td><td>6</td></tr>
<tr><td>Adelantar a ciclistas sin dejar 1,5 m o poniéndolos en peligro</td><td>6</td></tr>
<tr><td>No llevar el cinturón, el casco o la sillita del niño</td><td>4</td></tr>
<tr><td>Saltarse un semáforo en rojo, un stop o un ceda el paso</td><td>4</td></tr>
<tr><td>No respetar la distancia de seguridad</td><td>4</td></tr>
<tr><td>Tirar a la vía objetos que puedan causar incendios o accidentes</td><td>4</td></tr>
<tr><td>Exceso de velocidad</td><td>2 a 6, según cuánto te pases</td></tr></table>
<p>Calcula la multa y los puntos exactos de un exceso de velocidad con la <a href="multa-exceso-velocidad.html">calculadora de multas por velocidad</a> o en un <a href="radar-de-tramo.html">radar de tramo</a>, y mira cuándo bajará tu tasa con la <a href="calculadora-alcoholemia.html">calculadora de alcoholemia</a>.</p>""",
[("¿Cuánto tiempo tarda en recuperar los puntos del carnet?", "2 años sin sanciones firmes con pérdida de puntos para recuperar el saldo inicial completo, o 3 años si la última pérdida fue por una infracción muy grave. El plazo cuenta desde la firmeza de la última sanción, y se reinicia si te quitan puntos otra vez."),
 ("¿Cuántos puntos se recuperan con el curso?", "El curso de recuperación parcial devuelve hasta 4 puntos, sin superar tu saldo inicial, y solo se puede hacer una vez cada 2 años (una vez al año los conductores profesionales). Antes devolvía hasta 6 puntos."),
 ("¿Qué pasa si me quedo sin puntos?", "Pierdes el permiso y no puedes obtener otro hasta pasados 6 meses (3 si eres profesional), o 12 meses (6) si ya te había pasado. Después tienes que hacer el curso de recuperación total de 20 horas y aprobar un examen teórico. Vuelves con 8 puntos."),
 ("¿Cómo sé cuántos puntos tengo?", "En la sede electrónica de la DGT o en la app miDGT, identificándote con Cl@ve, certificado o DNI electrónico. También en cualquier Jefatura de Tráfico con cita previa.")],
"¿Cuándo recupero los puntos del carnet?",
"""const fd=d=>d.toLocaleDateString('es-ES',{day:'numeric',month:'long',year:'numeric'});
const addM=(d,n)=>{const x=new Date(d.getFullYear(),d.getMonth()+n,1),dm=new Date(x.getFullYear(),x.getMonth()+1,0).getDate();x.setDate(Math.min(d.getDate(),dm));return x;};
(function(){const e=document.getElementById('fs');if(!e.value){const d=addM(new Date(),-8);e.value=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');}})();
function calc(){const pa=Math.round(v('pa')),si=+document.getElementById('si').value,gr=+document.getElementById('gr').value,pr=document.getElementById('pr').value=='1',re=document.getElementById('re').value=='1',s=document.getElementById('fs').value,hoy=new Date();hoy.setHours(0,0,0,0);
let f=null;if(s){const [y,m,d]=s.split('-').map(Number);f=new Date(y,m-1,d);}
if(pa<0||pa>15){show('r','Escribe los puntos que te quedan (de 0 a 15).');return;}
if(pa==0){const me=re?(pr?6:12):(pr?3:6);let h='Has perdido todos los puntos:<b class="big">'+me+' meses sin carnet</b>';
h+=(f?'Si la pérdida de vigencia se te notificó el '+fd(f)+', podrás pedir un permiso nuevo a partir del <b>'+fd(addM(f,me))+'</b>.<br>':'')+'Antes tienes que hacer el curso de recuperación total (20 horas, se puede hacer mientras dura la prohibición), pasar el reconocimiento médico y aprobar el examen teórico en Tráfico. Volverás a conducir con <b>8 puntos</b>.';show('r',h);return;}
if(pa>=si){let h='Tienes tu saldo completo:<b class="big">'+pa+' puntos</b>';h+=pa>=15?'Ya tienes el máximo de 15 puntos.':'Sin infracciones con pérdida de puntos puedes llegar hasta 15. Un curso voluntario de conducción segura y eficiente reconocido por la DGT suma 2 puntos, también hasta 15.';show('r',h);return;}
const fa=pa+4>si?si:pa+4;let h='';
if(f){const fr=addM(f,gr*12),q=Math.round((fr-hoy)/864e5);
h='Recuperas tus '+si+' puntos el:<b class="big">'+fd(fr)+'</b>'+(q>0?'Faltan <b>'+q.toLocaleString('es-ES')+' días</b> (unos '+nf(q/30.44,0)+' meses), siempre que no te quiten puntos antes: cada nueva sanción reinicia el plazo de '+gr+' años.':'Ese plazo ya ha pasado: si no has tenido sanciones con puntos desde entonces, la DGT ya debería mostrarte '+si+' puntos. Compruébalo en la sede.');}
else h='Pon la fecha de firmeza de tu última sanción para saber cuándo recuperas tus '+si+' puntos.';
h+='<br><br>Con el <b>curso de recuperación parcial</b> pasarías de '+pa+' a <b>'+fa+' puntos</b> (hasta 4, sin pasar de tu saldo inicial). Puedes hacerlo una vez cada '+(pr?'año':'2 años')+'.';
if(pa<=4)h+='<br><b style="color:#e03131">Te quedan muy pocos puntos:</b> una infracción de 4 o 6 puntos te dejaría sin carnet durante '+(re?(pr?6:12):(pr?3:6))+' meses. Valora hacer el curso cuanto antes.';
show('r',h);}
document.querySelectorAll('.card input,.card select').forEach(x=>x.addEventListener(x.tagName=='SELECT'?'change':'input',()=>calc()));
calc();"""))
for _k, _t in enumerate(P):
    if _t[0] in ("multa-exceso-velocidad", "calculadora-alcoholemia", "radar-de-tramo"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿Te han quitado puntos? Mira en qué fecha recuperas tu saldo y cuántos te devuelve el curso en <a href="recuperar-puntos-carnet.html">¿cuándo recupero los puntos del carnet?</a></p>'
        P[_k] = tuple(_l)

# --- Mejora (28/11/2026, 13:23): última matrícula con la búsqueda principal al principio del título, cuántas matrículas hay por letra, cómo saber el año por la matrícula, tipos de placas y más FAQ (sin tocar la carga de dgt/ultima.json) ---
for _k, _t in enumerate(P):
    if _t[0] == "ultima-matricula":
        _l = list(_t)
        _l[1] = "¿Por qué letra van las matrículas? Última matrícula en España hoy | CocheCuentas"
        _l[2] = "¿Por qué letra van las matrículas hoy? Última serie asignada en España según el registro de la DGT, actualizada cada día, cuántas matrículas se dan al mes, cuándo llega la siguiente letra y de qué año es un coche por sus letras."
        _l[3] = _l[3].replace('<p class="note">Fuente: fichero abierto', """<h2>¿Cuántas matrículas hay por cada letra?</h2><p>Con 20 letras posibles (las consonantes sin Ñ ni Q), cada primera letra abarca 20 × 20 = <b>400 combinaciones</b> de letras, y cada combinación tiene 10.000 números (0000 a 9999). Es decir, <b>4 millones de matrículas por letra</b>. Según la tabla de primeras series de cada año, una letra completa dura de 2 a 3 años: la K empezó a finales de 2017, la L a finales de 2019, la M a finales de 2022 y la N en 2025.</p>
<h2>Cómo saber el año de un coche por la matrícula</h2><p>Busca en la tabla de arriba la primera serie de cada año: un coche cuya matrícula está entre la serie de un año y la del siguiente se matriculó ese año. Por ejemplo, una matrícula con letras <b>MRT</b> está entre MMN (primera de 2024) y MXP (primera de 2025): es de 2024. Ten en cuenta que es la fecha de la <b>primera matriculación en España</b>: un coche importado usado lleva matrícula nueva aunque tenga años.</p>
<h2>Otras matrículas que puedes ver</h2><ul><li><b>Ciclomotores:</b> placa amarilla con una C delante (C-1234-BCD) y su propia serie de letras.</li><li><b>Remolques:</b> fondo rojo con una R delante.</li><li><b>Provisionales y temporales:</b> fondo verde (vehículos de empresas en pruebas o en tránsito) o con una P o una S delante.</li><li><b>Históricos:</b> letra H delante del número, para vehículos catalogados como históricos.</li><li><b>Diplomáticas:</b> fondo rojo o verde con las letras CD, CC u OI.</li></ul>
<p>Para saber más de un coche en concreto, consulta su año, su etiqueta y su próxima ITV en el <a href="historial-coche-matricula.html">historial por matrícula</a>, mira su <a href="etiqueta-dgt.html">etiqueta DGT</a> o calcula cuánto cuesta ponerlo a tu nombre con la <a href="transferencia-coche.html">calculadora de transferencia</a>.</p>
<p class="note">Fuente: fichero abierto""", 1)
        _l[4] = list(_l[4]) + [("¿Cuántas matrículas hay por letra?", "4 millones: cada primera letra tiene 400 combinaciones de tres letras (20 × 20) y cada combinación va del 0000 al 9999. Al ritmo de matriculaciones de los últimos años, una letra dura de 2 a 3 años."),
                               ("¿Cómo sé de qué año es un coche por la matrícula?", "Compara sus letras con la primera serie de cada año de la tabla de esta página. Indica el año de la primera matriculación en España; en un coche importado de segunda mano, será el año en que llegó a España.")]
        P[_k] = tuple(_l)
S['home_intro'] = S['home_intro'].replace('<a href="etiqueta-dgt.html">Etiqueta DGT</a>', '<a href="recuperar-puntos-carnet.html">Puntos del carnet</a><a href="etiqueta-dgt.html">Etiqueta DGT</a>', 1)
S['home_intro'] = S['home_intro'].replace('<a href="coste-viaje-coche.html">Gasolina del viaje</a>', '', 1)

# --- Plazo para pagar una multa con el 50 % de descuento (28/11/2026, 21:23): 20 días naturales desde el día siguiente a la notificación (sede DGT), DEV con 10 días (Ley 39/2015, art. 43.2) ---
S['tools'].insert(8, ("plazo-pronto-pago-multa", "Plazo para pagar una multa con descuento", "Hasta qué día puedes pagar la multa con el 50 % de descuento o presentar alegaciones.", "Multas"))
S['aff']["plazo-pronto-pago-multa"] = amz("detector radar legal gps avisador", "Avisadores GPS de radares (legales)") + amz("baliza v16 conectada dgt", "Balizas V16 conectadas")
P.append(("plazo-pronto-pago-multa", "Plazo para pagar una multa con descuento del 50 %: calculadora de fecha | CocheCuentas",
"¿Hasta cuándo puedes pagar una multa de tráfico con el 50 % de descuento? Calcula la fecha límite de los 20 días naturales desde la notificación (en mano, por correo, en la DEV o en el BOE) y cuánto pagas.",
"""<p class="lead">Elige cómo te llegó la multa, la fecha y el importe. Verás el último día para pagarla a mitad de precio (o para presentar alegaciones), cuántos días te quedan y cuánto pagas.</p>
<div class="card"><div class="row"><div><label for="vi">Cómo te llegó la multa</label><select id="vi"><option value="m">En mano (te la entregó el agente)</option><option value="c">Por correo certificado en casa</option><option value="d">En la Dirección Electrónica Vial (DEV) o en tu buzón electrónico</option><option value="b">Publicada en el Tablón Edictal (BOE)</option></select></div>
<div><label for="fe" id="fel">Fecha de la notificación</label><input id="fe" type="date"></div>
<div id="dvb" style="display:none"><label for="ab">¿La abriste en la DEV?</label><select id="ab"><option value="s">Sí, la fecha de arriba es el día que la abrí</option><option value="n">No, la fecha de arriba es el día en que se puso a mi disposición</option></select></div>
<div><label for="im">Importe de la multa (€)</label><input id="im" inputmode="decimal" value="200"></div></div>
<button onclick="calc()">Calcular el plazo</button><div class="res" id="r" aria-live="polite"></div></div>
<p class="note">Los 20 días son <b>naturales</b>: cuentan sábados, domingos y festivos. Se empiezan a contar el día siguiente a la notificación. Si vas justo de tiempo, paga cuanto antes en la sede electrónica de la DGT o en la web del ayuntamiento que te multó.</p>
<h2>Cómo se cuenta el plazo del pronto pago</h2><p>Según la DGT, puedes pagar la multa con una <b>reducción del 50 %</b> en el plazo de <b>20 días naturales contados desde el día siguiente a la recepción de la notificación</b>. Si la notificación te llega el 2 de diciembre, el primer día del plazo es el 3 y el último, el <b>22 de diciembre</b>. La fecha de notificación es el día en que el agente te entrega la denuncia en mano o el día en que recibes la carta certificada en casa.</p>
<p>Con la <b>Dirección Electrónica Vial (DEV)</b>, la multa se entiende notificada el día en que la abres. Si no la abres, a los <b>10 días naturales</b> de ponerla a tu disposición se considera rechazada y el procedimiento sigue igual (artículo 43.2 de la Ley 39/2015), así que el plazo empieza a correr desde entonces. Si no se ha podido notificar en tu domicilio, la multa se publica en el <b>Tablón Edictal Único del BOE</b> y el plazo se cuenta desde esa publicación.</p>
<h2>Qué pasa si pagas con descuento</h2><ul><li>Pagas la <b>mitad</b>, pero <b>renuncias a presentar alegaciones</b>: si recurres después, no tendrá efecto.</li><li>Los <b>puntos</b> del carné se pierden igual: calcula cuándo los recuperas en <a href="recuperar-puntos-carnet.html">¿cuándo recupero los puntos del carnet?</a>.</li><li>No se puede aplazar ni fraccionar el pago con descuento.</li><li>Unas pocas infracciones muy graves no admiten el pago con descuento. Si es tu caso, la propia notificación no te ofrecerá el importe reducido: mira siempre lo que pone en ella.</li></ul>
<p>Si crees que la multa está mal (matrícula, señalización, velocidad o un margen de error mal aplicado), presenta <b>alegaciones en el mismo plazo de 20 días</b> en vez de pagar, pero ten en cuenta que, si te las desestiman, pagarás el 100 %. Si no pagas ni alegas, después solo podrás pagar el importe completo, y si la sanción es firme y sigue sin pagarse, la cobra Hacienda con un <b>recargo del 20 %</b>.</p>
<table><tr><th>Multa</th><th>Con pronto pago</th><th>Te ahorras</th></tr>
<tr><td>100 € (leve o exceso de velocidad pequeño)</td><td>50 €</td><td>50 €</td></tr>
<tr><td>200 € (grave: móvil, no respetar un stop o un semáforo)</td><td>100 €</td><td>100 €</td></tr>
<tr><td>300 € (exceso de velocidad de 21 a 30 km/h en ciudad)</td><td>150 €</td><td>150 €</td></tr>
<tr><td>500 € (muy grave sin exclusión del descuento)</td><td>250 €</td><td>250 €</td></tr></table>
<p>¿Te ha multado un radar? Comprueba si el importe y los puntos son correctos con la calculadora de <a href="multa-exceso-velocidad.html">multas por exceso de velocidad</a> o la del <a href="radar-de-tramo.html">radar de tramo</a>. Los trámites y el pago se hacen en la <a href="https://sede.dgt.gob.es/es/multas/" rel="noopener" target="_blank">sede electrónica de la DGT</a> (o en la del ayuntamiento, si la multa es municipal).</p>""",
[("¿Cuántos días tengo para pagar una multa con descuento?", "20 días naturales contados desde el día siguiente a la notificación, fines de semana y festivos incluidos. Si te notifican el 2 de diciembre, el último día es el 22 de diciembre."),
 ("¿Desde cuándo cuentan los 20 días de una multa en la DEV?", "Desde el día siguiente a abrir la notificación en la Dirección Electrónica Vial. Si no la abres, a los 10 días naturales de estar disponible se entiende rechazada y el plazo empieza a contar igual."),
 ("¿Si pago la multa con descuento pierdo los puntos?", "Sí. El pronto pago reduce el importe a la mitad, pero los puntos se descuentan igual y renuncias a presentar alegaciones."),
 ("¿Qué pasa si pago la multa después de los 20 días?", "Que pagas el importe completo. Si dejas que la sanción sea firme sin pagarla, pasa a cobrarla la Agencia Tributaria con un recargo del 20 %.")],
"Plazo para pagar una multa con descuento",
"""const MS=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'],DS=['domingo','lunes','martes','miércoles','jueves','viernes','sábado'];
const fl=d=>DS[d.getDay()]+' '+d.getDate()+' de '+MS[d.getMonth()]+' de '+d.getFullYear();
function ui(){const x=document.getElementById('vi').value;document.getElementById('dvb').style.display=x=='d'?'block':'none';document.getElementById('fel').textContent=x=='b'?'Fecha de publicación en el BOE':x=='d'?'Fecha en la DEV':'Fecha de la notificación';}
function calc(){ui();const s=document.getElementById('fe').value,x=document.getElementById('vi').value,im=v('im');
if(!s){show('r','Elige la fecha de la notificación.');return;}
const p=s.split('-'),n=new Date(+p[0],+p[1]-1,+p[2]);let t='';
if(x=='d'&&document.getElementById('ab').value=='n'){n.setDate(n.getDate()+10);t='Si no la abres, se entiende notificada el <b>'+fl(n)+'</b> (10 días naturales después de ponerla a tu disposición).<br>';}
const f=new Date(n);f.setDate(f.getDate()+20);const h=new Date();h.setHours(0,0,0,0);const q=Math.round((f-h)/864e5);
let r='Último día para pagar con descuento:<b class="big">'+fl(f)+'</b>'+t+(q>0?'Faltan <b>'+q+(q==1?' día':' días')+'</b> para esa fecha.':q==0?'<b>Es hoy</b>: paga antes de que acabe el día.':'<b>El plazo terminó hace '+(-q)+' días</b>: ya solo puedes pagar el importe completo.');
if(im>0)r+='<br>Con descuento pagas <b>'+eur(im/2)+'</b> en vez de '+eur(im)+' (te ahorras '+eur(im/2)+'). Hasta ese mismo día puedes presentar alegaciones en lugar de pagar.';
show('r',r);}
(function(){const d=new Date(),z=x=>String(x).padStart(2,'0');document.getElementById('fe').value=d.getFullYear()+'-'+z(d.getMonth()+1)+'-'+z(d.getDate());})();
document.querySelectorAll('.card input,.card select').forEach(x=>x.addEventListener('change',()=>calc()));
document.getElementById('im').addEventListener('input',()=>calc());
calc();"""))
for _k, _t in enumerate(P):
    if _t[0] in ("multa-exceso-velocidad", "radar-de-tramo", "calculadora-alcoholemia", "recuperar-puntos-carnet"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿Te ha llegado una multa? Calcula <a href="plazo-pronto-pago-multa.html">hasta qué día puedes pagarla con el 50 % de descuento</a> o presentar alegaciones.</p>'
        P[_k] = tuple(_l)

# --- Mejora (28/11/2026, 21:23): historial por matrícula (la página con más visitas) con la búsqueda principal al principio del título, qué datos son públicos y más FAQ ---
for _k, _t in enumerate(P):
    if _t[0] == "historial-coche-matricula":
        _l = list(_t)
        _l[1] = "Consultar matrícula de un coche gratis: año, etiqueta DGT e ITV | CocheCuentas"
        _l[2] = "Consulta gratis una matrícula y mira de qué año es el coche o la moto, su antigüedad, la etiqueta medioambiental oficial de la DGT y cuándo le toca la próxima ITV. Al instante y sin registro."
        _l[3] = _l[3] + """<h2>Qué datos de un coche son públicos y cuáles no</h2><p>Con la matrícula se pueden saber datos del <b>vehículo</b>: su fecha aproximada de matriculación, la etiqueta ambiental (que la DGT publica en abierto) y, a partir de ahí, su calendario de ITV. Los datos de las <b>personas</b>, como el nombre del propietario o su dirección, están protegidos y ninguna web puede enseñarlos legalmente. Lo que sí puedes pedir es el informe del vehículo, con el número de titulares, el kilometraje registrado en las ITV y si tiene cargas o embargos, sin datos personales de los dueños.</p>
<h2>Si vas a comprar el coche</h2><p>Además del historial, calcula lo que te costará el cambio de nombre con la calculadora de <a href="transferencia-coche.html">transferencia de un coche</a>, haz el <a href="contrato-compraventa-coche.html">contrato de compraventa</a> gratis y mira si el precio es razonable para su edad con la <a href="depreciacion-coche.html">depreciación del coche</a>.</p>"""
        _l[4] = list(_l[4]) + [("¿Qué etiqueta DGT tiene un coche por la matrícula?", "Escribe la matrícula arriba: la etiqueta sale del fichero oficial de distintivos ambientales de la DGT, que actualizamos cada día. También puedes consultarla en la página de la etiqueta DGT."),
                               ("¿Cómo saber si un coche tiene la ITV en vigor?", "La fecha exacta de la próxima inspección está en la pegatina del parabrisas y en la tarjeta ITV. Con la matrícula te damos una estimación según su antigüedad; si la fecha estimada ya ha pasado, pide al vendedor la tarjeta ITV con la última inspección favorable.")]
        P[_k] = tuple(_l)

# --- Kilometraje y dietas (29/11/2026, 6:23): a cuánto se paga el km en 2026 (0,26 €/km exento, Orden HFP/792/2023), dietas exentas (art. 9 RIRPF) y qué parte tributa ---
S['tools'].insert(5, ("kilometraje-dietas", "¿A cuánto se paga el kilometraje?", "Lo que te debe pagar la empresa por usar tu coche, las dietas exentas y qué parte tributa en el IRPF.", "Kilometraje"))
S['aff']["kilometraje-dietas"] = amz("organizador documentos coche", "Organizadores para tiques y papeles del coche") + amz("soporte movil coche", "Soportes de móvil para el coche")
P.append(("kilometraje-dietas", "¿A cuánto se paga el kilometraje en 2026? Calculadora de km y dietas exentas | CocheCuentas",
"A cuánto se paga el kilometraje en 2026: hasta 0,26 €/km exentos de IRPF más peajes y aparcamiento. Calcula lo que te debe pagar la empresa por usar tu coche, las dietas exentas y qué parte tributa.",
"""<p class="lead">Si usas tu coche para un desplazamiento de trabajo, la empresa puede pagarte <b>hasta 0,26 € por kilómetro</b> sin que tribute en el IRPF, más los peajes y el aparcamiento que justifiques. Pon los kilómetros, lo que te paga tu empresa y, si hay, las dietas: te mostramos cuánto cobras, qué parte está exenta, qué parte tributa y si te cubre lo que te cuesta el coche.</p>
<div class="card"><div class="row"><div><label for="km">Kilómetros del desplazamiento (ida y vuelta)</label><input id="km" inputmode="decimal" value="180"></div>
<div><label for="pk">Lo que te paga la empresa por km (€)</label><input id="pk" inputmode="decimal" value="0,26"></div>
<div><label for="pe">Peajes justificados (€)</label><input id="pe" inputmode="decimal" value="0"></div>
<div><label for="ap">Aparcamiento justificado (€)</label><input id="ap" inputmode="decimal" value="6"></div>
<div><label for="dz">Dónde son las dietas</label><select id="dz"><option value="es">En España</option><option value="ex">En el extranjero</option></select></div>
<div><label for="ds">Días con comida fuera, sin dormir fuera</label><input id="ds" inputmode="numeric" value="1"></div>
<div><label for="dc">Días durmiendo fuera (con pernocta)</label><input id="dc" inputmode="numeric" value="0"></div>
<div><label for="pd">Lo que te paga la empresa de dieta por día (€)</label><input id="pd" inputmode="decimal" value="30"></div>
<div><label for="co">Consumo de tu coche (L/100 km)</label><input id="co" inputmode="decimal" value="6,5"></div>
<div><label for="pl">Precio del litro (€)</label><input id="pl" inputmode="decimal" value="1,55"></div></div>
<p class="note" id="pn">Precio del litro: escribe el de tu gasolinera.</p>
<button onclick="calc()">Calcular</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>A cuánto se paga el kilometraje en 2026</h2><p>La cifra de referencia es <b>0,26 € por kilómetro</b>. No es lo que la empresa está obligada a pagarte, sino lo máximo que puede pagarte <b>sin que tributes en el IRPF</b> cuando usas tu propio vehículo en un desplazamiento por trabajo. La fijó la <a href="https://www.lamoncloa.gob.es/serviciosdeprensa/notasprensa/hacienda/Paginas/2023/170723-hacienda-actualiza-compensacion-kilometraje.aspx" rel="noopener" target="_blank">Orden HFP/792/2023</a>, en vigor desde el 17 de julio de 2023 (antes eran 0,19 €), y la <a href="https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c03-rendimientos-trabajo/consideracion-fiscal-dietas-asignaciones-gastos-viaje/gastos-locomocion.html" rel="noopener" target="_blank">Agencia Tributaria</a> la sigue aplicando en 2026. A los 0,26 € se suman los <b>peajes y el aparcamiento</b> que justifiques con el tique. Lo que la empresa pague por encima de 0,26 € por km es salario a efectos fiscales: lleva retención y lo declaras en la renta.</p>
<p>El importe concreto lo decide tu empresa o tu <b>convenio colectivo</b>: algunos pagan más de 0,26 € y otros menos. Si te pagan menos, la diferencia no la puedes deducir en tu declaración como asalariado. Y el trayecto de casa a tu centro de trabajo habitual no cuenta como desplazamiento: los 0,26 € exentos son para ir a ver clientes, a otra oficina, a una obra o a una reunión fuera de tu lugar de trabajo.</p>
<h2>Dietas exentas de IRPF</h2><p>Si además comes o duermes fuera por trabajo, en otro municipio distinto del de tu trabajo y del de tu casa, la empresa puede pagarte dietas sin que tributen hasta estos límites diarios (artículo 9 del Reglamento del IRPF):</p>
<table><tr><th>Dieta de manutención</th><th>En España</th><th>En el extranjero</th></tr>
<tr><td>Sin dormir fuera</td><td>26,67 € al día</td><td>48,08 € al día</td></tr>
<tr><td>Durmiendo fuera (pernocta)</td><td>53,34 € al día</td><td>91,35 € al día</td></tr>
<tr><td>Hotel (estancia)</td><td colspan="2">Lo que se justifique con la factura</td></tr></table>
<p class="note">Solo están exentas si el desplazamiento a un mismo municipio no pasa de nueve meses seguidos y la empresa puede justificar el día y el motivo del viaje. Si se pasa del límite, solo tributa la parte que excede.</p>
<h2>Ejemplo</h2><p>Vas a ver a un cliente a 90 km y vuelves en el día: 180 km. A 0,26 € son <b>46,80 €</b>, más 6 € de aparcamiento: 52,80 € exentos. Comes fuera y la empresa te paga 30 € de dieta: 26,67 € están exentos y <b>3,33 € tributan</b> como sueldo. Con un coche que gasta 6,5 litros a los 100 km y el litro a 1,55 €, la gasolina del viaje te ha costado unos 18 €, así que los 0,26 € cubren el combustible y dejan unos 28,67 € para el desgaste, el seguro y el mantenimiento del coche.</p>
<h2>¿Cubren los 0,26 € lo que cuesta tu coche?</h2><p>En combustible, casi siempre: un coche de gasolina normal gasta entre 0,07 y 0,12 € por km. Pero si sumas el seguro, los impuestos, el taller, los neumáticos y lo que pierde de valor, el coste total de un coche suele estar <b>entre 0,25 y 0,45 € por km</b>, sobre todo si haces pocos kilómetros al año. Calcula el tuyo con la <a href="coste-por-km.html">calculadora de coste por kilómetro</a> o con <a href="coste-anual-coche.html">cuánto cuesta mantener un coche</a>. Para un viaje concreto con peajes y ocupantes, usa el <a href="coste-viaje-coche.html">coste de un viaje en coche</a>.</p>""",
[("¿A cuánto se paga el kilometraje en 2026?", "Hasta 0,26 € por kilómetro están exentos de IRPF si usas tu coche en un desplazamiento por trabajo, más los peajes y el aparcamiento justificados (Orden HFP/792/2023). La empresa o el convenio pueden pagar más o menos; lo que pase de 0,26 € tributa como salario."),
 ("¿La empresa está obligada a pagar 0,26 € por km?", "No. Los 0,26 € son el límite exento de impuestos, no un mínimo obligatorio. Lo que te paguen depende de tu contrato o tu convenio colectivo. Si te pagan menos, la diferencia no se puede deducir en la renta como trabajador por cuenta ajena."),
 ("¿Se paga el kilometraje de casa al trabajo?", "El trayecto habitual de casa a tu centro de trabajo no es un desplazamiento exento: si la empresa te lo paga, tributa como salario. Los 0,26 € exentos son para ir a un lugar distinto de tu centro de trabajo, como un cliente, otra sede o una obra."),
 ("¿Cuánto es la dieta exenta en 2026?", "En España, 26,67 € al día si no duermes fuera y 53,34 € si pernoctas; en el extranjero, 48,08 € y 91,35 €. El hotel está exento por lo que se justifique con la factura. Lo que la empresa pague por encima de esos límites tributa.")],
"¿A cuánto se paga el kilometraje?",
"""let MED=null;
function calc(){const km=v('km'),pk=v('pk'),pe=v('pe'),ap=v('ap'),ex=document.getElementById('dz').value=='ex',ds=Math.max(0,Math.round(v('ds'))),dc=Math.max(0,Math.round(v('dc'))),pd=v('pd'),co=v('co'),pl=v('pl');
if(km<0||pk<0){show('r','Escribe los kilómetros y lo que te paga la empresa por km.');return;}
const LK=0.26,L1=ex?48.08:26.67,L2=ex?91.35:53.34;
const kmP=km*pk,kmE=Math.min(pk,LK)*km,kmT=kmP-kmE,gas=km*co/100*pl;
const dP=(ds+dc)*pd,dE=ds*Math.min(pd,L1)+dc*Math.min(pd,L2),dT=dP-dE;
const tot=kmP+pe+ap+dP,exe=kmE+pe+ap+dE,tri=kmT+dT;
let h='Te deben pagar:<b class="big">'+eur(tot)+'</b>Exento de IRPF: <b>'+eur(exe)+'</b> · Tributa como sueldo: <b>'+eur(tri)+'</b>';
h+='<br>Kilometraje: '+nf(km,0)+' km × '+nf(pk,3)+' € = <b>'+eur(kmP)+'</b>'+(pk>LK?' (tributan '+eur(kmT)+': lo que pasa de 0,26 €/km)':pk<LK?' · A 0,26 €/km serían '+eur(km*LK)+' exentos: te pagan '+eur(km*LK-kmP)+' menos del máximo':' · justo el máximo exento')+(pe+ap>0?' · Peajes y aparcamiento: '+eur(pe+ap)+' (exentos)':'');
if(ds+dc>0)h+='<br>Dietas: '+(ds+dc)+' día'+(ds+dc==1?'':'s')+' × '+eur(pd)+' = '+eur(dP)+' · Límite exento '+(ex?'en el extranjero':'en España')+': '+eur(L1)+' sin pernocta y '+eur(L2)+' con pernocta'+(dT>0?' · <b>tributan '+eur(dT)+'</b>':' · todo exento');
if(co>0&&pl>0&&km>0)h+='<br>Gasolina del desplazamiento: <b>'+eur(gas)+'</b> ('+nf(co/100*pl,3)+' €/km). '+(kmP>=gas?'Lo que te pagan por km cubre el combustible y te deja '+eur(kmP-gas)+' para el desgaste y el resto de gastos del coche.':'Lo que te pagan por km <b>no cubre ni el combustible</b>: te faltan '+eur(gas-kmP)+'.');
show('r',h);}
document.querySelectorAll('.card input,.card select').forEach(x=>x.addEventListener(x.tagName=='SELECT'?'change':'input',()=>calc()));
fetch('carb/index.json').then(r=>r.json()).then(j=>{if(!j.medias||!j.medias.g95)return;document.getElementById('pl').value=j.medias.g95.toFixed(3).replace('.',',');document.getElementById('pn').innerHTML='Precio: media de la gasolina 95 en España según el Ministerio para la Transición Ecológica ('+(j.fecha||'').split(' ')[0]+'). Si tu coche es diésel o repostas en otra gasolinera, escribe tu precio.';calc();}).catch(()=>{});
calc();"""))
for _k, _t in enumerate(P):
    if _t[0] == "coste-por-km":
        _l = list(_t)
        _l[3] = _l[3].replace("Compara esa cifra con tu coste por km total:", 'Calcula lo que te corresponde cobrar por un desplazamiento, con dietas y lo que tributa, en <a href="kilometraje-dietas.html">¿a cuánto se paga el kilometraje?</a> Compara esa cifra con tu coste por km total:', 1)
        P[_k] = tuple(_l)
    if _t[0] in ("coste-viaje-coche", "tiempo-viaje-coche", "coste-anual-coche"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿Es un viaje de trabajo con tu coche? La empresa puede pagarte hasta 0,26 € por km sin que tribute, más peajes y aparcamiento: calcula cuánto te corresponde y las dietas en <a href="kilometraje-dietas.html">¿a cuánto se paga el kilometraje en 2026?</a></p>'
        P[_k] = tuple(_l)

# --- Nueva (29/11/2026, 13:23): cuánto desgrava un autónomo por el coche: IVA (presunción del 50 %, art. 95.Tres Ley 37/1992), IRPF solo con afectación exclusiva (art. 22 RIRPF) y amortización máxima del 16 % (tabla de estimación directa simplificada; hasta el doble en usados) ---
S['tools'].insert(6, ("desgravar-coche-autonomo", "¿Cuánto desgrava un autónomo por el coche?", "IVA que recuperas de la compra y los gastos, amortización en el IRPF y ahorro real según el uso.", "Autónomos"))
S['aff']["desgravar-coche-autonomo"] = SEG + amz("libro registro gastos autonomos", "Libros de registro y agendas para autónomos") + amz("soporte movil coche", "Soportes de móvil para el coche")
P.append(("desgravar-coche-autonomo", "¿Cuánto desgrava un autónomo por el coche? Calculadora de IVA e IRPF 2026 | CocheCuentas",
"Calcula cuánto IVA recuperas como autónomo al comprar un coche y en gasolina, taller o parking, cuánto puedes amortizar en el IRPF y el ahorro real según el uso: mixto, exclusivo, comercial, taxi o VTC.",
"""<p class="lead">Pon el precio del coche sin IVA, el uso que le das y tus gastos del año. Calculamos cuánto IVA puedes deducir, cuánto puedes meter como gasto en el IRPF (amortización y gastos) y lo que te ahorras con tu tipo de IRPF.</p>
<div class="card"><label for="us">¿Cómo usas el coche?</label><select id="us"><option value="m" selected>Para el trabajo y también para uso personal (lo más habitual)</option><option value="e">Solo para la actividad, y puedo probarlo (afectación exclusiva)</option><option value="x">Taxi, VTC, autoescuela, agente comercial, vigilancia o vehículo mixto para mercancías</option></select>
<div class="row"><div><label for="pc">Precio del coche sin IVA (€)</label><input id="pc" inputmode="decimal" value="20000"></div>
<div><label for="nu">Estado</label><select id="nu"><option value="16">Nuevo: amortización hasta el 16 % al año</option><option value="32">Usado: hasta el 32 % al año</option></select></div>
<div><label for="co">Amortización que aplicas (% al año)</label><input id="co" inputmode="decimal" value="16"></div>
<div><label for="pi">IVA que deduces (%): 50 salvo que pruebes más</label><input id="pi" inputmode="decimal" value="50"></div>
<div><label for="gc">Combustible o carga al año, sin IVA (€)</label><input id="gc" inputmode="decimal" value="1500"></div>
<div><label for="gt">Taller, neumáticos y revisiones al año, sin IVA (€)</label><input id="gt" inputmode="decimal" value="400"></div>
<div><label for="gp">Parking y peajes al año, sin IVA (€)</label><input id="gp" inputmode="decimal" value="200"></div>
<div><label for="gs">Seguro al año (€, no lleva IVA)</label><input id="gs" inputmode="decimal" value="500"></div>
<div><label for="tm">Tu tipo marginal de IRPF (%)</label><input id="tm" inputmode="decimal" value="30"></div></div>
<button onclick="calc()">Calcular lo que desgravo</button><div class="res" id="r" aria-live="polite"></div></div>
<p class="note">Cálculo orientativo con IVA general del 21 %. El tipo marginal es el porcentaje de IRPF que pagas por tus últimos euros de beneficio (entre el 19 % y el 47 % según tus ingresos y tu comunidad); en el resultado lo usamos para calcular el ahorro de impuestos. Confirma tu caso con tu gestoría.</p>
<h2>IVA: la regla del 50 %</h2><p>La Ley del IVA (artículo 95) presume que un turismo que compra un autónomo está afecto a la actividad en un <b>50 %</b>: puedes deducir la mitad del IVA de la compra y de los gastos ligados al coche (combustible, taller, neumáticos, parking, peajes) sin demostrar nada más, siempre con factura a tu nombre. Para deducir más tienes que probar un uso mayor, algo que Hacienda revisa con lupa. Hay vehículos que se presumen afectos al <b>100 %</b>: los mixtos para transporte de mercancías, los de transporte de viajeros (taxi, VTC), autoescuela, vigilancia y los que usan los representantes o agentes comerciales para sus desplazamientos. El seguro no lleva IVA, así que ahí no hay nada que deducir.</p>
<h2>IRPF: todo o nada</h2><p>En la renta la regla es más dura: el Reglamento del IRPF (artículo 22) no admite la afectación parcial de un coche. Si lo usas también para ir al súper o de vacaciones, <b>no puedes deducir ni la amortización ni los gastos</b> en el IRPF, aunque sí la mitad del IVA. Solo si está afecto en exclusiva a la actividad, o es uno de los vehículos de la lista anterior, puedes amortizarlo y meter como gasto combustible, seguro, taller y demás.</p>
<p><b>Amortización:</b> en estimación directa simplificada, los elementos de transporte se amortizan como máximo un <b>16 % al año</b> (periodo máximo de 14 años); si el coche es usado, se puede aplicar hasta el doble. La base es el precio sin IVA más la parte del IVA que no hayas podido deducir. <b>Fórmula:</b> amortización anual = (precio sin IVA + IVA no deducido) × coeficiente; ahorro en el IRPF = (amortización + gastos) × tipo marginal.</p>
<p><b>Ejemplo:</b> un coche de 20.000 € + IVA (4.200 €) de uso mixto: recuperas 2.100 € de IVA en la declaración trimestral y la mitad del IVA de la gasolina y el taller, pero nada en el IRPF. El mismo coche usado por un agente comercial: recupera los 4.200 € de IVA y amortiza 3.200 € al año durante algo más de seis años, que con un tipo del 30 % son 960 € menos de IRPF cada año, más los gastos.</p>
<table><tr><th>Uso</th><th>IVA de la compra y los gastos</th><th>Amortización y gastos en el IRPF</th></tr>
<tr><td>Mixto (trabajo y personal)</td><td>50 % (más si lo pruebas)</td><td>No</td></tr>
<tr><td>Exclusivo para la actividad</td><td>El % que pruebes, hasta el 100 %</td><td>Sí, si puedes demostrarlo</td></tr>
<tr><td>Taxi, VTC, autoescuela, comercial, mixto de mercancías</td><td>100 %</td><td>Sí</td></tr></table>
<h2>¿Comprar, financiar o renting?</h2><p>Con renting o leasing la regla del IVA es la misma (50 % de la cuota en uso mixto) y la cuota solo es gasto en el IRPF con afectación exclusiva. Compara el coste total en <a href="renting-vs-compra.html">renting o compra</a> y la cuota del préstamo en la <a href="cuota-financiacion-coche.html">calculadora de financiación</a>. Si lo que haces es usar tu coche personal para la empresa como asalariado, lo que te corresponde es el <a href="kilometraje-dietas.html">kilometraje exento de 0,26 €/km</a>. Y para saber cuánto valdrá el coche cuando lo vendas, mira su <a href="depreciacion-coche.html">depreciación</a>.</p>
<p class="note">Fuentes: Ley 37/1992 del IVA (art. 95.Tres) y Reglamento del IRPF (art. 22), en el <a href="https://www.boe.es/buscar/act.php?id=BOE-A-1992-28740" rel="noopener" target="_blank">BOE</a>; información de la <a href="https://sede.agenciatributaria.gob.es/" rel="noopener" target="_blank">Agencia Tributaria</a>.</p>""",
[("¿Un autónomo puede desgravarse el coche?", "En el IVA, sí: la ley presume un uso profesional del 50 % y puedes deducir la mitad del IVA de la compra y de los gastos del coche con factura a tu nombre. En el IRPF solo si el coche está afecto en exclusiva a la actividad o es taxi, VTC, autoescuela, de un agente comercial o mixto para mercancías."),
 ("¿Puedo deducir la gasolina siendo autónomo?", "El IVA de la gasolina, en la misma proporción que el coche (normalmente el 50 %) y con factura completa a tu nombre, no con el tique. Como gasto en el IRPF, solo si el coche está afecto en exclusiva o es uno de los vehículos con presunción del 100 %."),
 ("¿Cuántos años se amortiza un coche de autónomo?", "En estimación directa simplificada, el coeficiente máximo para elementos de transporte es el 16 % anual, así que como mínimo algo más de 6 años, y el periodo máximo es de 14 años. Un coche usado puede amortizarse hasta al doble de ritmo."),
 ("¿Qué pasa si Hacienda descubre que uso el coche para fines personales?", "Si te has deducido en el IRPF la amortización y los gastos de un coche que no está afecto en exclusiva, Hacienda puede regularizarlo con intereses y sanción. En el IVA, si dedujiste más del 50 % sin poder probarlo, te pedirá la diferencia.")],
"¿Cuánto desgrava un autónomo por el coche?",
"""function calc(){const us=document.getElementById('us').value,pc=v('pc'),iv=pc*0.21,tm=v('tm')/100,mx=+document.getElementById('nu').value;
let co=Math.min(v('co'),mx);const pi=us=='x'?1:Math.min(100,Math.max(0,v('pi')))/100,gi=v('gc')+v('gt')+v('gp'),gs=v('gs');
if(pc<=0){show('r','Escribe el precio del coche sin IVA.');return;}
const ivc=iv*pi,ivg=gi*0.21*pi,irpf=us!='m',base=pc+iv-ivc,am=irpf?base*co/100:0,gas=irpf?gi+gi*0.21*(1-pi)+gs:0,ah=(am+gas)*tm;
const an=co>0?Math.ceil(100/co*10)/10:0;
show('r','IVA que recuperas al comprarlo:<b class="big">'+eur(ivc)+'</b>'+nf(pi*100,0)+' % de los '+eur(iv)+' de IVA · IVA de los gastos del año: <b>'+eur(ivg)+'</b><br>'+(irpf?'Amortización en el IRPF: <b>'+eur(am)+' al año</b> ('+nf(co,1)+' % de '+eur(base)+', unos '+nf(an,1)+' años) · Gastos deducibles: '+eur(gas)+'<br>Ahorro en el IRPF con tu tipo del '+nf(tm*100,0)+' %: <b>'+eur(ah)+' al año</b> · Primer año, IVA + IRPF: <b>'+eur(ivc+ivg+ah)+'</b>':'En el IRPF no puedes deducir la amortización ni los gastos: un coche de uso mixto no admite afectación parcial. Ahorro total del primer año (solo IVA): <b>'+eur(ivc+ivg)+'</b>')+(v('co')>mx?'<br>Hemos limitado la amortización al máximo del '+mx+' %.':''));}
document.getElementById('nu').addEventListener('change',()=>{document.getElementById('co').value=document.getElementById('nu').value;calc();});
document.getElementById('us').addEventListener('change',()=>{const u=document.getElementById('us').value;document.getElementById('pi').value=u=='m'?50:100;});
document.querySelectorAll('.card input,#us').forEach(x=>x.addEventListener(x.tagName=='SELECT'?'change':'input',()=>calc()));calc();"""))
for _k, _t in enumerate(P):
    if _t[0] in ("renting-vs-compra", "kilometraje-dietas", "cuota-financiacion-coche"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿Eres autónomo? Calcula <a href="desgravar-coche-autonomo.html">cuánto puedes desgravar por el coche</a>: el IVA de la compra y los gastos, y la amortización en el IRPF.</p>'
        P[_k] = tuple(_l)

# --- Mejora (29/11/2026, 13:23): depreciación (segunda página con visitas tras el historial): «¿cuánto vale mi coche?» en título y descripción, tres formas de saber lo que vale hoy y enlaces a transferencia y autónomos ---
for _k, _t in enumerate(P):
    if _t[0] == "depreciacion-coche":
        _l = list(_t)
        _l[1] = "Depreciación de un coche: ¿cuánto vale mi coche hoy y dentro de 1, 3 o 5 años? | CocheCuentas"
        _l[2] = "¿Cuánto vale mi coche? Calcula la depreciación de tu coche: lo que vale hoy y dentro de 1, 3 o 5 años, cuánto pierde cada año y el valor según las tablas de Hacienda. Para vender o comprar usado."
        _l[3] = _l[3] + """<h2>Tres formas de saber cuánto vale tu coche hoy</h2><ol><li><b>Por depreciación</b>, con esta calculadora: pon lo que te costó y los años que tiene. Da una buena estimación de la tendencia, pero no conoce el estado, los kilómetros ni la demanda de tu modelo.</li>
<li><b>Por el valor fiscal de Hacienda</b>: es el precio medio de venta que publica cada año el Ministerio de Hacienda para cada modelo, multiplicado por un porcentaje según la antigüedad. Es el valor mínimo que se usa para el impuesto de la <a href="transferencia-coche.html">transferencia entre particulares</a>, y suele quedar por debajo del precio real en coches con mucha demanda.</li>
<li><b>Por el mercado</b>: busca anuncios del mismo modelo, motor, año y kilometraje parecido en varias webs de coches de segunda mano y quédate con la mediana, no con el más caro. Un concesionario que lo compra para revenderlo te ofrecerá entre un 15 y un 25 % menos que el precio de venta entre particulares.</li></ol>
<p>Antes de poner precio, revisa qué datos ve el comprador en el <a href="historial-coche-matricula.html">historial del coche por matrícula</a> (etiqueta ambiental, año aproximado de matriculación y cómo pedir el informe completo de la DGT). Si eres autónomo y el coche es de la actividad, la amortización fiscal es otra cosa distinta: mira <a href="desgravar-coche-autonomo.html">cuánto desgrava un autónomo por el coche</a>.</p>"""
        _l[4] = list(_l[4]) + [("¿Cómo sé cuánto vale mi coche para venderlo?", "Combina tres referencias: la estimación por depreciación de esta calculadora, el valor fiscal de Hacienda (precio medio de venta del modelo por el porcentaje de su antigüedad) y los anuncios de coches iguales con año y kilómetros parecidos. El precio realista entre particulares suele estar cerca de la mediana de esos anuncios.")]
        P[_k] = tuple(_l)

# --- Nueva (29/11/2026, 21:23): ¿coche, tren, autobús o avión? Coste total y por persona con el precio medio del combustible de hoy (carb/index.json, Ministerio) y los billetes que encuentres ---
S['tools'].insert(5, ("coche-o-tren", "¿Coche, tren, autobús o avión?", "Qué sale más barato para tu viaje según cuántos vais, con el precio del combustible de hoy.", "Coche o tren"))
S['aff']["coche-o-tren"] = amz("soporte movil coche", "Soportes de móvil para el coche") + amz("nevera portatil coche 12v", "Neveras de 12 V para viajes") + amz("organizador maletero coche", "Organizadores de maletero")
P.append(("coche-o-tren", "¿Coche, tren, autobús o avión? Qué sale más barato para tu viaje | CocheCuentas",
"Calcula si te sale más barato ir en coche, en tren, en autobús o en avión: coste total y por persona con el precio del combustible de hoy, peajes, parking y el precio de tus billetes. Ideal para los viajes de Navidad.",
"""<p class="lead">Pon la distancia, cuántos vais y lo que cuestan los billetes que has encontrado: sabrás qué opción sale más barata en total y por persona, y a partir de cuántos viajeros compensa el coche.</p>
<div class="card"><div class="row"><div><label for="km">Distancia por carretera, solo ida (km)</label><input id="km" inputmode="decimal" value="530"></div>
<div><label for="iv">Trayecto</label><select id="iv"><option value="2">Ida y vuelta</option><option value="1">Solo ida</option></select></div>
<div><label for="pe">Personas que viajan</label><input id="pe" inputmode="numeric" value="3"></div>
<div><label for="c">Consumo del coche (L/100 km)</label><input id="c" inputmode="decimal" value="6"></div>
<div><label for="cb">Combustible</label><select id="cb"><option value="g95">Gasolina 95</option><option value="gA">Diésel (gasóleo A)</option><option value="glp">GLP (autogás)</option></select></div>
<div><label for="p">Precio del litro (€)</label><input id="p" inputmode="decimal" value="1,55"></div>
<div><label for="pj">Peajes por trayecto (€)</label><input id="pj" inputmode="decimal" value="0"></div>
<div><label for="pk">Parking en destino (€ en total)</label><input id="pk" inputmode="decimal" value="0"></div>
<div><label for="dg">Desgaste del coche (€/km, opcional)</label><input id="dg" inputmode="decimal" value="0"></div>
<div><label for="tr">Billete de tren por persona y trayecto (€)</label><input id="tr" inputmode="decimal" value="45"></div>
<div><label for="bu">Billete de autobús por persona y trayecto (€)</label><input id="bu" inputmode="decimal" value="30"></div>
<div><label for="av">Billete de avión por persona y trayecto (€)</label><input id="av" inputmode="decimal" value="60"></div>
<div><label for="ax">Extras del avión por persona y trayecto (maleta, traslados) (€)</label><input id="ax" inputmode="decimal" value="25"></div>
<div><label for="lt">Desplazamiento a la estación y en destino, por persona y trayecto (€)</label><input id="lt" inputmode="decimal" value="5"></div></div>
<p class="note" id="pn">Precio del combustible orientativo: se actualiza con la media de hoy de las gasolineras de España.</p>
<button onclick="calc()">Comparar</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>Cómo se compara</h2><p>El coste del <b>coche</b> no depende de cuántos vais: es el combustible (km × consumo ÷ 100 × precio del litro), más peajes, parking y, si quieres contarlo, el desgaste (neumáticos, aceite y mantenimiento, unos 0,03-0,06 € por km en un turismo). Ese total se divide entre los viajeros. En el <b>tren, el autobús y el avión</b> pagas por persona: billete más lo que cuesta llegar a la estación o al aeropuerto y moverte en destino, y en el avión la maleta facturada si la necesitas. Por eso el coche gana cuantos más vais, y el transporte público cuando viajas solo o en pareja.</p>
<p><b>Ejemplo:</b> de Madrid a Sevilla son unos 530 km. Ida y vuelta con un coche que gasta 6 L/100 km y la gasolina a 1,55 € son 63,6 litros: unos 99 € para todo el coche, 33 € por persona si vais tres. En tren, a 45 € el trayecto más 5 € de desplazamientos, serían 100 € por persona ida y vuelta, 300 € entre los tres; en autobús, 210 €. Viajando solo, el coche (99 €) sale prácticamente igual que el tren (100 €) y bastante más caro que el autobús (70 €).</p>
<h2>Lo que no sale en el precio</h2><ul><li><b>Tiempo</b>: el tren de alta velocidad suele ganar en trayectos de 300 a 600 km de centro a centro. El avión solo compensa en distancias largas, sumando la ida al aeropuerto y la espera. Calcula la hora de llegada en coche con la <a href="tiempo-viaje-coche.html">calculadora del tiempo de viaje con paradas</a>.</li>
<li><b>Flexibilidad y equipaje</b>: con el coche llevas los regalos de Navidad y te mueves en destino, pero también conduces cansado: para cada 2 horas o 200 km.</li>
<li><b>Precio dinámico</b>: los billetes de tren y avión suben mucho en los días de más demanda (antes de Nochebuena, Nochevieja y Reyes). Compara con los precios reales de tus fechas, no con los del folleto.</li></ul>
<p>Si vais en coche, mira dónde repostar en las <a href="gasolineras-baratas.html">gasolineras más baratas de tu ruta</a> y reparte los gastos con el <a href="coste-viaje-coche.html">calculador del coste del viaje por persona</a>.</p>""",
[("¿Qué es más barato, ir en coche o en tren?", "Depende sobre todo de cuántos vais. El coste del coche (combustible, peajes y parking) se reparte entre los viajeros, mientras que el tren se paga por persona. Para un trayecto de 500 km, el coche suele salir más barato desde 2 viajeros y casi siempre desde 3, salvo que encuentres billetes de tren muy baratos."),
 ("¿Cuánto cuesta ir de Madrid a Barcelona en coche?", "Son unos 620 km por autovía. Con un consumo de 6 L/100 km y la gasolina a 1,55 € el litro, el combustible sale por unos 58 € por trayecto, más peajes si usas autopistas de pago y el parking en destino."),
 ("¿Hay que contar el desgaste del coche?", "Para comparar de forma justa, sí: cada km gasta neumáticos, aceite, frenos y acelera la depreciación. En un turismo medio supone unos 3-6 céntimos por km sin contar el seguro ni el impuesto, que pagas igual aunque no viajes. En la calculadora es opcional."),
 ("¿Cuándo compensa el avión?", "En trayectos largos (más de 700-800 km o islas) y viajando solo o en pareja. Suma siempre la maleta facturada si la necesitas y el transporte hasta el aeropuerto, que en muchas ciudades está lejos del centro.")],
"¿Coche, tren, autobús o avión? Qué sale más barato",
"""function calc(){const km=v('km')*(+document.getElementById('iv').value),n=Math.max(1,Math.round(v('pe'))),t=+document.getElementById('iv').value;
if(km<=0){show('r','Escribe la distancia del viaje.');return;}
const l=km*v('c')/100,co=l*v('p')+v('pj')*t+v('pk')+v('dg')*km,lt=v('lt')*t;
const op=[['Coche',co,co/n]];if(v('tr')>0)op.push(['Tren',(v('tr')*t+lt)*n,v('tr')*t+lt]);if(v('bu')>0)op.push(['Autobús',(v('bu')*t+lt)*n,v('bu')*t+lt]);if(v('av')>0)op.push(['Avión',((v('av')+v('ax'))*t+lt)*n,(v('av')+v('ax'))*t+lt]);
op.sort((a,b)=>a[1]-b[1]);const b=op[0],s=op[1];
let h='Lo más barato para '+n+(n==1?' persona':' personas')+':<b class="big">'+b[0]+': '+eur(b[1])+'</b>'+eur(b[2])+' por persona'+(s?' · Ahorras '+eur(s[1]-b[1])+' frente a '+s[0].toLowerCase():'');
h+='<table><tr><th>Opción</th><th>Total</th><th>Por persona</th></tr>'+op.map(o=>'<tr><td>'+o[0]+'</td><td><b>'+eur(o[1])+'</b></td><td>'+eur(o[2])+'</td></tr>').join('')+'</table>';
h+='Coche: '+nf(km,0)+' km, '+nf(l,1)+' litros ('+eur(l*v('p'))+' de combustible). Tiempo al volante aproximado: '+nf(km/t/90,1)+' h por trayecto a 90 km/h de media con paradas.';
const pub=op.filter(o=>o[0]!='Coche').sort((a,b)=>a[2]-b[2])[0];if(pub){const m=Math.ceil(co/pub[2]-1e-9);h+='<br>El coche sale más barato que el '+pub[0].toLowerCase()+' a partir de <b>'+m+(m==1?' viajero':' viajeros')+'</b>.';}
show('r',h);}
document.querySelectorAll('.card input,.card select').forEach(x=>x.addEventListener(x.tagName=='SELECT'?'change':'input',()=>calc()));
let MED=null;function pz(){const k=document.getElementById('cb').value;if(MED&&MED[k]){document.getElementById('p').value=MED[k].toFixed(3).replace('.',',');}calc();}
document.getElementById('cb').addEventListener('change',pz);
fetch('carb/index.json').then(r=>r.json()).then(j=>{if(!j.medias)return;MED=j.medias;pz();document.getElementById('pn').innerHTML='Precio: media de las gasolineras de España según el Ministerio para la Transición Ecológica ('+(j.fecha||'').split(' ')[0]+'). Mira el de tu ruta en <a href="gasolineras-baratas.html">gasolineras más baratas</a>.';}).catch(()=>{});
calc();"""))
for _k, _t in enumerate(P):
    if _t[0] in ("coste-viaje-coche", "tiempo-viaje-coche", "coste-por-km"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿Dudas entre ir en coche o en transporte público? Compara <a href="coche-o-tren.html">coche, tren, autobús y avión</a>: coste total y por persona, y a partir de cuántos viajeros compensa el coche.</p>'
        P[_k] = tuple(_l)
S['home_intro'] = S['home_intro'].replace('<a href="calculadora-alcoholemia.html">Alcoholemia</a>', '<a href="coche-o-tren.html">Coche o tren en Navidad</a><a href="calculadora-alcoholemia.html">Alcoholemia</a>', 1)
S['home_intro'] = S['home_intro'].replace('<a href="etiqueta-dgt.html">Etiqueta DGT</a><a href="#contratos">', '<a href="#contratos">', 1)

# --- Mejora (29/11/2026, 21:23): gasolineras baratas (página clave y con poco texto): cuándo y dónde repostar más barato, por qué cambian los precios, cuánto se ahorra al año y más FAQ (sin tocar la carga de datos) ---
for _k, _t in enumerate(P):
    if _t[0] == "gasolineras-baratas":
        _l = list(_t)
        _l[3] = _l[3] + """<h2>Cómo pagar menos cada vez que repostas</h2><p>Entre la gasolinera más cara y la más barata de una misma ciudad suele haber <b>15-25 céntimos por litro</b>, y en las áreas de servicio de autopista la diferencia puede ser mayor. En un depósito de 50 litros son entre 7 y 12 € cada vez. Un conductor que reposta dos veces al mes se ahorra así entre 170 y 300 € al año solo eligiendo dónde llenar.</p>
<ul><li><b>Gasolineras automáticas y de hipermercado</b>: suelen estar entre las más baratas porque tienen menos costes de personal. Comprueba el precio en la lista de arriba, porque no siempre es así.</li>
<li><b>Antes de salir a la autopista</b>: reposta en tu ciudad o en un pueblo cercano a la salida. Las estaciones de servicio en ruta suelen ser de las más caras.</li>
<li><b>Llena el depósito</b> cuando encuentres un buen precio, en vez de echar poco en cualquier sitio.</li>
<li><b>Tarjetas y apps de descuento</b>: algunas marcas descuentan céntimos por litro; súmalo al precio de la lista para comparar.</li></ul>
<h2>Por qué cambian los precios</h2><p>El precio de la gasolina y el diésel depende de la cotización internacional del petróleo y de los combustibles refinados, del cambio euro-dólar, de los impuestos (el impuesto especial de hidrocarburos y el 21 % de IVA son casi la mitad del precio) y del margen de cada gasolinera, que es lo que hace que estaciones a pocos kilómetros tengan precios distintos. Las gasolineras están obligadas a comunicar sus precios al Ministerio para la Transición Ecológica, que es de donde salen los datos de esta página.</p>
<p>¿Vas a hacer un viaje? Calcula <a href="coste-viaje-coche.html">cuánto gastarás en combustible</a> o compara si te sale más barato ir en <a href="coche-o-tren.html">coche, tren o autobús</a>. Y para saber cuánto gasta tu coche, apunta tus repostajes en la <a href="consumo-real-coche.html">calculadora del consumo real</a>.</p>"""
        _l[4] = list(_l[4]) + [("¿Cuánto me ahorro al año repostando en la gasolinera más barata?", "Con 15 céntimos menos por litro y dos depósitos de 50 litros al mes, unos 180 € al año. Con un coche que gasta poco o si haces pocos km, menos; si conduces mucho, bastante más.")]
        P[_k] = tuple(_l)

# --- Nueva (30/11/2026, 6:23): ¿cuánto cuesta llenar el depósito hoy? Con los precios del Ministerio (carb/index.json y carb/pXX.json): media de España, de tu provincia, la más barata y la más cara; km de autonomía ---
S['tools'].insert(3, ("llenar-deposito", "¿Cuánto cuesta llenar el depósito hoy?", "Lo que pagas por llenar el depósito de gasolina o diésel en tu provincia, en la gasolinera más barata y en la más cara.", "Llenar depósito"))
S['aff']["llenar-deposito"] = amz("bidon gasolina homologado 10 litros", "Bidones homologados") + amz("soporte movil coche", "Soportes de móvil para el coche") + amz("compresor aire coche portatil", "Compresores para neumáticos")
P.append(("llenar-deposito", "¿Cuánto cuesta llenar el depósito hoy? Gasolina y diésel por provincia | CocheCuentas",
"Calcula cuánto cuesta llenar el depósito de gasolina o diésel hoy con los precios oficiales del Ministerio: media de España, de tu provincia y en la gasolinera más barata y más cara, y cuántos km haces con él.",
"""<p class="lead">Elige el combustible, el tamaño del depósito y tu provincia. Con los precios oficiales de hoy de todas las gasolineras verás cuánto cuesta llenarlo, cuánto te ahorras en la más barata de tu provincia y cuántos kilómetros vas a hacer con él.</p>
<div class="card"><div class="row"><div><label for="cb">Combustible</label><select id="cb"><option value="g95" selected>Gasolina 95</option><option value="gA">Diésel (gasóleo A)</option><option value="g98">Gasolina 98</option><option value="glp">GLP (autogás)</option></select></div>
<div><label for="tp">Tipo de coche</label><select id="tp"><option value="40">Urbano pequeño (unos 40 l)</option><option value="50" selected>Compacto (unos 50 l)</option><option value="55">Berlina o SUV compacto (unos 55 l)</option><option value="65">SUV grande o monovolumen (unos 65 l)</option><option value="80">Todoterreno o furgoneta (unos 80 l)</option></select></div>
<div><label for="li">Capacidad del depósito (litros)</label><input id="li" inputmode="decimal" value="50"></div>
<div><label for="ni">¿Cuánto le queda?</label><select id="ni"><option value="0">Nada (depósito vacío)</option><option value="0.1" selected>En reserva (una décima parte)</option><option value="0.25">Un cuarto</option><option value="0.5">La mitad</option><option value="0.75">Tres cuartos</option></select></div>
<div><label for="co">Consumo de tu coche (l/100 km)</label><input id="co" inputmode="decimal" value="6,5"></div>
<div><label for="pv">Provincia</label><select id="pv"><option value="">Cargando provincias…</option></select></div>
<div><label for="p">Precio por litro (€)</label><input id="p" inputmode="decimal" value="1,55"></div></div>
<p class="note" id="pn">Cargando los precios de hoy del Ministerio para la Transición Ecológica…</p>
<button onclick="calc()">Calcular</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>Cómo se calcula lo que cuesta llenar el depósito</h2><p>Es una multiplicación, pero con dos matices que casi nadie tiene en cuenta: casi nunca llenas el depósito desde cero (lo normal es repostar cuando entra en reserva, con 5-8 litros dentro) y el precio cambia mucho de una gasolinera a otra de la misma provincia, a menudo más de 20 céntimos por litro.</p>
<p><b>Fórmula:</b> coste = litros que caben × precio por litro, donde los litros que caben = capacidad del depósito × (1 − lo que le queda). Los kilómetros que haces con ese repostaje = litros ÷ consumo × 100.</p>
<p><b>Ejemplo:</b> un compacto con un depósito de 50 litros que entra en reserva con 5 litros admite 45 litros. A 1,55 €/l son <b>69,75 €</b>; si en tu provincia la más barata está a 1,42 €/l y la más cara a 1,72 €/l, llenar en una u otra va de 63,90 € a 77,40 €: 13,50 € de diferencia en un solo repostaje, más de 300 € al año si repostas cada dos semanas. Con un consumo de 6,5 l/100 km, esos 45 litros dan para unos 690 km.</p>
<table><tr><th>Depósito</th><th>A 1,45 €/l</th><th>A 1,55 €/l</th><th>A 1,65 €/l</th></tr>
<tr><td>40 litros</td><td>58,00 €</td><td>62,00 €</td><td>66,00 €</td></tr><tr><td>50 litros</td><td>72,50 €</td><td>77,50 €</td><td>82,50 €</td></tr>
<tr><td>60 litros</td><td>87,00 €</td><td>93,00 €</td><td>99,00 €</td></tr><tr><td>70 litros</td><td>101,50 €</td><td>108,50 €</td><td>115,50 €</td></tr></table>
<p class="note">Depósito lleno desde vacío. La calculadora usa el precio real de hoy: la media de todas las gasolineras de España y de tu provincia según el geoportal del <a href="https://geoportalgasolineras.es/" rel="noopener" target="_blank">Ministerio para la Transición Ecológica</a>, que las gasolineras están obligadas a mantener al día.</p>
<h2>Cómo pagar menos cada vez que llenas</h2><ul><li>Busca la más barata cerca de ti en el mapa de <a href="gasolineras-baratas.html">gasolineras baratas</a>: las de supermercados y las automáticas (low cost) suelen estar 10-20 céntimos por debajo de las de autopista.</li>
<li>Evita repostar en la autopista en los viajes de Navidad: llena antes de salir y calcula el combustible del trayecto con el <a href="coste-viaje-coche.html">coste del viaje en coche</a>.</li>
<li>No esperes a ir en la reserva hasta el último litro: no ahorras nada y puedes dañar la bomba de combustible.</li>
<li>Conduce suave y lleva las ruedas bien infladas: tu <a href="consumo-real-coche.html">consumo real</a> puede bajar un 10-15 %.</li></ul>
<p>¿Quieres saber cuánto te cuesta cada kilómetro, con seguro y mantenimiento? Mira el <a href="coste-por-km.html">coste por km</a> o el <a href="coste-anual-coche.html">coste anual de tu coche</a>.</p>""",
[("¿Cuánto cuesta llenar el depósito de gasolina?", "Depende del tamaño y del precio del día: un depósito de 50 litros a 1,55 €/l cuesta 77,50 € lleno desde vacío y unos 70 € si repostas en reserva. La calculadora usa el precio medio de hoy en España y en tu provincia según el Ministerio."),
 ("¿Cuántos litros tiene el depósito de un coche?", "Un urbano pequeño suele tener entre 35 y 45 litros, un compacto unos 50, una berlina o un SUV mediano entre 55 y 65 y un todoterreno o una furgoneta 70-80 litros. El dato exacto viene en el manual y en la ficha técnica de tu modelo."),
 ("¿Cuántos litros quedan cuando se enciende la reserva?", "En la mayoría de los coches, entre 5 y 8 litros, lo que da para unos 50-100 km. Cambia según el modelo: el manual lo indica. No conviene apurarla de forma habitual."),
 ("¿Es más barato llenar el depósito de diésel o de gasolina?", "Depende del día: la calculadora te enseña el precio de hoy de cada uno. Aunque el litro cueste parecido, un diésel suele consumir menos, así que con el mismo depósito hace más kilómetros.")],
"¿Cuánto cuesta llenar el depósito hoy?",
"""const FI={g95:5,gA:6,g98:7,glp:8},FN={g95:'gasolina 95',gA:'diésel',g98:'gasolina 98',glp:'GLP'};let MED=null,IDX=null,PL=null,FECHA='';
const sel=id=>document.getElementById(id).value;
function calc(){const li=v('li'),ni=+sel('ni'),co=v('co'),p=v('p'),f=sel('cb'),l=li*(1-ni);
if(li<=0||p<=0){show('r','Escribe la capacidad del depósito y el precio por litro.');return;}
let h='Llenar tu depósito te cuesta:<b class="big">'+eur(l*p)+'</b>'+nf(l,1)+' litros de '+FN[f]+' a '+nf(p,3)+' €/l'+(ni>0?' (le quedaban unos '+nf(li*ni,1)+' l)':'')+'. Lleno desde vacío: '+eur(li*p)+'.';
if(co>0)h+='<br>Con un consumo de '+nf(co,1)+' l/100 km, este repostaje da para unos <b>'+nf(l/co*100,0)+' km</b> ('+nf(co*p,2)+' € cada 100 km).';
if(PL){const k=FI[f],a=PL.filter(x=>x[k]>0).sort((x,y)=>x[k]-y[k]);if(a.length){const mn=a[0],mx=a[a.length-1],md=a[Math.floor(a.length/2)][k],pr=sel('pv'),pn=(IDX.provincias.find(x=>x[0]==pr)||[0,''])[1];
h+='<table><tr><th>Dónde llenas ('+nf(l,1)+' l)</th><th>€/l</th><th>Total</th></tr><tr><td>Más barata de '+pn+': '+mn[0]+' ('+mn[2]+')</td><td>'+nf(mn[k],3)+'</td><td><b>'+eur(l*mn[k])+'</b></td></tr><tr><td>Precio típico en '+pn+' (mediana de '+a.length+' gasolineras)</td><td>'+nf(md,3)+'</td><td>'+eur(l*md)+'</td></tr>'+(MED&&MED[f]?'<tr><td>Media de España</td><td>'+nf(MED[f],3)+'</td><td>'+eur(l*MED[f])+'</td></tr>':'')+'<tr><td>Más cara de '+pn+': '+mx[0]+' ('+mx[2]+')</td><td>'+nf(mx[k],3)+'</td><td>'+eur(l*mx[k])+'</td></tr></table>';
h+='Llenando en la más barata en vez de en la típica te ahorras <b>'+eur(l*(md-mn[k]))+'</b> cada vez; si repostas cada dos semanas, unos '+eur(l*(md-mn[k])*26)+' al año. Encuéntrala en el mapa de <a href="gasolineras-baratas.html">gasolineras baratas</a>.';}
else h+='<br>En esta provincia no hay precios de '+FN[f]+' hoy.';}
show('r',h);}
function pz(){const f=sel('cb');if(MED&&MED[f])document.getElementById('p').value=MED[f].toFixed(3).replace('.',',');calc();}
function prov(){const c=sel('pv');if(!c)return;fetch('carb/p'+c+'.json').then(r=>r.json()).then(j=>{PL=j;calc();}).catch(()=>{PL=null;calc();});}
document.getElementById('tp').addEventListener('change',()=>{document.getElementById('li').value=sel('tp');calc();});
document.getElementById('cb').addEventListener('change',pz);document.getElementById('pv').addEventListener('change',prov);
['li','co','p'].forEach(id=>document.getElementById(id).addEventListener('input',()=>calc()));document.getElementById('ni').addEventListener('change',()=>calc());
fetch('carb/index.json').then(r=>r.json()).then(j=>{IDX=j;MED=j.medias||null;FECHA=(j.fecha||'').split(' ')[0];const s=document.getElementById('pv');s.innerHTML=j.provincias.map(x=>'<option value="'+x[0]+'"'+(x[0]=='28'?' selected':'')+'>'+x[1]+'</option>').join('');
document.getElementById('pn').innerHTML='Precio por litro: media de hoy en España según el Ministerio para la Transición Ecológica ('+FECHA+'). La tabla del resultado usa los precios de cada gasolinera de tu provincia. Si repostas siempre en la misma, escribe su precio.';pz();prov();}).catch(()=>{document.getElementById('pn').textContent='No hemos podido cargar los precios de hoy: escribe el precio por litro de tu gasolinera.';document.getElementById('pv').innerHTML='<option value="">No disponible</option>';calc();});
calc();"""))
for _k, _t in enumerate(P):
    if _t[0] in ("gasolineras-baratas", "coste-viaje-coche", "consumo-real-coche"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿Cuánto te va a costar el próximo repostaje? Calcula <a href="llenar-deposito.html">cuánto cuesta llenar el depósito hoy</a> en tu provincia, en la gasolinera más barata y en la más cara.</p>'
        P[_k] = tuple(_l)
S['home_intro'] = S['home_intro'].replace('<a href="gasolineras-baratas.html">Gasolineras baratas</a>', '<a href="gasolineras-baratas.html">Gasolineras baratas</a><a href="llenar-deposito.html">Llenar el depósito</a>', 1)
S['home_intro'] = S['home_intro'].replace('<a href="tiempo-viaje-coche.html">Tiempo de viaje</a>', '', 1)

# --- Mejora (30/11/2026, 6:23), por Search Console (portada en posición 12 con casi todos los clics): H1 y entradilla de la portada con «calculadoras de coche» y lo que más se usa (matrícula, gasolina, gastos) ---
S['home_intro'] = S['home_intro'].replace('Herramientas gratuitas y rápidas para saber cuánto te cuesta tu coche, qué etiqueta medioambiental le corresponde y si te compensa cambiarte al eléctrico.',
    'Calculadoras de coche gratis y al momento: consulta una matrícula, mira el precio de la gasolina de hoy y lo que cuesta llenar el depósito, calcula la gasolina de un viaje, la cuota de la financiación, los impuestos y cuánto te cuesta tu coche cada mes.', 1)
S["home_h1"] = "Calculadoras de coche: matrícula, gasolina y gastos"

# --- Mejora (01/12/2026, 6:23): etiqueta DGT (la página más corta de la web y una de las búsquedas con más volumen): título con «consultar», cómo conseguir la pegatina (5 € según la DGT), dónde se pega, si es obligatoria y qué hacer sin etiqueta; corregida la FAQ de dónde se compra (sin «estancos», que la DGT no menciona). Sin tocar la lógica de carga de dgt/ ---
for _k, _t in enumerate(P):
    if _t[0] == "etiqueta-dgt":
        _l = list(_t)
        _l[1] = "Etiqueta DGT por matrícula: consultar el distintivo ambiental gratis (0, ECO, C, B) | CocheCuentas"
        _l[2] = "Consulta gratis la etiqueta DGT de tu coche o moto con la matrícula: 0, ECO, C, B o sin etiqueta, con datos oficiales de la DGT de hoy. Cómo conseguir la pegatina, cuánto cuesta y dónde se pone."
        _old = '<p class="note">Fuente de los datos: Dirección General de Tráfico, fichero abierto de distintivos ambientales del parque de vehículos.</p>'
        assert _old in _l[3]
        _l[3] = _l[3].replace("llevar la pegatina en el parabrisas es obligatorio en muchas ciudades para circular por esas zonas.", "las ordenanzas de muchas ciudades exigen llevar la pegatina visible para circular o aparcar en esas zonas.")
        _l[3] = _l[3].replace(_old, """<h2>Cómo conseguir la pegatina y cuánto cuesta</h2><p>Primero comprueba aquí con la matrícula qué distintivo te corresponde. Después puedes conseguir la pegatina en las <b>oficinas de Correos</b>, en gestorías administrativas, en redes de talleres y en otros distribuidores autorizados, como concesionarios o fabricantes de placas de matrícula. Según la DGT, el distintivo cuesta <b>5 €</b>, aunque el precio final puede subir si te lo envían a casa o lo pide una gestoría por ti. Lleva el permiso de circulación o, al menos, la matrícula del vehículo.</p>
<h2>Dónde se pega la etiqueta</h2><p>En los turismos, en el <b>ángulo inferior derecho del parabrisas delantero</b>, por dentro, para que los agentes y las cámaras de las zonas de bajas emisiones la vean desde fuera. En las motos, en cualquier lugar visible. Si cambias el parabrisas, tendrás que pedir otra pegatina.</p>
<h2>¿Es obligatorio llevarla?</h2><p>Para la DGT, pedir y colocar el distintivo es <b>voluntario</b>: tu coche tiene la etiqueta que le corresponde la lleves o no. Pero son los ayuntamientos los que regulan las zonas de bajas emisiones y el aparcamiento regulado, y muchas ordenanzas exigen llevarla visible para beneficiarse de lo que permite (entrar en el centro, aparcar más barato) o para no ser multado. Si no está pegada, los agentes no pueden comprobarla. La etiqueta solo vale en España: si viajas a Francia, Alemania u otros países con zonas de bajas emisiones, infórmate de su propio distintivo.</p>
<h2>Mi coche no tiene etiqueta: ¿qué hago?</h2><p>Revisa las restricciones de tu ciudad antes de entrar en el centro y, si piensas cambiar de coche, haz números: calcula cuánto ahorrarías con un <a href="electrico-vs-gasolina.html">coche eléctrico frente a uno de gasolina</a>, cuánto vale hoy el tuyo con la <a href="depreciacion-coche.html">calculadora de depreciación</a> y qué cuota pagarías con la <a href="cuota-financiacion-coche.html">financiación</a> o con un <a href="renting-vs-compra.html">renting</a>. Si vas a comprar uno usado, consulta antes su <a href="historial-coche-matricula.html">historial por matrícula</a> (año, etiqueta e ITV).</p>
""" + _old)
        _l[4] = [x if not x[0].startswith("¿Dónde se compra la pegatina") else ("¿Dónde se compra la pegatina y cuánto cuesta?", "En oficinas de Correos, gestorías, redes de talleres y otros distribuidores autorizados, como concesionarios o fabricantes de placas. Según la DGT cuesta 5 €, más el envío u otros gastos si los hay.") for x in _l[4]] + [
            ("¿Es obligatorio llevar la etiqueta de la DGT?", "Para la DGT es voluntario, pero muchas ordenanzas municipales de zonas de bajas emisiones exigen llevarla visible para entrar, aparcar en zona regulada o no ser multado. Si no la llevas pegada, los agentes no pueden comprobarla."),
            ("¿Dónde se pone la pegatina de la DGT?", "En los turismos, en el ángulo inferior derecho del parabrisas delantero. En las motos, en cualquier lugar visible.")]
        P[_k] = tuple(_l)

# --- Mejora (01/12/2026, segunda pasada por visitas): historial por matrícula (12 vistas, la página con más visitas tras la portada). Solo textos y FAQ; la consulta de dgt/ no se toca ---
for _k, _t in enumerate(P):
    if _t[0] == "historial-coche-matricula":
        _l = list(_t)
        _old = "<h2>Si vas a comprar el coche</h2>"
        assert _old in _l[3]
        _l[3] = _l[3].replace(_old, """<h2>¿Son normales los kilómetros para su edad?</h2><p>Un turismo en España recorre de media unos <b>15.000 km al año</b>. Con el año que te damos arriba puedes ver si el cuentakilómetros del anuncio cuadra: muchos menos kilómetros de los esperados no son malos por sí mismos (un coche de ciudad o de una persona mayor), pero piden una explicación y comprobar los kilómetros anotados en cada ITV.</p>
<table><tr><th>Antigüedad</th><th>Kilómetros habituales</th><th>Revisa con más cuidado si tiene menos de</th></tr>
<tr><td>3 años</td><td>35.000 - 55.000 km</td><td>20.000 km</td></tr>
<tr><td>5 años</td><td>60.000 - 90.000 km</td><td>35.000 km</td></tr>
<tr><td>8 años</td><td>100.000 - 140.000 km</td><td>60.000 km</td></tr>
<tr><td>10 años</td><td>120.000 - 180.000 km</td><td>75.000 km</td></tr>
<tr><td>15 años</td><td>180.000 - 250.000 km</td><td>110.000 km</td></tr></table>
<p class="note">Orientativo: un coche de empresa o de taxi puede hacer 40.000 km al año o más, y uno de garaje, muy pocos.</p>
<h2>Señales de alerta en un coche usado</h2><ul><li>El año del anuncio no coincide con el que sale por la matrícula (o con la fecha de primera matriculación del permiso de circulación).</li><li>El vendedor no es el titular que figura en el permiso de circulación, o no quiere enseñarlo.</li><li>Prisa por cerrar, precio muy por debajo del mercado o pago por adelantado antes de ver el coche.</li><li>ITV caducada o a punto de caducar, o una ITV desfavorable reciente.</li><li>Desgaste del volante, los pedales o el asiento del conductor que no cuadra con pocos kilómetros.</li></ul>
<p>Para saber cuánto debería valer según su edad, usa la <a href="depreciacion-coche.html">calculadora de depreciación</a>; para su distintivo exacto, la de la <a href="etiqueta-dgt.html">etiqueta DGT por matrícula</a>.</p>
""" + _old)
        _l[4] = list(_l[4]) + [("¿Cuántos kilómetros es normal que tenga un coche de segunda mano?", "Unos 15.000 km por año de antigüedad: un coche de 5 años suele tener entre 60.000 y 90.000 km y uno de 10 años, entre 120.000 y 180.000 km. Si tiene muchos menos, pide las facturas del taller y comprueba los kilómetros anotados en las ITV."),
                               ("¿Cómo saber cuántos dueños ha tenido un coche o si tiene cargas?", "Esos datos no salen solo con la matrícula: vienen en el informe del vehículo, que puedes pedir a la DGT o a servicios de informes. Incluye el número de titulares, las cargas o embargos y los kilómetros de las ITV, sin datos personales de los dueños.")]
        P[_k] = tuple(_l)

# --- Nueva (01/12/2026, a petición de Pedro): matriculaciones por mes, comunidad, provincia, municipio, marca y modelo con los microdatos de la DGT (MATRABA).
#     Los datos los genera .github/matr/build.py en el workflow de publicación (matr/index.json, matr/AAAAMM/es.json y matr/AAAAMM/p/PROV.json). ---
S['tools'].insert(3, ("matriculaciones", "Matriculaciones por marca, modelo y provincia", "Cuántos coches de cada marca y modelo se han matriculado cada mes en tu comunidad, provincia o pueblo, con datos de la DGT.", "Matriculaciones"))
S['aff']["matriculaciones"] = ext(INFORME_URL, "Informe de un coche por matrícula") + SEG
P.append(("matriculaciones", "Matriculaciones de coches por marca, modelo, provincia y municipio 2025 y 2026 (DGT) | CocheCuentas",
"Cuántos coches se han matriculado por marca y modelo en tu comunidad, provincia o municipio, mes a mes y por años: datos oficiales de la DGT de 2025 y 2026, comparación con el año anterior y el mes en curso actualizado a diario.",
"""<p class="lead">Elige el año y el mes (o el año entero), la zona y, si quieres, la marca y el modelo: te mostramos <b>cuántos vehículos se han matriculado</b>, cómo ha cambiado frente al año anterior o al mes anterior, cuáles son las marcas y modelos más vendidos y en qué provincias o municipios. Por ejemplo, <a href="?prov=MA&amp;marca=LAND%20ROVER&amp;modelo=RANGE%20ROVER%20SPORT" id="ej">cuántos Land Rover Range Rover Sport se han matriculado en Málaga</a>.</p>
<div class="card"><div class="row"><div><label for="an">Año</label><select id="an"><option value="">Cargando…</option></select></div><div><label for="mes">Mes</label><select id="mes"><option value="">Cargando…</option></select></div>
<div><label for="tp">Tipo de vehículo</label><select id="tp"><option value="tt" selected>Turismos y todoterrenos</option><option value="1">Solo turismos</option><option value="2">Solo todoterrenos</option><option value="3">Motos</option><option value="4">Ciclomotores y cuadriciclos ligeros</option><option value="5">Furgonetas y camionetas</option><option value="6">Camiones y tractocamiones</option><option value="7">Autobuses</option><option value="8">Tractores y maquinaria</option><option value="9">Remolques y semirremolques</option><option value="all">Todos los vehículos</option></select></div>
<div><label for="ca">Comunidad autónoma</label><select id="ca"><option value="">Toda España</option></select></div>
<div><label for="pr">Provincia</label><select id="pr"><option value="">Todas</option></select></div>
<div><label for="mu">Municipio</label><select id="mu" disabled><option value="">Elige antes una provincia</option></select></div>
<div><label for="fu">Combustible</label><select id="fu"><option value="">Todos</option><option value="1">Gasolina</option><option value="2">Diésel</option><option value="3">Eléctrico</option><option value="4">Híbrido enchufable</option><option value="5">Híbrido (no enchufable)</option><option value="6">Gas (GLP o gas natural)</option></select></div>
<div><label for="ma">Marca</label><input id="ma" list="lma" autocomplete="off" placeholder="Todas (ej.: LAND ROVER)"><datalist id="lma"></datalist></div>
<div><label for="mo">Modelo (o parte del nombre)</label><input id="mo" list="lmo" autocomplete="off" placeholder="Todos (ej.: RANGE ROVER SPORT)"><datalist id="lmo"></datalist></div>
<div><label for="nu">Nuevos o usados</label><select id="nu"><option value="">Todos</option><option value="N">Nuevos</option><option value="U">Usados importados</option></select></div>
<div><label for="cmp">Comparar con</label><select id="cmp"><option value="a">El mismo mes del año anterior</option><option value="p">El mes anterior</option><option value="">No comparar</option></select></div></div>
<button onclick="calc()">Ver matriculaciones</button><div class="res" id="r" aria-live="polite"></div>
<button id="evb" type="button" style="background:#fff;color:inherit;border:1px solid #cfd3df">Ver la evolución mes a mes</button><div id="ev"></div>
<p class="note" id="fd">Datos: microdatos de matriculaciones de la Dirección General de Tráfico.</p></div>
<h2>De dónde salen los datos</h2><p>Usamos los <b>microdatos de matriculaciones</b> que la Dirección General de Tráfico publica en abierto: un registro por cada vehículo matriculado, con su marca, su modelo, el tipo de vehículo, el combustible y el municipio de su domicilio, sin ningún dato de la persona o empresa titular. Tenemos todos los meses de <b>2025 y 2026</b>. Los meses cerrados salen del fichero mensual de la DGT; el mes en curso (y el anterior, hasta que la DGT publica su fichero mensual, a mediados del mes siguiente) se va sumando con los ficheros diarios, así que verás la fecha hasta la que hay datos. Actualizamos la página cada día.</p>
<p>Contamos las <b>matriculaciones definitivas</b>: las ordinarias, las de vehículos especiales, las rematriculaciones y los pasos de matrícula temporal a definitiva. No contamos las matrículas temporales ni sus prórrogas. Los «usados importados» son vehículos que ya circulaban en otro país y se matriculan por primera vez en España.</p>
<h2>Cómo leer las cifras por provincia y municipio</h2><p>La provincia y el municipio son los del <b>domicilio del vehículo</b> (el de su titular), no los del concesionario. Por eso <b>Madrid</b> suma muchas más matriculaciones de las que le tocarían por población: allí tienen su sede la mayoría de las empresas de renting y alquiler, que matriculan miles de coches que luego circulan por toda España. Lo mismo pasa, a menor escala, en municipios donde tiene su sede una gran empresa o una flota. En octubre de 2026 se matricularon en España <b>116.224 turismos y todoterrenos</b>, y un tercio (39.295) tenían domicilio en la provincia de Madrid.</p>
<p>En todo <b>2025</b> se matricularon <b>1.337.794 turismos y todoterrenos</b>, y de enero al 27 de noviembre de <b>2026</b>, 1.279.341. Para comparar con el año anterior, elige un mes y deja «Comparar con: el mismo mes del año anterior»: verás la diferencia en unidades y en porcentaje con los mismos filtros de marca, modelo y zona. Si el mes aún está en curso, la comparación no es justa hasta que termine.</p>
<p>El modelo es el nombre que figura en la ficha técnica, que a veces incluye la marca («TOYOTA COROLLA») o la versión («RANGE ROVER EVOQUE 4WD»). Por eso el buscador de modelo encuentra todos los que <b>contienen</b> el texto que escribes: «RANGE ROVER» suma todos los Range Rover y «RANGE ROVER SPORT», solo el Sport.</p>
<h2>Lo más matriculado en octubre de 2026</h2><table><tr><th>Turismos y todoterrenos</th><th>Cuota</th></tr><tr><td>Híbridos no enchufables</td><td>38,3 %</td></tr><tr><td>Gasolina</td><td>19,8 %</td></tr><tr><td>Eléctricos</td><td>15,1 %</td></tr><tr><td>Híbridos enchufables</td><td>13,5 %</td></tr><tr><td>Diésel</td><td>9,5 %</td></tr><tr><td>Gas</td><td>3,8 %</td></tr></table>
<p>El modelo más matriculado fue el <b>Dacia Sandero</b> (3.333 unidades), por delante del Toyota Corolla (2.232) y el Toyota C-HR (2.042); por marcas, Volkswagen, Toyota y Kia. Cambia el mes y la zona para ver qué se vende donde vives.</p>
<p>¿Vas a comprar uno de esos coches de segunda mano? Mira su <a href="historial-coche-matricula.html">historial por matrícula</a> y su <a href="etiqueta-dgt.html">etiqueta DGT</a>, y calcula el <a href="impuesto-matriculacion.html">impuesto de matriculación</a> si es nuevo o la <a href="transferencia-coche.html">transferencia</a> si es usado. Para saber por qué letra van las matrículas hoy, consulta la <a href="ultima-matricula.html">última matrícula en España</a>.</p>
<p class="note">Fuente: Dirección General de Tráfico, <a href="https://www.dgt.es/menusecundario/dgt-en-cifras/matraba-listados/matriculaciones-automoviles-mensual.html" rel="noopener" target="_blank">microdatos de matriculaciones de vehículos</a>. Cifras agregadas; no mostramos datos de titulares.</p>""",
[("¿Cómo saber cuántos coches de un modelo se han matriculado en mi provincia?", "Elige el mes y la provincia, escribe la marca y el modelo (o parte de su nombre) y pulsa «Ver matriculaciones». Si eliges también el municipio, verás las de tu pueblo o ciudad. Los datos son los microdatos oficiales de la DGT."),
 ("¿Cuántos coches se matriculan al mes en España?", "Según los microdatos de la DGT, en octubre de 2026 se matricularon 116.224 turismos y todoterrenos, y unos 173.000 vehículos de todo tipo contando motos, furgonetas, camiones y remolques. Unos 15.600 de esos turismos eran usados importados."),
 ("¿Por qué Madrid tiene tantas matriculaciones?", "Porque la provincia que cuenta es la del domicilio del titular, y en Madrid tienen su sede la mayoría de las empresas de renting y alquiler de coches. Matriculan allí vehículos que luego circulan por toda España."),
 ("¿Puedo comparar con el año pasado?", "Sí. Elige un mes y, en «Comparar con», el mismo mes del año anterior o el mes anterior: verás la diferencia en unidades y en porcentaje con los mismos filtros. Con «Todo el año» se compara con el año anterior completo, y el botón «Ver la evolución mes a mes» muestra todos los meses de 2025 y 2026."),
 ("¿Cada cuánto se actualizan los datos?", "Cada día. El mes en curso se va completando con los ficheros diarios de la DGT, y cuando la DGT publica el fichero mensual (a mediados del mes siguiente) lo sustituimos por las cifras definitivas.")],
"Matriculaciones por marca, modelo, provincia y municipio",
"""const PN={VI:'Álava',AB:'Albacete',A:'Alicante',AL:'Almería',AV:'Ávila',BA:'Badajoz',IB:'Illes Balears',B:'Barcelona',BU:'Burgos',CC:'Cáceres',CA:'Cádiz',CS:'Castellón',CR:'Ciudad Real',CO:'Córdoba',C:'A Coruña',CU:'Cuenca',GI:'Girona',GR:'Granada',GU:'Guadalajara',SS:'Gipuzkoa',H:'Huelva',HU:'Huesca',J:'Jaén',LE:'León',L:'Lleida',LO:'La Rioja',LU:'Lugo',M:'Madrid',MA:'Málaga',MU:'Murcia',NA:'Navarra',OU:'Ourense',O:'Asturias',P:'Palencia',GC:'Las Palmas',PO:'Pontevedra',SA:'Salamanca',TF:'Santa Cruz de Tenerife',S:'Cantabria',SG:'Segovia',SE:'Sevilla',SO:'Soria',T:'Tarragona',TE:'Teruel',TO:'Toledo',V:'Valencia',VA:'Valladolid',BI:'Bizkaia',ZA:'Zamora',Z:'Zaragoza',CE:'Ceuta',ML:'Melilla',EX:'Extranjero',DS:'Desconocida'};
const CAS=[['Andalucía','AL CA CO GR H J MA SE'],['Aragón','HU TE Z'],['Asturias','O'],['Illes Balears','IB'],['Canarias','GC TF'],['Cantabria','S'],['Castilla y León','AV BU LE P SA SG SO VA ZA'],['Castilla-La Mancha','AB CR CU GU TO'],['Cataluña','B GI L T'],['Comunitat Valenciana','A CS V'],['Extremadura','BA CC'],['Galicia','C LU OU PO'],['Comunidad de Madrid','M'],['Región de Murcia','MU'],['Navarra','NA'],['País Vasco','BI SS VI'],['La Rioja','LO'],['Ceuta','CE'],['Melilla','ML']];
const FN={1:'Gasolina',2:'Diésel',3:'Eléctrico',4:'Híbrido enchufable',5:'Híbrido',6:'Gas',0:'Otros'},MN=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];
const $=id=>document.getElementById(id),F={};let IX=null,ALL=[],busy=0;
const J=u=>F[u]||(F[u]=fetch(u).then(r=>{if(!r.ok)throw new Error(u);return r.json();}).catch(e=>{delete F[u];throw e;}));
const ml=k=>k.length==4?'el año '+k:MN[+k.slice(4)-1]+' de '+k.slice(0,4);
const cap=s=>s.charAt(0).toUpperCase()+s.slice(1);
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[c]);
const up=s=>s.trim().toUpperCase().replace(/\\s+/g,' ');
const info=k=>ALL.find(x=>x.mes==k);
function provs(){const c=$('ca').value;return c?CAS[+c][1].split(' '):null;}
function fillPr(){const c=provs(),cur=$('pr').value,ks=(c||Object.keys(PN).filter(k=>k!='EX'&&k!='DS')).sort((a,b)=>PN[a].localeCompare(PN[b]));$('pr').innerHTML='<option value="">Todas</option>'+ks.map(k=>'<option value="'+k+'">'+PN[k]+'</option>').join('');if(ks.includes(cur))$('pr').value=cur;}
function fillMes(keep){const y=$('an').value,ms=IX.meses.filter(m=>m.mes.slice(0,4)==y);
$('mes').innerHTML='<option value="'+y+'">Todo el año'+(ms.length<12?' (hasta '+MN[+ms[ms.length-1].mes.slice(4)-1]+')':'')+'</option>'+ms.slice().reverse().map(m=>'<option value="'+m.mes+'">'+cap(MN[+m.mes.slice(4)-1])+(m.fuente=='diario'&&m.hasta?' (hasta el '+m.hasta.slice(0,5)+')':'')+'</option>').join('');
$('mes').value=keep&&info(keep)&&keep.slice(0,4)==y?keep:(ms.length?ms[ms.length-1].mes:y);}
async function fillMu(keep){const p=$('pr').value,m=$('mu');if(!p){m.innerHTML='<option value="">Elige antes una provincia</option>';m.disabled=true;return;}
try{const d=await J('matr/'+$('mes').value+'/p/'+p+'.json');m.innerHTML='<option value="">Todos los municipios</option>'+d.U.map(u=>'<option value="'+esc(u[0]||u[1])+'">'+esc(u[1]||u[0])+'</option>').join('');m.disabled=false;if(keep)m.value=keep;}catch(e){m.innerHTML='<option value="">Sin datos</option>';}}
function q(){const t=$('tp').value;return {mes:$('mes').value,t:t=='all'?null:t=='tt'?[1,2]:[+t],ca:provs(),pr:$('pr').value,mu:$('mu').value,f:$('fu').value===''?null:+$('fu').value,nu:$('nu').value,ma:up($('ma').value),mo:up($('mo').value)};}
async function agg(mes,Q){const pf=!!Q.pr,d=await J('matr/'+mes+(pf?'/p/'+Q.pr+'.json':'/es.json'));const R={n:0,ma:{},mo:{},g:{},f:{}};
const sp=Q.ca&&!pf?new Set(Q.ca):null;
for(const r of d.r){const t=r[3];if(Q.t&&!Q.t.includes(t))continue;if(Q.f!==null&&r[4]!==Q.f)continue;if(Q.nu&&r[5]!==Q.nu)continue;
let g;if(pf){const u=d.U[r[0]];if(Q.mu&&(u[0]||u[1])!==Q.mu)continue;g=u[1]||u[0];}else{g=d.P[r[0]];if(sp&&!sp.has(g))continue;g=PN[g]||g;}
const ma=d.M[r[1]];if(Q.ma&&ma!==Q.ma)continue;const mo=d.O[r[2]];if(Q.mo&&!mo.includes(Q.mo)&&!(ma+' '+mo).includes(Q.mo))continue;
const n=r[6];R.n+=n;R.ma[ma]=(R.ma[ma]||0)+n;const mk=mo.startsWith(ma)?mo:ma+' '+mo;R.mo[mk]=(R.mo[mk]||0)+n;R.g[g]=(R.g[g]||0)+n;R.f[r[4]]=(R.f[r[4]]||0)+n;}
return R;}
function tbl(o,n,tot,h,cls,P){const a=Object.entries(o).sort((x,y)=>y[1]-x[1]).slice(0,n);if(!a.length)return '';const tc='style="text-align:right;white-space:nowrap"';
return '<div style="overflow-x:auto"><table style="font-size:.9rem"><tr><th>'+h+'</th><th '+tc+'>Uds.</th><th '+tc+'>%</th>'+(P?'<th '+tc+'>Antes</th>':'')+'</tr>'+a.map(x=>'<tr><td>'+(cls?'<a href="#" data-'+cls+'="'+esc(x[0])+'">'+esc(x[0])+'</a>':esc(x[0]))+'</td><td '+tc+'>'+nf(x[1],0)+'</td><td '+tc+'>'+nf(x[1]/tot*100,1)+' %</td>'+(P?'<td '+tc+'>'+nf(P[x[0]]||0,0)+'</td>':'')+'</tr>').join('')+'</table></div>';}
function lists(R,Q){if(!Q.ma)$('lma').innerHTML=Object.entries(R.ma).sort((a,b)=>b[1]-a[1]).slice(0,400).map(x=>'<option value="'+esc(x[0])+'">').join('');
$('lmo').innerHTML=Q.ma?Object.keys(R.mo).map(m=>m.startsWith(Q.ma+' ')?m.slice(Q.ma.length+1):m).slice(0,300).map(m=>'<option value="'+esc(m)+'">').join(''):'';}
function cmpKey(k){const c=$('cmp').value;if(!c)return null;if(k.length==4){const p=String(+k-1);return info(p)?p:null;}
if(c=='a'){const p=(+k.slice(0,4)-1)+k.slice(4);return info(p)?p:null;}const i=IX.meses.findIndex(x=>x.mes==k);return i>0?IX.meses[i-1].mes:null;}
function parcial(k){const x=info(k);return x&&x.hasta?x.hasta:null;}
function url(Q){try{const p=new URLSearchParams(),last=IX.meses[IX.meses.length-1].mes;if(Q.mes!==last)p.set('mes',Q.mes);if($('tp').value!='tt')p.set('tipo',$('tp').value);if($('ca').value)p.set('ca',$('ca').value);if(Q.pr)p.set('prov',Q.pr);if(Q.mu)p.set('mun',Q.mu);if(Q.f!==null)p.set('comb',Q.f);if(Q.nu)p.set('nu',Q.nu);if(Q.ma)p.set('marca',Q.ma);if(Q.mo)p.set('modelo',Q.mo);if($('cmp').value!='a')p.set('comp',$('cmp').value||'no');history.replaceState(null,'',location.pathname+(p.toString()?'?'+p:''));}catch(e){}}
function zonaTxt(Q){return Q.mu?$('mu').selectedOptions[0].text:Q.pr?PN[Q.pr]:Q.ca?CAS[+$('ca').value][0]:'España';}
function queTxt(Q){const t=(Q.ma?Q.ma+(Q.mo&&!Q.mo.startsWith(Q.ma)?' '+Q.mo:''):Q.mo?Q.mo:$('tp').selectedOptions[0].text.toLowerCase())+(Q.f!==null?' · '+FN[Q.f].toLowerCase():'')+(Q.nu?' · '+(Q.nu=='N'?'nuevos':'usados importados'):'');return cap(t);}
async function calc(){if(!IX)return;const Q=q();if(!info(Q.mes))return;const my=++busy;$('ev').innerHTML='';show('r','Contando matriculaciones…');
let R;try{R=await agg(Q.mes,Q);}catch(e){show('r','No hemos podido cargar los datos de '+ml(Q.mes)+'. Vuelve a intentarlo en unos minutos.');return;}
if(my!==busy)return;lists(R,Q);url(Q);
const ck=cmpKey(Q.mes);let C=null;if(ck){try{C=await agg(ck,Q);}catch(e){}}if(my!==busy)return;
const hp=parcial(Q.mes);let h=esc(queTxt(Q))+' matriculados en <b>'+esc(zonaTxt(Q))+'</b> en '+ml(Q.mes)+(hp?' (datos hasta el '+hp+')':'')+':<b class="big">'+nf(R.n,0)+'</b>';
if(C){const dif=C.n?(R.n-C.n)/C.n*100:null,hc=parcial(ck);h+='En '+ml(ck)+(hc?' (hasta el '+hc+')':'')+': <b>'+nf(C.n,0)+'</b>';
if(hp&&!hc)h+='. Ojo: '+ml(Q.mes)+' aún no está completo, así que la comparación todavía no es justa.';else if(dif!==null)h+=' → <b>'+(dif>=0?'+':'')+nf(dif,1)+' %</b> ('+(R.n-C.n>=0?'+':'')+nf(R.n-C.n,0)+' unidades).';else h+='.';}
const P=C?C:null;
if(R.n){if(!Q.ma)h+='<h3 style="margin:16px 0 4px">Marcas más matriculadas</h3>'+tbl(R.ma,10,R.n,'Marca','ma',P&&P.ma);
else if(!Q.mo)h+='<h3 style="margin:16px 0 4px">Modelos de '+esc(Q.ma)+'</h3>'+tbl(R.mo,10,R.n,'Modelo','mo',P&&P.mo);
if(!Q.ma||Q.mo)h+='<h3 style="margin:16px 0 4px">Modelos más matriculados</h3>'+tbl(R.mo,10,R.n,'Modelo',null,P&&P.mo);
if(!Q.mu)h+='<h3 style="margin:16px 0 4px">'+(Q.pr?'Por municipio':'Por provincia')+'</h3>'+tbl(R.g,10,R.n,Q.pr?'Municipio':'Provincia',Q.pr?'mu':'pr',P&&P.g);
if(P)h+='<p class="note">«Antes» = '+ml(ck)+'.</p>';
h+='<p style="margin-top:12px">Por combustible: '+Object.entries(R.f).sort((a,b)=>b[1]-a[1]).map(x=>FN[x[0]]+' '+nf(x[1]/R.n*100,1)+' %').join(' · ')+'</p>';}
else h+='<p>No hay matriculaciones con esos filtros. Prueba con parte del nombre del modelo (por ejemplo, «SPORT») o con otro mes.</p>';
show('r',h);}
async function evol(){const Q=q(),ev=$('ev'),ms=IX.meses.map(x=>x.mes),out=[];ev.innerHTML='<p class="note">Cargando '+ms.length+' meses…</p>';
for(let i=0;i<ms.length;i++){try{out.push([ms[i],(await agg(ms[i],Q)).n]);}catch(e){out.push([ms[i],null]);}ev.innerHTML='<p class="note">Cargando meses… '+(i+1)+' de '+ms.length+'</p>';}
const mx=Math.max(1,...out.map(x=>x[1]||0));
ev.innerHTML='<div class="card" style="margin-top:14px"><b>'+esc(queTxt(Q))+' en '+esc(zonaTxt(Q))+', mes a mes</b><div style="overflow-x:auto"><table style="font-size:.9rem;margin-top:8px"><tr><th>Mes</th><th style="text-align:right">Unidades</th><th style="width:45%"></th><th style="text-align:right">vs. año anterior</th></tr>'+out.slice().reverse().map(([k,n])=>{const a=out.find(x=>x[0]==(+k.slice(0,4)-1)+k.slice(4)),hp=parcial(k);const d=a&&a[1]&&n!==null&&!hp?(n-a[1])/a[1]*100:null;
return '<tr><td style="white-space:nowrap">'+cap(MN[+k.slice(4)-1]).slice(0,3)+' '+k.slice(0,4)+(hp?'*':'')+'</td><td style="text-align:right">'+(n===null?'—':nf(n,0))+'</td><td><div style="height:12px;border-radius:3px;background:#c2410c;width:'+Math.round((n||0)/mx*100)+'%"></div></td><td style="text-align:right;white-space:nowrap">'+(d===null?'':(d>=0?'+':'')+nf(d,1)+' %')+'</td></tr>';}).join('')+'</table></div>'+(out.some(x=>parcial(x[0]))?'<p class="note">* Mes aún incompleto.</p>':'')+'</div>';}
$('evb').addEventListener('click',()=>evol());
$('r').addEventListener('click',e=>{const a=e.target.closest('a[data-ma],a[data-mo],a[data-pr],a[data-mu]');if(!a)return;e.preventDefault();
if(a.dataset.ma!==undefined){$('ma').value=a.dataset.ma;calc();}else if(a.dataset.mo!==undefined){$('mo').value=a.dataset.mo.startsWith($('ma').value+' ')?a.dataset.mo.slice($('ma').value.length+1):a.dataset.mo;calc();}
else if(a.dataset.pr!==undefined){const k=Object.keys(PN).find(x=>PN[x]==a.dataset.pr);if(k){$('ca').value='';fillPr();$('pr').value=k;fillMu().then(calc);}}
else{const o=[...$('mu').options].find(x=>x.text==a.dataset.mu);if(o){$('mu').value=o.value;calc();}}});
['tp','fu','nu','mu','cmp','ma','mo'].forEach(id=>$(id).addEventListener('change',()=>calc()));
$('ca').addEventListener('change',()=>{fillPr();$('pr').value='';fillMu();calc();});
$('pr').addEventListener('change',()=>{fillMu().then(calc);});
$('an').addEventListener('change',()=>{fillMes();fillMu($('mu').value).then(calc);});
$('mes').addEventListener('change',()=>{fillMu($('mu').value).then(calc);});
$('ej').addEventListener('click',e=>{e.preventDefault();$('ca').value='';fillPr();$('pr').value='MA';$('ma').value='LAND ROVER';$('mo').value='RANGE ROVER SPORT';fillMu().then(calc);});
$('ca').innerHTML='<option value="">Toda España</option>'+CAS.map((c,i)=>'<option value="'+i+'">'+c[0]+'</option>').join('');fillPr();
J('matr/index.json').then(async ix=>{IX=ix;ALL=ix.meses.concat(ix.anios||[]);if(!ix.meses.length)throw 0;
const ys=[...new Set(ix.meses.map(m=>m.mes.slice(0,4)))].reverse();$('an').innerHTML=ys.map(y=>'<option>'+y+'</option>').join('');
$('fd').textContent='Datos: microdatos de matriculaciones de la DGT, actualizados el '+ix.actualizado+'.';
let p;try{p=new URLSearchParams(location.search);}catch(e){p=new URLSearchParams();}
const pm=p.get('mes');if(pm&&info(pm))$('an').value=pm.slice(0,4);fillMes(pm);
if(p.get('tipo'))$('tp').value=p.get('tipo');if(p.get('ca'))$('ca').value=p.get('ca');fillPr();
if(p.get('prov')&&PN[p.get('prov')])$('pr').value=p.get('prov');if(p.get('comb'))$('fu').value=p.get('comb');if(p.get('nu'))$('nu').value=p.get('nu');
if(p.get('marca'))$('ma').value=p.get('marca');if(p.get('modelo'))$('mo').value=p.get('modelo');if(p.get('comp'))$('cmp').value=p.get('comp')=='no'?'':p.get('comp');
await fillMu(p.get('mun')||'');calc();}).catch(()=>show('r','Los datos de matriculaciones no están disponibles ahora mismo. Vuelve a intentarlo más tarde.'));"""))
# Enlaces desde páginas relacionadas y portada
for _k, _t in enumerate(P):
    if _t[0] in ("ultima-matricula", "impuesto-matriculacion", "historial-coche-matricula"):
        _l = list(_t); _l[3] = _l[3] + '<p>¿Cuántos coches de cada marca y modelo se matriculan en tu provincia o en tu pueblo? Consúltalo mes a mes con los datos de la DGT en <a href="matriculaciones.html">matriculaciones por marca, modelo y provincia</a>.</p>'; P[_k] = tuple(_l)
S['home_intro'] = S['home_intro'].replace('<a href="#contratos">Contratos</a></nav>', '<a href="matriculaciones.html">Matriculaciones por marca</a><a href="#contratos">Contratos</a></nav>', 1)

# --- Mejora (02/12/2026, 6:23): consumo real (página con visitas y búsqueda frecuente «km por litro a l/100 km»): conversor de l/100 km, km/l y millas por galón (EE. UU. y Reino Unido) con tabla de equivalencias, título y FAQ. La calculadora de repostajes no cambia ---
for _k, _t in enumerate(P):
    if _t[0] == "consumo-real-coche":
        _l = list(_t)
        _l[1] = "Calcular consumo real de un coche (l/100 km) y pasar de km/l a l/100 km | CocheCuentas"
        _l[2] = "Calcula el consumo real de tu coche en l/100 km con tus repostajes y convierte km por litro, l/100 km y millas por galón (mpg). Coste por km y comparación con el WLTP."
        _cv = """<h2>Conversor: km por litro, l/100 km y millas por galón</h2><p>En España el consumo se da en <b>litros cada 100 km</b>, pero en Latinoamérica se usa <b>km por litro</b> y en Estados Unidos y Reino Unido, <b>millas por galón</b> (mpg). Escribe un valor en cualquiera de las casillas y verás los demás.</p>
<div class="card"><div class="row"><div><label for="cl">Litros cada 100 km</label><input id="cl" inputmode="decimal" value="6"></div>
<div><label for="ck">Kilómetros por litro</label><input id="ck" inputmode="decimal"></div>
<div><label for="cu">Millas por galón (EE. UU.)</label><input id="cu" inputmode="decimal"></div>
<div><label for="cg">Millas por galón (Reino Unido)</label><input id="cg" inputmode="decimal"></div></div>
<div class="res" id="cr" aria-live="polite"></div></div>
<p><b>Fórmulas:</b> l/100 km = 100 ÷ km/l. Para las millas: l/100 km = 235,21 ÷ mpg de EE. UU. (galón de 3,785 litros) o 282,48 ÷ mpg del Reino Unido (galón imperial de 4,546 litros). Ojo, que l/100 km y km/l van al revés: cuanto <b>menos</b> l/100 km y <b>más</b> km/l, menos gasta el coche.</p>
<table><tr><th>l/100 km</th><th>km/l</th><th>mpg EE. UU.</th><th>mpg Reino Unido</th></tr>
<tr><td>4</td><td>25</td><td>58,8</td><td>70,6</td></tr><tr><td>5</td><td>20</td><td>47,0</td><td>56,5</td></tr>
<tr><td>6</td><td>16,7</td><td>39,2</td><td>47,1</td></tr><tr><td>7</td><td>14,3</td><td>33,6</td><td>40,4</td></tr>
<tr><td>8</td><td>12,5</td><td>29,4</td><td>35,3</td></tr><tr><td>10</td><td>10</td><td>23,5</td><td>28,2</td></tr><tr><td>12</td><td>8,3</td><td>19,6</td><td>23,5</td></tr></table>
<h2>Por qué gastas más que el homologado</h2>"""
        assert '<h2>Por qué gastas más que el homologado</h2>' in _l[3]
        _l[3] = _l[3].replace('<h2>Por qué gastas más que el homologado</h2>', _cv, 1)
        _l[4] = list(_l[4]) + [("¿Cómo paso de km por litro a litros cada 100 km?", "Divide 100 entre los km por litro. Un coche que hace 15 km con un litro gasta 100 ÷ 15 = 6,67 l/100 km. Al revés, 100 ÷ l/100 km te da los km por litro: 5 l/100 km son 20 km/l."),
                               ("¿Cuántos l/100 km son 40 mpg?", "Si son millas por galón de Estados Unidos, 235,21 ÷ 40 = 5,9 l/100 km. Si el dato es del Reino Unido (galón imperial), 282,48 ÷ 40 = 7,1 l/100 km.")]
        _l[6] = _l[6] + """
const CV={cl:x=>x,ck:x=>100/x,cu:x=>235.215/x,cg:x=>282.481/x};
function conv(src){const x=v(src);if(!(x>0)){show('cr','Escribe un número mayor que cero.');return;}const l=CV[src](x);
['cl','ck','cu','cg'].forEach(id=>{if(id!==src)document.getElementById(id).value=nf(CV[id](l),id=='cl'?2:1);});
show('cr','<b class="big">'+nf(l,2)+' l/100 km</b>'+nf(100/l,1)+' km por litro · '+nf(235.215/l,1)+' mpg (EE. UU.) · '+nf(282.481/l,1)+' mpg (Reino Unido)');}
['cl','ck','cu','cg'].forEach(id=>document.getElementById(id).addEventListener('input',()=>conv(id)));conv('cl');"""
        P[_k] = tuple(_l)

import re as _re_m
# --- Mejoras (10/12/2026, 6:23; foco de Pedro en visitas y AdSense): portada de CocheCuentas (guía por situaciones con enlaces a las páginas con visitas y a las aún no indexadas, FAQ en portada y «Lo más buscado» de temporada),
#     matriculaciones (34 vistas: ranking de los coches y marcas más vendidos del año y de los eléctricos, calculado en el navegador con matr/AAAA/es.json; la carga de datos de la herramienta no cambia)
#     y alcoholemia (temporada de Navidad: cuánto tarda en bajar el alcohol con ejemplos, controles de diciembre y alternativas para volver) ---
for _k, _t in enumerate(P):
    if _t[0] == "matriculaciones":
        _l = list(_t)
        _l[1] = "Coches más vendidos en España 2026 y matriculaciones por marca, modelo y provincia (DGT) | CocheCuentas"
        _l[2] = "¿Cuáles son los coches más vendidos en España en 2026? Ranking de modelos, marcas y eléctricos con los datos oficiales de la DGT, y matriculaciones de cualquier marca y modelo por comunidad, provincia o municipio, mes a mes."
        _l[5] = "Coches más vendidos y matriculaciones por marca, modelo y provincia"
        _old = "<h2>De dónde salen los datos</h2>"
        assert _old in _l[3]
        _l[3] = _l[3].replace(_old, """<h2 id="ranking">Los coches más vendidos en España en <span id="rky">2026</span></h2>
<p id="rkp">Ranking de turismos y todoterrenos matriculados en lo que va de año, calculado con los microdatos oficiales de la DGT (nuevos y usados importados). Se actualiza cada día.</p>
<div id="rk" aria-live="polite"><p class="note">Cargando el ranking…</p></div>
<p>¿Quieres el ranking de tu provincia, de un mes concreto o solo de diésel o híbridos? Usa los filtros de arriba: al elegir la zona y el combustible, la tabla «Modelos más matriculados» te da el ranking exacto.</p>
""" + _old, 1)
        _l[4] = [("¿Cuál es el coche más vendido en España en 2026?", "Lo tienes en el ranking de esta página, calculado cada día con los microdatos de matriculaciones de la DGT para turismos y todoterrenos. En octubre de 2026, por ejemplo, el modelo más matriculado fue el Dacia Sandero, con 3.333 unidades."),
                 ("¿Cuál es el coche eléctrico más vendido?", "En el ranking de esta página hay una tabla solo con los eléctricos de batería matriculados en el año. Si quieres verlo por mes o por provincia, elige «Eléctrico» en el filtro de combustible.")] + list(_l[4])
        _l[6] = _l[6] + r"""
(function(){const el=document.getElementById('rk');if(!el)return;const f=n=>n.toLocaleString('es-ES'),e=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[c]);
const MS=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];
fetch('matr/index.json').then(r=>r.json()).then(ix=>{const ms=ix.meses||[];if(!ms.length)throw 0;const y=ms[ms.length-1].mes.slice(0,4),my=ms.filter(m=>m.mes.slice(0,4)==y),la=my[my.length-1];
return fetch('matr/'+y+'/es.json').then(r=>r.json()).then(d=>{const mo={},ma={},ev={};let t=0,te=0;
for(const r of d.r){if(r[3]!==1&&r[3]!==2)continue;const a=d.M[r[1]],o=d.O[r[2]],k=o.startsWith(a)?o:a+' '+o,n=r[6];t+=n;ma[a]=(ma[a]||0)+n;mo[k]=(mo[k]||0)+n;if(r[4]===3){te+=n;ev[k]=(ev[k]||0)+n;}}
if(!t)throw 0;const top=(o,n)=>Object.entries(o).sort((a,b)=>b[1]-a[1]).slice(0,n);
const tb=(h,a,tt)=>'<div style="overflow-x:auto"><table style="font-size:.9rem"><tr><th>#</th><th>'+h+'</th><th style="text-align:right">Unidades</th><th style="text-align:right">Cuota</th></tr>'+a.map((x,i)=>'<tr><td>'+(i+1)+'</td><td>'+e(x[0])+'</td><td style="text-align:right">'+f(x[1])+'</td><td style="text-align:right">'+(x[1]/tt*100).toLocaleString('es-ES',{maximumFractionDigits:1})+' %</td></tr>').join('')+'</table></div>';
const per='de enero a '+MS[+la.mes.slice(4)-1]+' de '+y+(la.hasta?' (datos hasta el '+la.hasta+')':'');
document.getElementById('rky').textContent=y;
document.getElementById('rkp').innerHTML='Turismos y todoterrenos matriculados en España '+e(per)+': <b>'+f(t)+'</b> en total, de ellos <b>'+f(te)+'</b> eléctricos de batería ('+(te/t*100).toLocaleString('es-ES',{maximumFractionDigits:1})+' %). Datos oficiales de la DGT, actualizados cada día.';
el.innerHTML='<h3 style="margin:12px 0 4px">Los 15 modelos más vendidos</h3>'+tb('Modelo',top(mo,15),t)+'<h3 style="margin:16px 0 4px">Las 10 marcas más vendidas</h3>'+tb('Marca',top(ma,10),t)+(te?'<h3 style="margin:16px 0 4px">Los 10 coches eléctricos más vendidos</h3>'+tb('Modelo eléctrico',top(ev,10),te):'');});
}).catch(()=>{el.innerHTML='<p class="note">El ranking no está disponible ahora mismo. Puedes verlo con los filtros de arriba eligiendo «Todo el año».</p>';});})();"""
        P[_k] = tuple(_l)
    elif _t[0] == "calculadora-alcoholemia":
        _l = list(_t)
        _l[1] = "Calculadora de alcoholemia: ¿cuánto tarda en bajar el alcohol? Tasa en aire y sangre | CocheCuentas"
        _l[2] = "Calcula tu tasa de alcohol en aire y en sangre y cuántas horas tarda en bajar según lo que has bebido y tu peso. Ejemplos con cañas, vino y copas, límites de la DGT, multas y puntos."
        _old = "<h2>Mitos que no bajan la tasa</h2>"
        assert _old in _l[3]
        _l[3] = _l[3].replace(_old, """<h2>¿Cuánto tarda en bajar el alcohol? Ejemplos</h2>
<p>Tasa máxima teórica y horas hasta eliminar todo el alcohol, contadas desde la primera copa, con la misma fórmula de la calculadora. Son medias: a ti te puede durar bastante más.</p>
<div style="overflow-x:auto"><table><tr><th>Lo que bebes</th><th>Hombre de 80 kg</th><th>Mujer de 60 kg</th></tr>
<tr><td>1 caña (8 g de alcohol)</td><td>0,07 mg/l en aire · 0 en 1 h</td><td>0,12 mg/l · 0 en 1 h 40 min</td></tr>
<tr><td>2 cañas o 1 copa de vino</td><td>0,15 mg/l · 0 en 2 h</td><td>0,24 mg/l · 0 en 3 h 15 min</td></tr>
<tr><td>1 cubata</td><td>0,17 mg/l · 0 en 2 h 15 min</td><td>0,28 mg/l · 0 en 3 h 45 min</td></tr>
<tr><td>2 copas de vino</td><td>0,29 mg/l · 0 en 3 h 50 min</td><td>0,47 mg/l · 0 en 6 h 20 min</td></tr>
<tr><td>Cena de Navidad: 2 vinos, 1 cava y 1 cubata</td><td>0,54 mg/l · 0 en 7 h 15 min</td><td>0,89 mg/l · 0 en casi 12 h</td></tr></table></div>
<p>Fíjate en la última fila: después de una comida o cena larga de empresa o de familia, a la mañana siguiente todavía puedes dar positivo si has dormido pocas horas. Y para un conductor novel (límite de 0,15 mg/l en aire), dos cañas ya le ponen en el límite. Con tu peso y lo que has bebido, usa la calculadora de arriba.</p>
<h2>Controles de alcohol en Navidad</h2>
<p>En diciembre la DGT y las policías locales suelen hacer campañas especiales de control de alcohol y drogas, con controles a cualquier hora y en cualquier vía, también por la mañana. Si vas a beber en una comida o cena, decide antes cómo vuelves: alguien que no beba, taxi, VTC o transporte público. Si el viaje es largo, compara el precio de ir en coche o en tren con la calculadora de <a href="coche-o-tren.html">coche, tren, autobús o avión</a>, y si vas en coche, calcula el <a href="coste-viaje-coche.html">coste del viaje</a> y la <a href="tiempo-viaje-coche.html">hora de llegada con paradas</a>.</p>
""" + _old, 1)
        _l[4] = list(_l[4]) + [("¿Cuánto tarda en bajar una cerveza?", "Una caña de 200 ml (unos 8 g de alcohol) se elimina en 1 o 2 horas según tu peso y sexo: en un hombre de 80 kg, alrededor de 1 hora; en una mujer de 60 kg, unos 100 minutos. Un tercio tarda algo más. Es una media: depende de cada persona."),
                               ("¿Puedo dar positivo al día siguiente?", "Sí. El hígado elimina unos 0,15 g/l por hora, así que tras una cena con varias copas el alcohol puede durar 8-12 horas en sangre. Si te acuestas tarde y conduces temprano, puedes seguir por encima del límite.")]
        P[_k] = tuple(_l)

S['home_extra'] = S['home_extra'] + """<h2>¿Qué necesitas resolver hoy?</h2>
<p><b>Vas a comprar un coche de segunda mano.</b> Empieza por el <a href="historial-coche-matricula.html">historial por matrícula</a> (año, etiqueta DGT y próxima ITV) y comprueba si los kilómetros cuadran con su edad. Mira cuánto debería valer con la <a href="depreciacion-coche.html">calculadora de depreciación</a>, lo que pagarás de impuestos con la <a href="transferencia-coche.html">transferencia</a> y, antes de pagar, firma un <a href="contrato-compraventa-coche.html">contrato de compraventa</a>.</p>
<p><b>Quieres saber qué se vende.</b> En <a href="matriculaciones.html">matriculaciones y coches más vendidos</a> tienes el ranking del año y lo matriculado por marca, modelo, provincia o municipio con los datos de la DGT, y en <a href="ultima-matricula.html">¿por qué letra van las matrículas?</a>, la última serie asignada hoy.</p>
<p><b>Te vas de viaje en Navidad.</b> Busca las <a href="gasolineras-baratas.html">gasolineras más baratas</a> en el mapa, mira cuánto cuesta <a href="llenar-deposito.html">llenar el depósito hoy</a>, calcula la <a href="coste-viaje-coche.html">gasolina y los peajes del viaje</a> entre los que vais y compara con el tren en <a href="coche-o-tren.html">coche o tren</a>. Si hay comida o cena por medio, la <a href="calculadora-alcoholemia.html">calculadora de alcoholemia</a> te explica cuánto tarda en bajar el alcohol.</p>
<p><b>Usas tu coche para trabajar.</b> Comprueba <a href="kilometraje-dietas.html">a cuánto se paga el kilometraje</a> y las dietas exentas, y si eres autónomo, <a href="desgravar-coche-autonomo.html">cuánto desgrava el coche</a>.</p>"""
S['home_faq'] = [
    ("¿Cómo puedo consultar un coche por su matrícula gratis?", "Escribe la matrícula en el buscador de la portada o en el historial por matrícula: calculamos el año de matriculación, la antigüedad, la etiqueta medioambiental oficial de la DGT y cuándo le toca la próxima ITV. No mostramos datos de los propietarios."),
    ("¿De dónde salen los precios de la gasolina?", "Del geoportal de carburantes del Ministerio para la Transición Ecológica, que publica los precios de todas las gasolineras de España. Los descargamos cada día, así que el comparador y las medias de la portada son los del día."),
    ("¿Cuáles son los coches más vendidos este año?", "Lo tienes en matriculaciones y coches más vendidos, con el ranking de modelos, marcas y eléctricos calculado cada día con los microdatos de la DGT."),
    ("¿Las calculadoras son gratis?", "Sí, todas son gratuitas, sin registro y funcionan en el navegador. Los datos que escribes en las calculadoras y en los contratos no se envían a ningún servidor."),
]
S['home_intro'] = _re_m.sub(r'<nav class="share" aria-label="Lo más buscado estos días">.*?</nav>',
    '<nav class="share" aria-label="Lo más buscado estos días"><span>Lo más buscado estos días:</span><a href="calculadora-alcoholemia.html">Alcoholemia en Nochevieja</a><a href="matriculaciones.html">Coches más vendidos 2026</a><a href="historial-coche-matricula.html">Consultar matrícula</a><a href="gasolineras-baratas.html">Gasolineras baratas</a><a href="tiempo-viaje-coche.html">Vuelta de Reyes: tiempo de viaje</a><a href="coste-viaje-coche.html">Gasolina del viaje</a><a href="kilometraje-dietas.html">Kilometraje 2027</a><a href="#contratos">Contratos</a></nav>',
    S['home_intro'], count=1, flags=_re_m.S)

# --- Mejoras (10/12/2026, ejecución extra pedida por Pedro): las páginas de herramienta más cortas (coste del viaje en coche y renting o compra) ampliadas
#     y enlaces en el texto (no solo en el menú) hacia historial por matrícula, matriculaciones, gasolineras, alcoholemia y kilometraje desde páginas hermanas ---
def _mt(slug, fn):
    for k, t in enumerate(P):
        if t[0] == slug:
            l = list(t); fn(l); P[k] = tuple(l); return
    raise KeyError(slug)
def _viaje(l):
    l[1] = "¿Cuánto cuesta un viaje en coche? Calculadora de gasolina, peajes y gasto por persona | CocheCuentas"
    l[2] = "Calcula cuánto cuesta un viaje en coche en gasolina o diésel, ida o ida y vuelta, con peajes y parking, y cuánto pone cada ocupante. Tabla de consumos reales y coste entre las principales ciudades."
    o = "<h2>Consejos para el viaje</h2>"; assert o in l[3]
    l[3] = l[3].replace(o, """<h2>Ejemplo: repartir los gastos de un viaje de Navidad</h2>
<p>Cuatro amigos van de Madrid a Valencia y vuelven: unos 710 km por la A-3, que no tiene peaje. Con un compacto de gasolina que gasta 6 L/100 km en autovía y el litro a 1,50 €, el viaje consume 42,6 litros: <b>63,90 €</b> de gasolina. Si aparcan dos días en un parking a 18 € el día, suman 36 €. Total: <b>99,90 €, unos 25 € por persona</b>, conductor incluido. Con el mismo coche y solo dos personas serían 50 € cada uno: en ese caso compara con el tren en <a href="coche-o-tren.html">coche, tren, autobús o avión</a>.</p>
<table><tr><th>Ocupantes</th><th>Por persona (ejemplo de 99,90 €)</th></tr><tr><td>1</td><td>99,90 €</td></tr><tr><td>2</td><td>49,95 €</td></tr><tr><td>3</td><td>33,30 €</td></tr><tr><td>4</td><td>24,98 €</td></tr><tr><td>5</td><td>19,98 €</td></tr></table>
<h2>Antes de salir: lista rápida</h2><ul>
<li><b>Reposta barato:</b> busca la gasolinera más barata de tu ruta en el <a href="gasolineras-baratas.html">mapa de gasolineras</a>; la diferencia entre la más cara y la más barata de una misma zona puede pasar de 15 céntimos por litro.</li>
<li><b>Ruedas y anticongelante:</b> en invierno, revisa la presión y el dibujo con <a href="cuando-cambiar-neumaticos.html">¿cuándo cambiar los neumáticos?</a> y el <a href="calculadora-anticongelante.html">anticongelante</a> si vas a zonas frías.</li>
<li><b>Paradas:</b> la DGT recomienda descansar cada 2 horas o 200 km; calcula la hora de llegada con el <a href="tiempo-viaje-coche.html">tiempo de viaje con paradas</a>.</li>
<li><b>Comidas y cenas:</b> si el conductor va a beber, mira cuánto tarda en bajar el alcohol en la <a href="calculadora-alcoholemia.html">calculadora de alcoholemia</a> o decidid antes quién conduce.</li>
<li><b>Si es por trabajo:</b> la empresa puede pagarte hasta 0,26 € por km sin que tribute: calcula lo tuyo en <a href="kilometraje-dietas.html">¿a cuánto se paga el kilometraje?</a></li></ul>
""" + o, 1)
    l[4] = list(l[4]) + [("¿Cuánto cuesta un viaje de ida y vuelta en coche?", "Multiplica los kilómetros de ida por dos, por el consumo y por el precio del litro, y divide entre 100; después suma peajes y parking. Por ejemplo, 710 km de ida y vuelta con 6 L/100 km y el litro a 1,50 € son 63,90 € de combustible. En la calculadora elige «Ida y vuelta» y lo hace sola."),
                         ("¿Cuánto debe pagar cada uno en un viaje compartido?", "Lo justo es dividir combustible, peajes y parking entre todos los ocupantes, conductor incluido. Si el coche es de uno de ellos, algunos grupos añaden algo por el desgaste: entre 0,05 y 0,10 € por km es una referencia razonable para neumáticos y mantenimiento.")]
_mt("coste-viaje-coche", _viaje)
def _renting(l):
    l[1] = "Renting o compra de coche: ¿qué sale más barato? Calculadora con ejemplo real | CocheCuentas"
    o = "<h2>Qué incluye normalmente el renting</h2>"; assert o in l[3]
    l[3] = l[3].replace(o, """<h2>¿Cuándo suele compensar cada opción?</h2>
<table><tr><th>Tu caso</th><th>Suele salir mejor</th><th>Por qué</th></tr>
<tr><td>Haces menos de 15.000 km al año y cambias de coche cada 3-4 años</td><td>Renting</td><td>Pagas la peor parte de la depreciación del coche nuevo, pero sin sorpresas de mantenimiento ni la venta al final.</td></tr>
<tr><td>Te quedas el coche 8 años o más</td><td>Compra</td><td>A partir del quinto año el coche pierde poco valor al año y ya no pagas cuota.</td></tr>
<tr><td>Haces muchos kilómetros (más de 25.000 al año)</td><td>Compra o un renting con muchos km incluidos</td><td>El exceso de kilómetros se paga aparte y encarece mucho la cuota.</td></tr>
<tr><td>Eres autónomo o empresa</td><td>Depende</td><td>La cuota de renting puede ser gasto deducible según el uso del coche; compara con <a href="desgravar-coche-autonomo.html">lo que desgrava comprarlo</a>.</td></tr>
<tr><td>Puedes comprar un usado de 3-4 años</td><td>Compra del usado</td><td>Otro ya pagó la mayor caída de valor; revisa antes su <a href="historial-coche-matricula.html">historial por matrícula</a>.</td></tr></table>
<h2>Qué mirar en un contrato de renting</h2><ul>
<li><b>Kilómetros al año incluidos</b> y precio de cada km de más (y si te devuelven algo por los que no hagas).</li>
<li><b>Penalización por cancelar</b> antes de tiempo.</li>
<li><b>Franquicia del seguro</b>: lo que pagas tú en cada parte de daños.</li>
<li><b>Desgaste admitido</b> al devolverlo: arañazos, golpes y llantas que te pueden cobrar.</li>
<li>Si incluye <b>neumáticos, coche de sustitución</b> y asistencia en carretera.</li></ul>
<p>Para ver qué modelos se matriculan más este año, muchos de ellos de flotas de renting, consulta las <a href="matriculaciones.html">matriculaciones y coches más vendidos</a>.</p>
""" + o, 1)
    l[4] = list(l[4]) + [("¿Compensa el renting para particulares?", "Compensa sobre todo si haces pocos kilómetros, quieres cambiar de coche cada 3-4 años y prefieres una cuota fija con seguro y mantenimiento incluidos. Si vas a quedarte el coche muchos años o haces muchos kilómetros, comprar suele salir más barato. Pon tus números en la calculadora para tu caso.")]
_mt("renting-vs-compra", _renting)
def _addp(slug, txt, need):
    def f(l):
        if need not in l[3]: l[3] = l[3] + txt
    _mt(slug, f)
_addp("cuando-pasar-itv", '<p>Si no sabes de qué año es el coche, la fecha de matriculación sale con solo la matrícula en el <a href="historial-coche-matricula.html">historial por matrícula</a>, junto con su próxima ITV y su etiqueta DGT.</p>', 'href="historial-coche-matricula.html"')
_addp("depreciacion-coche", '<p>¿Vas a vender o comprar uno de segunda mano? Comprueba su año real en el <a href="historial-coche-matricula.html">historial por matrícula</a> y mira cuántos se matriculan de ese modelo en <a href="matriculaciones.html">matriculaciones por marca y modelo</a>: los modelos muy vendidos tienen más oferta de usados.</p>', 'href="matriculaciones.html"')
_addp("coste-por-km", '<p>Para bajar el coste por kilómetro, reposta en la gasolinera más barata de tu zona con el <a href="gasolineras-baratas.html">mapa de gasolineras de hoy</a>. Si usas tu coche para trabajar, mira cuánto te tiene que pagar la empresa en <a href="kilometraje-dietas.html">¿a cuánto se paga el kilometraje?</a></p>', 'href="kilometraje-dietas.html"')

# --- Mejoras (10/12/2026, «retoma» de Pedro): kilometraje (página de la consulta de Search Console «a cuánto se paga el kilometraje»): tabla de importes exentos por km y cómo justificarlo;
#     equivalencia de neumáticos: tabla de índices de carga y de velocidad (búsqueda muy frecuente al cambiar ruedas) ---
def _kms(l):
    o = "<h2>Ejemplo</h2>"; assert o in l[3]
    l[3] = l[3].replace(o, """<h2>Tabla: lo que te pueden pagar sin tributar por los km</h2>
<table><tr><th>Kilómetros (ida y vuelta)</th><th>Importe exento a 0,26 €/km</th><th>Gasolina que gastas (6 L/100 km a 1,50 €/L)</th></tr>
<tr><td>50 km</td><td>13,00 €</td><td>4,50 €</td></tr><tr><td>100 km</td><td>26,00 €</td><td>9,00 €</td></tr>
<tr><td>200 km</td><td>52,00 €</td><td>18,00 €</td></tr><tr><td>500 km</td><td>130,00 €</td><td>45,00 €</td></tr>
<tr><td>1.000 km al mes</td><td>260,00 €</td><td>90,00 €</td></tr></table>
<p>La diferencia entre las dos columnas no es ganancia: tiene que cubrir también el seguro, el desgaste de neumáticos y frenos, el mantenimiento y la pérdida de valor del coche. Mira lo que te cuesta cada kilómetro con el <a href="coste-anual-coche.html">coste anual real de un coche</a>.</p>
<h2>Cómo justificar los kilómetros</h2><ul>
<li>Apunta en una hoja de gastos la <b>fecha, el origen y el destino, el motivo</b> del desplazamiento y los km de cada viaje.</li>
<li>Guarda los tiques de <b>peajes y aparcamiento</b>: se pagan aparte y también están exentos si se justifican.</li>
<li>La empresa debe poder acreditar que el viaje fue por trabajo; si Hacienda no lo ve probado, puede considerar el pago como salario.</li>
<li>Para calcular los km de un trayecto y lo que gastas en él, usa la calculadora del <a href="coste-viaje-coche.html">coste de un viaje en coche</a>.</li></ul>
""" + o, 1)
    l[4] = list(l[4]) + [("¿Cuánto me tienen que pagar por 100 km?", "Si tu empresa paga el máximo exento, 26 € por 100 km (0,26 € por km), más los peajes y el aparcamiento que justifiques. Si tu convenio fija otra cantidad, se aplica la del convenio, y lo que pase de 0,26 € por km tributa en el IRPF.")]
_mt("kilometraje-dietas", _kms)
def _neum(l):
    o = "<h2>Neumáticos de invierno, all season y cadenas</h2>"; assert o in l[3]
    l[3] = l[3].replace(o, """<h2>Índice de carga y de velocidad: qué significa «91V»</h2>
<p>Detrás de la medida viene un número y una letra, por ejemplo <b>205/55 R16 91V</b>. El número es el <b>índice de carga</b> (el peso máximo que aguanta cada rueda) y la letra, el <b>código de velocidad</b> (la velocidad máxima del neumático). Al cambiar de medida, los nuevos tienen que tener al menos los índices que figuran en la ficha técnica de tu coche.</p>
<div class="row"><div style="overflow-x:auto"><table><tr><th>Índice de carga</th><th>Kg por rueda</th></tr>
<tr><td>82</td><td>475 kg</td></tr><tr><td>84</td><td>500 kg</td></tr><tr><td>86</td><td>530 kg</td></tr><tr><td>88</td><td>560 kg</td></tr>
<tr><td>91</td><td>615 kg</td></tr><tr><td>94</td><td>670 kg</td></tr><tr><td>97</td><td>730 kg</td></tr><tr><td>100</td><td>800 kg</td></tr><tr><td>104</td><td>900 kg</td></tr></table></div>
<div style="overflow-x:auto"><table><tr><th>Código de velocidad</th><th>Velocidad máxima</th></tr>
<tr><td>Q</td><td>160 km/h</td></tr><tr><td>R</td><td>170 km/h</td></tr><tr><td>S</td><td>180 km/h</td></tr><tr><td>T</td><td>190 km/h</td></tr>
<tr><td>H</td><td>210 km/h</td></tr><tr><td>V</td><td>240 km/h</td></tr><tr><td>W</td><td>270 km/h</td></tr><tr><td>Y</td><td>300 km/h</td></tr></table></div></div>
<p>Un 91V aguanta 615 kg por rueda (casi 2.500 kg entre las cuatro) y está homologado hasta 240 km/h. Montar un índice menor que el de la ficha técnica es motivo de rechazo en la ITV, y puede dar problemas con el seguro si tienes un accidente. Los neumáticos de invierno pueden llevar un código de velocidad algo menor si la ficha lo permite, normalmente con una pegatina en el salpicadero que avise de la velocidad máxima.</p>
""" + o, 1)
    l[4] = list(l[4]) + [("¿Qué significa 91V en un neumático?", "91 es el índice de carga: cada rueda aguanta hasta 615 kg. V es el código de velocidad: el neumático está homologado hasta 240 km/h. Los neumáticos nuevos deben tener como mínimo los índices que indica la ficha técnica del coche.")]
_mt("equivalencia-neumaticos", _neum)

# --- Mejora (10/12/2026, Pedro: «AHORA»): financiación de coche (tema con anunciantes que pagan más): amortizar antes y desistimiento según la Ley 16/2011 de contratos de crédito al consumo ---
def _fin(l):
    o = "<h2>Lo que debes mirar antes de firmar</h2>"; assert o in l[3]
    l[3] = l[3].replace(o, """<h2>Tus derechos si financias el coche</h2>
<p>Los préstamos para comprar un coche de particulares son créditos al consumo, y la <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2011-10970" rel="noopener" target="_blank">Ley 16/2011 de contratos de crédito al consumo</a> te da dos derechos importantes:</p>
<ul><li><b>Devolverlo antes cuando quieras</b>, todo o en parte. La comisión por amortización anticipada no puede pasar del <b>1 %</b> de lo que adelantas si queda más de un año de préstamo, ni del <b>0,5 %</b> si queda menos. Al amortizar, te deben descontar los intereses y costes del tiempo que ya no vas a usar el dinero.</li>
<li><b>Echarte atrás en 14 días naturales</b> desde la firma sin dar explicaciones (derecho de desistimiento). Tendrás que devolver el dinero y los intereses de esos días.</li></ul>
<p>Ejemplo: si a los dos años de un préstamo a 5 años te quedan 10.000 € por pagar y los devuelves de golpe, la comisión máxima es de 100 €, frente a los intereses de tres años que te ahorras. Compara también si te compensa más un <a href="renting-vs-compra.html">renting</a> o calcular primero <a href="que-coche-me-puedo-permitir.html">qué coche te puedes permitir</a>.</p>
""" + o, 1)
    l[4] = list(l[4]) + [("¿Cuánto me cobran por cancelar antes la financiación del coche?", "Como máximo, el 1 % de lo que devuelves si queda más de un año para terminar el préstamo y el 0,5 % si queda menos, según la Ley 16/2011 de crédito al consumo. Mira en tu contrato la comisión exacta: puede ser menor o no haberla."),
                         ("¿Puedo echarme atrás de una financiación ya firmada?", "Sí, en los 14 días naturales siguientes a la firma, sin dar explicaciones: es el derecho de desistimiento de los créditos al consumo. Debes avisar a la financiera y devolver el capital y los intereses de esos días.")]
_mt("cuota-financiacion-coche", _fin)

# --- Remodelación (01/12/2026, petición de Pedro): diseño v2 de CocheCuentas. Categorías (id, nombre, icono, herramientas, nombre corto del menú),
#     portada con la matrícula en grande y las herramientas por categorías, menú con buscador y herramientas relacionadas por categoría. ---
S['cats'] = [
    ("matricula", "Matrícula y DGT", "placa", ["historial-coche-matricula", "etiqueta-dgt", "cuando-pasar-itv", "ultima-matricula", "matriculaciones"], "Matrícula y DGT"),
    ("gasolina", "Gasolina y viajes", "surtidor", ["gasolineras-baratas", "llenar-deposito", "coste-viaje-coche", "tiempo-viaje-coche", "coche-o-tren", "consumo-real-coche", "coste-por-km", "kilometraje-dietas"], "Gasolina y viajes"),
    ("comprar", "Comprar, vender y financiar", "coche", ["que-coche-me-puedo-permitir", "cuota-financiacion-coche", "renting-vs-compra", "depreciacion-coche", "transferencia-coche", "electrico-vs-gasolina", "contrato-compraventa-coche", "contrato-senal-coche"], "Comprar y vender"),
    ("impuestos", "Impuestos y gastos", "recibo", ["coste-anual-coche", "impuesto-circulacion", "impuesto-matriculacion", "desgravar-coche-autonomo"], "Impuestos"),
    ("multas", "Multas, puntos y seguridad", "escudo", ["multa-exceso-velocidad", "radar-de-tramo", "plazo-pronto-pago-multa", "recuperar-puntos-carnet", "calculadora-alcoholemia", "distancia-frenado"], "Multas y carnet"),
    ("mantenimiento", "Mantenimiento y eléctricos", "llave", ["cuando-cambiar-neumaticos", "equivalencia-neumaticos", "calculadora-anticongelante", "autonomia-coche-electrico-invierno"], "Mantenimiento"),
]
_tl = {t[0] for t in S['tools']}
_cs = {x for c in S['cats'] for x in c[3]}
assert _tl == _cs, ("herramientas sin categoría o sobrantes", _tl ^ _cs)
import re as _re
_chips = _re.search(r'<nav class="share" aria-label="Lo más buscado estos días">.*?</nav>', S['home_intro']).group(0).replace('<a href="#contratos">Contratos</a>', '')
S['home_hero'] = ('<p class="lead">Consulta cualquier coche por su matrícula, mira el precio de la gasolina de hoy y calcula impuestos, multas, financiación y lo que te cuesta tu coche. Gratis, al momento y hecho por un profesional del sector.</p>'
    '<form class="plate" onsubmit="var v=this.m.value.toUpperCase().replace(/[^A-Z0-9]/g,\'\');if(v)location.href=\'historial-coche-matricula.html?m=\'+v;return false">'
    '<label for="hm">Consulta cualquier coche por su matrícula</label><div class="pl"><span class="eu">E</span><input id="hm" name="m" placeholder="1234 KLM" autocapitalize="characters" autocomplete="off" enterkeyhint="search" aria-label="Matrícula"></div>'
    '<button>Consultar matrícula</button><p class="note">Etiqueta DGT oficial, año de matriculación, antigüedad y próxima ITV.</p></form>' + _chips)
S['home_intro'] = ''

# --- Remodelación v3 (01/12/2026): portada profesional con panel «Hoy en España» (precios medios del Ministerio, última matrícula y matriculaciones del mes, de carb/, dgt/ y matr/), herramientas destacadas, descripciones de categorías, lateral y pie ---
from gen import icon as _icon
S['popular'] = ["historial-coche-matricula", "gasolineras-baratas", "etiqueta-dgt", "coste-viaje-coche", "matriculaciones", "cuota-financiacion-coche"]
S['cat_desc'] = {
    "matricula": "Año, etiqueta, ITV y matriculaciones de cualquier coche con datos de la DGT.",
    "gasolina": "Precios de hoy, gasolineras baratas y lo que cuesta cada viaje y cada kilómetro.",
    "comprar": "Presupuesto, financiación, renting, transferencia y contratos para comprar o vender.",
    "impuestos": "Impuesto de circulación y de matriculación, coste anual y lo que desgrava un autónomo.",
    "multas": "Multas de velocidad, radares, pronto pago, puntos del carnet y alcoholemia.",
    "mantenimiento": "Neumáticos, anticongelante y autonomía del coche eléctrico en invierno.",
}
S['foot_about'] = "Calculadoras gratuitas para conductores en España, creadas por un asesor comercial y tasador del sector del automóvil. Usamos datos oficiales de la DGT y del Ministerio para la Transición Ecológica, actualizados cada día."
S['side_cta'] = '<div class="sbox cta"><b>¿Vas a comprar un coche usado?</b><p>Mira su año, su etiqueta DGT y su próxima ITV con solo la matrícula.</p><a class="btn" href="historial-coche-matricula.html">Consultar matrícula</a></div>'
S['home_eyebrow'] = "Datos oficiales de la DGT y del Ministerio, actualizados cada día"
S['home_h1_html'] = "Calculadoras de coche: <em>matrícula, gasolina y gastos</em>"
_chips_links = _re.findall(r'<a href="[^"]+">[^<]+</a>', _chips)
S['home_hero'] = ('<p class="lead">Consulta cualquier coche por su matrícula, encuentra la gasolina más barata de hoy y calcula impuestos, multas, financiación y lo que te cuesta tu coche. Gratis y sin registro.</p>'
    '<form class="plate" onsubmit="var v=this.m.value.toUpperCase().replace(/[^A-Z0-9]/g,\'\');if(v)location.href=\'historial-coche-matricula.html?m=\'+v;return false">'
    '<label for="hm">Consulta cualquier coche por su matrícula</label><div class="prow"><div class="pl"><span class="eu">E</span><input id="hm" name="m" placeholder="1234 KLM" autocapitalize="characters" autocomplete="off" enterkeyhint="search" aria-label="Matrícula"></div>'
    '<button>Consultar</button></div><p class="note">Año de matriculación, etiqueta DGT oficial, antigüedad y próxima ITV, al momento.</p></form>'
    '<nav class="hchips" aria-label="Lo más buscado estos días"><span>Lo más buscado:</span>' + "".join(_chips_links) + '</nav>')
S['home_side'] = ('<div class="live"><h2>' + _icon("rayo", 18) + 'Hoy en España</h2><p class="sub" id="lvf">Datos oficiales actualizados a diario</p>'
    '<a class="kpi" href="gasolineras-baratas.html"><span>Gasolina 95<small>Precio medio por litro</small></span><b class="kv" id="lv1">—</b></a>'
    '<a class="kpi" href="gasolineras-baratas.html"><span>Diésel<small>Precio medio por litro</small></span><b class="kv" id="lv2">—</b></a>'
    '<a class="kpi" href="ultima-matricula.html"><span>Última matrícula<small>Serie asignada por la DGT</small></span><b class="kv" id="lv3">—</b></a>'
    '<a class="kpi" href="matriculaciones.html"><span id="lv4t">Matriculaciones este mes<small>Todos los vehículos</small></span><b class="kv" id="lv4">—</b></a></div>')
S['home_trust'] = ('<div class="trust"><div class="w tgrid">'
    '<div>' + _icon("datos", 22) + 'Datos oficiales de la DGT y del Ministerio</div>'
    '<div>' + _icon("rayo", 22) + 'Precios y matrículas actualizados a diario</div>'
    '<div>' + _icon("check", 22) + 'Gratis, sin registro y sin descargas</div>'
    '<div>' + _icon("persona", 22) + 'Creado por un tasador del sector</div></div></div>')
S['home_js'] = """(function(){const $=id=>document.getElementById(id),eu=n=>n.toLocaleString('es-ES',{minimumFractionDigits:3,maximumFractionDigits:3})+' €';
const MN=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];
fetch('carb/index.json').then(r=>r.json()).then(j=>{const m=j.medias||{};if(m.g95)$('lv1').textContent=eu(m.g95);if(m.gA)$('lv2').textContent=eu(m.gA);if(j.fecha)$('lvf').textContent='Precios del Ministerio del '+String(j.fecha).split(' ')[0];}).catch(()=>{});
fetch('dgt/ultima.json').then(r=>r.json()).then(u=>{if(u.serie)$('lv3').textContent=(u.numero!=null?String(u.numero).padStart(4,'0')+' ':'')+u.serie;}).catch(()=>{});
fetch('matr/index.json').then(r=>r.json()).then(ix=>{const m=ix.meses[ix.meses.length-1];if(!m)return;$('lv4').textContent=m.total.toLocaleString('es-ES');$('lv4t').innerHTML='Matriculaciones en '+MN[+m.mes.slice(4)-1]+'<small>'+(m.hasta?'Hasta el '+m.hasta.slice(0,5)+' · todos los vehículos':'Todos los vehículos')+'</small>';}).catch(()=>{});})();"""
S["foot_data"] = "Datos oficiales: DGT y Ministerio para la Transición Ecológica."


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
_seo({'calculadora-alcoholemia': ('Calculadora de alcoholemia: ¿cuánto tarda en bajar?', 'Estima tu tasa de alcohol en aire y en sangre según lo que has bebido y tu peso, y cuántas horas tarda en bajar. Límites de la DGT, multas y puntos.'), 'llenar-deposito': ('¿Cuánto cuesta llenar el depósito hoy? Precio por provincia', 'Lo que cuesta hoy llenar el depósito de gasolina o diésel con los precios oficiales del Ministerio: media de España, tu provincia y la gasolinera más barata.'), 'cuota-financiacion-coche': ('Calculadora de financiación de coche: cuota y TAE', 'Calcula la cuota mensual al financiar un coche, la TAE real con la comisión de apertura y los intereses totales. Tabla de cuotas por cada 10.000 €.')})


# --- Mejoras (15/12/2026): historial por matrícula (19 vistas; consulta «como ver el historial de un coche gratis»), última matrícula (7 vistas; tabla de letras por año en el HTML),
#     alcoholemia (69 impresiones, posición 7,5): campaña DGT del 14 al 20/12 y a qué hora estarías a cero al día siguiente. Títulos cortos en las páginas con visitas. ---
S['popular_sub'] = "Lo que más se consulta cada día: la matrícula de un coche, la gasolina de hoy y lo que cuesta un viaje."
def _ins(slug, old, new, faq=()):
    def f(l):
        assert old in l[3], (slug, old)
        l[3] = l[3].replace(old, new + old, 1); l[4] = list(l[4]) + list(faq)
    _mt(slug, f)
_ins("historial-coche-matricula", "<h2>Calendario de ITV de un turismo particular</h2>", """<h2>Cómo ver el historial de un coche gratis</h2>
<p>Sin pagar nada puedes saber bastante más de lo que suele contar un anuncio. Esto es lo que hay gratis y lo que no:</p>
<div style="overflow-x:auto"><table><tr><th>Qué quieres saber</th><th>Dónde</th><th>Precio</th></tr>
<tr><td>Año aproximado, etiqueta ambiental y calendario de ITV</td><td>En esta página, con la matrícula</td><td>Gratis</td></tr>
<tr><td>Fecha exacta de primera matriculación y si algo impide cambiarlo de nombre</td><td>Informe <b>reducido</b> de la DGT</td><td>Gratis</td></tr>
<tr><td>Historial de ITV, kilómetros, titular, datos técnicos y llamadas a revisión pendientes</td><td>Informe <b>completo</b> de la DGT</td><td>8,67 € (tasa 4.1)</td></tr>
<tr><td>Solo las cargas (embargos, reservas de dominio)</td><td>Informe de cargas de la DGT</td><td>De pago</td></tr></table></div>
<p>Los informes de la DGT se piden con la matrícula en su <a href="https://sede.dgt.gob.es/es/vehiculos/informacion-de-vehiculos/informe-de-un-vehiculo/" rel="noopener" target="_blank">sede electrónica</a>, en la app miDGT, en el teléfono 060 o en una jefatura de Tráfico con cita previa. El orden que más ahorra: mira aquí si el año cuadra con el anuncio, pide el reducido gratis antes de ir a ver el coche y paga el completo solo del que vayas a comprar.</p>
<p class="note">Fuente: <a href="https://revista.dgt.es/es/tramites/2025/1015-Informe-de-un-vehiculo.shtml" rel="noopener" target="_blank">«Informe de un vehículo», revista Tráfico y Seguridad Vial de la DGT</a> (noviembre de 2025). Comprueba la tasa en la sede al pedirlo.</p>
""", [("¿Cómo puedo ver el historial de un coche gratis?", "Con la matrícula, en esta página ves el año aproximado, la etiqueta ambiental y el calendario de ITV. Además, el informe reducido de la DGT es gratuito: da la fecha de primera matriculación y si hay algo que impida transferir el coche. El completo, con kilómetros e historial de ITV, es de pago."),
 ("¿Cuánto cuesta el informe completo de la DGT?", "8,67 € (tasa 4.1), según la revista de la DGT. Incluye el historial de ITV, el kilometraje, los datos técnicos y las llamadas a revisión pendientes. Se pide en la sede electrónica, en miDGT, en el 060 o en una jefatura de Tráfico.")])
_ins("ultima-matricula", "<h2>¿Cuántas matrículas hay por cada letra?</h2>", """<h2>Tabla de matrículas por año: letras, antigüedad e ITV</h2>
<p>Busca las tres letras de la matrícula en orden alfabético. La columna de la ITV es la de un turismo particular.</p>
<div style="overflow-x:auto"><table><tr><th>Año</th><th>Letras de la matrícula</th><th>Antigüedad en 2026</th><th>ITV en 2026</th></tr><tr><td>2026</td><td>De NJS en adelante</td><td>Menos de 1 año</td><td>Exento</td></tr><tr><td>2025</td><td>De MXP a NJR</td><td>1 año</td><td>Exento</td></tr><tr><td>2024</td><td>De MMN a MXN</td><td>2 años</td><td>Exento</td></tr><tr><td>2023</td><td>De MDF a MMM</td><td>3 años</td><td>Exento</td></tr><tr><td>2022</td><td>De LVV a MDD</td><td>4 años</td><td>Primera ITV a los 4 años</td></tr><tr><td>2021</td><td>De LMC a LVT</td><td>5 años</td><td>Cada 2 años</td></tr><tr><td>2020</td><td>De LDR a LMB</td><td>6 años</td><td>Cada 2 años</td></tr><tr><td>2019</td><td>De KSS a LDP</td><td>7 años</td><td>Cada 2 años</td></tr><tr><td>2018</td><td>De KGN a KSR</td><td>8 años</td><td>Cada 2 años</td></tr><tr><td>2017</td><td>De JVZ a KGM</td><td>9 años</td><td>Cada 2 años</td></tr><tr><td>2016</td><td>De JKZ a JVY</td><td>10 años</td><td>Pasa a ser cada año</td></tr><tr><td>2015</td><td>De JBY a JKY</td><td>11 años</td><td>Cada año</td></tr><tr><td>2014</td><td>De HVF a JBX</td><td>12 años</td><td>Cada año</td></tr><tr><td>2013</td><td>De HNK a HVD</td><td>13 años</td><td>Cada año</td></tr><tr><td>2012</td><td>De HHT a HNJ</td><td>14 años</td><td>Cada año</td></tr><tr><td>2011</td><td>De HBG a HHS</td><td>15 años</td><td>Cada año</td></tr><tr><td>2010</td><td>De GSR a HBF</td><td>16 años</td><td>Cada año</td></tr><tr><td>2009</td><td>De GKH a GSP</td><td>17 años</td><td>Cada año</td></tr><tr><td>2008</td><td>De FYY a GKG</td><td>18 años</td><td>Cada año</td></tr><tr><td>2007</td><td>De FKC a FYX</td><td>19 años</td><td>Cada año</td></tr><tr><td>2006</td><td>De DVB a FKB</td><td>20 años</td><td>Cada año</td></tr><tr><td>2005</td><td>De DFF a DTZ</td><td>21 años</td><td>Cada año</td></tr><tr><td>2004</td><td>De CRC a DFD</td><td>22 años</td><td>Cada año</td></tr><tr><td>2003</td><td>De CDC a CRB</td><td>23 años</td><td>Cada año</td></tr><tr><td>2002</td><td>De BRT a CDB</td><td>24 años</td><td>Cada año</td></tr><tr><td>2001</td><td>De BDR a BRS</td><td>25 años</td><td>Cada año</td></tr><tr><td>2000</td><td>De BBB a BDP</td><td>26 años</td><td>Cada año</td></tr></table></div>
<p>Las matrículas de los primeros días de enero pueden mezclarse entre dos años, porque la serie no cambia justo el día 1. Si la letra está en el límite, la fecha exacta viene en el permiso de circulación. Para saber cuándo te toca la inspección, usa <a href="cuando-pasar-itv.html">¿cuándo pasar la ITV?</a></p>
""", [("¿De qué año es una matrícula que empieza por L?", "De finales de 2019 a finales de 2022. Las series de 2020 van de la LDR a la LMB, las de 2021 de la LMC a la LVT y las de 2022 empiezan en la LVV."),
 ("¿De qué año es una matrícula que empieza por M?", "De finales de 2022 a 2025: en 2023 la primera serie fue la MDF; en 2024, la MMN, y en 2025, la MXP.")])
_ins("calculadora-alcoholemia", "<h2>Controles de alcohol en Navidad</h2>", """<h2>Si ceno a las 21:00, ¿a qué hora estaría a cero?</h2>
<p>La duda de la mañana siguiente. Horas hasta eliminar todo el alcohol si empiezas a beber a las 21:00, con la misma fórmula y la eliminación media (0,15 g/l por hora):</p>
<div style="overflow-x:auto"><table><tr><th>Lo que bebes en la cena y después</th><th>Hombre de 80 kg</th><th>Mujer de 60 kg</th></tr>
<tr><td>2 cañas y 2 copas de vino</td><td>Hacia las 2:45</td><td>Hacia las 6:30</td></tr>
<tr><td>2 vinos, 1 cava y 1 cubata</td><td>Hacia las 4:15</td><td>Hacia las 8:50</td></tr>
<tr><td>2 vinos, 1 cava y 3 cubatas</td><td>Hacia las 8:40</td><td>Hacia las 16:15 del día siguiente</td></tr></table></div>
<p>Son medias y <b>no sirven para decidir si puedes conducir</b>: hay personas que eliminan solo 0,10 g/l por hora, y entonces todos esos tiempos se alargan la mitad. Dormir no acelera nada. Si has bebido por la noche, no cojas el coche a la mañana siguiente.</p>
""", [("¿Puedo dar positivo a la mañana siguiente de una cena?", "Sí. Con dos vinos, un cava y tres cubatas desde las 21:00, un hombre de 80 kg tardaría de media hasta cerca de las 8:40 en eliminarlo todo, y una mujer de 60 kg, hasta la tarde. Los controles se hacen a cualquier hora, también por la mañana."),
 ("¿Cuándo hay controles de alcohol en Navidad de 2026?", "La DGT tiene una campaña especial hasta el domingo 20 de diciembre de 2026, con más de 30.000 pruebas de alcohol y drogas al día, a cualquier hora y en todo tipo de vías. Fuera de la campaña también hay controles.")])
def _alc(l):
    a = "En diciembre la DGT y las policías locales suelen hacer campañas especiales de control de alcohol y drogas, con controles a cualquier hora y en cualquier vía, también por la mañana."
    assert a in l[3]
    l[3] = l[3].replace(a, 'La DGT ha puesto en marcha una <b>campaña especial hasta el domingo 20 de diciembre de 2026</b>, con <b>más de 30.000 pruebas diarias</b> de alcohol y drogas, a cualquier hora del día y en todo tipo de vías (<a href="https://www.dgt.es/comunicacion/notas-de-prensa/20261214-campana-vigilancia-alcohol-drogas" rel="noopener" target="_blank">nota de la DGT del 14 de diciembre</a>). Las policías locales que se suman la refuerzan en las ciudades.', 1)
_mt("calculadora-alcoholemia", _alc)
_seo({'historial-coche-matricula': ('Historial de un coche gratis por matrícula: año e ITV', 'Escribe la matrícula y mira gratis de qué año es el coche, su etiqueta DGT y cuándo pasa la ITV. Y cómo pedir el informe gratuito de la DGT.'),
 'ultima-matricula': ('¿Por qué letra van las matrículas hoy? Última y por año', 'Última matrícula registrada en la DGT, actualizada cada día, y tabla de matrículas por año: mira de qué año es un coche por sus letras, de 2000 a 2026.'),
 'gasolineras-baratas': ('Gasolineras más baratas cerca de mí: precios de hoy', 'Mapa con los precios oficiales de hoy de todas las gasolineras de España: gasolina 95, diésel, 98, GLP y GNC. Las más baratas cerca de ti y abiertas ahora.'),
 'etiqueta-dgt': ('Comprobar distintivo ambiental por matrícula (DGT)', 'Escribe la matrícula y comprueba gratis tu etiqueta DGT: 0, ECO, C, B o sin distintivo, con datos oficiales de hoy. Cuánto cuesta la pegatina y dónde se pone.'),
 'matriculaciones': ('Coches más vendidos en España 2026, por marca y zona', 'Ranking de los coches más vendidos en 2026 con datos de la DGT y matriculaciones por marca, modelo, provincia y municipio, mes a mes.'),
 'coste-viaje-coche': ('¿Cuánto cuesta un viaje en coche? Gasolina y peajes', 'Calcula la gasolina, los peajes y lo que paga cada persona en tu viaje en coche, con el precio medio del combustible de hoy en España.'),
 'kilometraje-dietas': ('¿A cuánto se paga el kilometraje en 2026? Calculadora', 'El kilometraje exento es de 0,26 € por km en 2026. Calcula lo que te corresponde por tus viajes de trabajo, las dietas exentas y lo que tributa.')})


# --- Mejoras (18/12/2026; foco de Pedro: visitas y AdSense): fuentes oficiales en cada herramienta (bloque «Fuentes y método» de gen.py),
#     alcoholemia (12 vistas, 69 impresiones en posición 7,5): la campaña de la DGT del 14 al 20/12 contada en pasado-presente para que no caduque y Nochevieja,
#     portada: bloque «Conducir en invierno» con enlaces a las páginas que aún no reciben visitas. ---
_DGT = ("Dirección General de Tráfico (DGT)", "https://www.dgt.es/")
_LTRAF = ("Texto refundido de la Ley de Tráfico (RDL 6/2015), BOE", "https://www.boe.es/buscar/act.php?id=BOE-A-2015-11722")
_RGV = ("Reglamento General de Vehículos (RD 2822/1998), BOE", "https://www.boe.es/buscar/act.php?id=BOE-A-1999-1826")
_INF = ("Informe de un vehículo: sede electrónica de la DGT", "https://sede.dgt.gob.es/es/vehiculos/informacion-de-vehiculos/informe-de-un-vehiculo/")
_GEO = ("Geoportal de precios de carburantes del Ministerio para la Transición Ecológica", "https://geoportalgasolineras.es/")
_CRED = ("Ley 16/2011 de contratos de crédito al consumo, BOE", "https://www.boe.es/buscar/act.php?id=BOE-A-2011-10970")
_BDE = ("Banco de España: información para ciudadanos", "https://www.bde.es/wbe/es/para-ciudadanos/")
_AEAT = ("Agencia Tributaria", "https://sede.agenciatributaria.gob.es/")
S['src_default'] = [_DGT, _LTRAF]
S['src'] = {
    "historial-coche-matricula": [_INF, ("«Informe de un vehículo», revista Tráfico y Seguridad Vial de la DGT", "https://revista.dgt.es/es/tramites/2025/1015-Informe-de-un-vehiculo.shtml"), _DGT],
    "etiqueta-dgt": [_DGT, _INF], "ultima-matricula": [_DGT, ("Matriculaciones mensuales: microdatos de la DGT", "https://www.dgt.es/menusecundario/dgt-en-cifras/matraba-listados/matriculaciones-automoviles-mensual.html")],
    "matriculaciones": [("Matriculaciones mensuales: microdatos de la DGT", "https://www.dgt.es/menusecundario/dgt-en-cifras/matraba-listados/matriculaciones-automoviles-mensual.html"), _DGT],
    "transferencia-coche": [_INF, _DGT, _AEAT], "contrato-compraventa-coche": [_INF, _DGT], "contrato-senal-coche": [_DGT],
    "calculadora-alcoholemia": [("Anexo IV de la Ley de Tráfico (infracciones y puntos), BOE", "https://www.boe.es/buscar/act.php?id=BOE-A-2015-11722"), ("Nota de prensa de la DGT: campaña de alcohol y drogas (14/12/2026)", "https://www.dgt.es/comunicacion/notas-de-prensa/20261214-campana-vigilancia-alcohol-drogas"), _DGT],
    "gasolineras-baratas": [_GEO], "llenar-deposito": [_GEO], "coste-viaje-coche": [_GEO, _DGT], "coche-o-tren": [_GEO], "coste-por-km": [_GEO], "coste-anual-coche": [_GEO, _AEAT],
    "consumo-real-coche": [_GEO], "electrico-vs-gasolina": [_GEO], "tiempo-viaje-coche": [_DGT, _LTRAF],
    "kilometraje-dietas": [("Gastos de locomoción exentos: Agencia Tributaria", "https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c03-rendimientos-trabajo/consideracion-fiscal-dietas-asignaciones-gastos-viaje/gastos-locomocion.html"), ("La Moncloa: Hacienda actualiza la compensación por kilometraje", "https://www.lamoncloa.gob.es/serviciosdeprensa/notasprensa/hacienda/Paginas/2023/170723-hacienda-actualiza-compensacion-kilometraje.aspx")],
    "desgravar-coche-autonomo": [("Ley 37/1992 del IVA, BOE", "https://www.boe.es/buscar/act.php?id=BOE-A-1992-28740"), _AEAT],
    "cuota-financiacion-coche": [_CRED, _BDE], "renting-vs-compra": [_CRED, _BDE], "que-coche-me-puedo-permitir": [_BDE, _CRED],
    "impuesto-circulacion": [("Art. 95 del texto refundido de la Ley de Haciendas Locales (RDL 2/2004), BOE", "https://www.boe.es/buscar/act.php?id=BOE-A-2004-4214")],
    "impuesto-matriculacion": [_AEAT, _DGT], "depreciacion-coche": [_AEAT, _DGT],
    "recuperar-puntos-carnet": [("Consulta de puntos: sede electrónica de la DGT", "https://sede.dgt.gob.es/es/permisos-de-conducir/permiso-por-puntos/consulta-de-puntos/"), _LTRAF],
    "multa-exceso-velocidad": [_LTRAF, ("Multas: sede electrónica de la DGT", "https://sede.dgt.gob.es/es/multas/")], "radar-de-tramo": [_LTRAF, _DGT],
    "plazo-pronto-pago-multa": [("Multas: sede electrónica de la DGT", "https://sede.dgt.gob.es/es/multas/"), _LTRAF],
    "cuando-pasar-itv": [("ITV: información de la Administración (administracion.gob.es)", "https://administracion.gob.es/pag_Home/Tu-espacio-europeo/derechos-obligaciones/ciudadanos/vehiculos/itv.html"), _RGV],
    "equivalencia-neumaticos": [_RGV, _DGT], "cuando-cambiar-neumaticos": [_RGV, _DGT], "distancia-frenado": [_DGT],
    "calculadora-anticongelante": [_DGT], "autonomia-coche-electrico-invierno": [_DGT],
}
def _alc2(l):
    a = 'La DGT ha puesto en marcha una <b>campaña especial hasta el domingo 20 de diciembre de 2026</b>, con'
    assert a in l[3]
    l[3] = l[3].replace(a, 'Del <b>14 al 20 de diciembre de 2026</b> la DGT hace una campaña especial, con', 1)
    b = 'Las policías locales que se suman la refuerzan en las ciudades.'
    assert b in l[3]
    l[3] = l[3].replace(b, b + ' Pasada esa semana los controles siguen: en Nochevieja, Año Nuevo y Reyes puede haberlos a cualquier hora, también por la mañana.</p>\n'
        '<h2>Nochevieja y Año Nuevo: lo que conviene saber</h2>\n<p>La cena de Nochevieja empieza tarde y la fiesta suele alargarse, así que el problema no es la vuelta a casa de madrugada (que muchos ya hacen en taxi) sino <b>el coche del día 1 por la mañana o a mediodía</b>. Con la eliminación media de 0,15 g/l por hora, quien termina de beber a las 4:00 con 1,0 g/l en sangre no vuelve a cero hasta pasadas las 10:30, y una persona que elimina más despacio, bastante después. Para un conductor novel o profesional, el límite es de 0,3 g/l en sangre (0,15 mg/l en aire), así que el margen es todavía menor.</p>\n'
        '<p>Tres decisiones que evitan el problema: dejar el coche en casa si la cena es fuera, decidir antes quién conduce y no bebe nada, y no coger el coche el día 1 hasta haber dormido y haber pasado las horas que te da la calculadora con un margen amplio. Para la vuelta de las fiestas, mira el <a href="coste-viaje-coche.html">coste del viaje</a>, la <a href="tiempo-viaje-coche.html">hora de llegada con paradas</a> y si te sale mejor el <a href="coche-o-tren.html">tren o el autobús</a>.', 1)
    l[4] = [(q, "La DGT hizo una campaña especial del 14 al 20 de diciembre de 2026, con más de 30.000 pruebas de alcohol y drogas al día. Fuera de esa semana también hay controles, a cualquier hora y en cualquier vía, también en Nochevieja, Año Nuevo y Reyes.") if q.startswith("¿Cuándo hay controles de alcohol en Navidad") else (q, a2) for q, a2 in l[4]]
    l[4] = list(l[4]) + [("¿A qué hora puedo conducir el 1 de enero si he bebido en Nochevieja?", "Depende de cuánto hayas bebido y de cuándo paraste, no de las horas que hayas dormido. El cuerpo elimina de media 0,15 g/l por hora: con 1,0 g/l en sangre a las 4:00, no estarías a cero hasta pasadas las 10:30, y hay personas que tardan bastante más. Calcula tu caso arriba y deja un margen amplio.")]
_mt("calculadora-alcoholemia", _alc2)
S['home_extra'] = S['home_extra'].replace('<p><b>Usas tu coche para trabajar.</b>', '<p><b>Conduces en pleno invierno.</b> Mira si tus ruedas están para cambiar con <a href="cuando-cambiar-neumaticos.html">¿cuándo cambiar los neumáticos?</a> y la <a href="equivalencia-neumaticos.html">equivalencia de medidas</a>, comprueba la mezcla del radiador con la <a href="calculadora-anticongelante.html">calculadora de anticongelante</a> y cuántos metros necesitas para parar sobre mojado en la <a href="distancia-frenado.html">distancia de frenado</a>. Si tu coche es eléctrico, calcula cuánta <a href="autonomia-coche-electrico-invierno.html">autonomía pierde con el frío</a>, y si la ITV te caduca en estas fechas, mira <a href="cuando-pasar-itv.html">cuándo pasarla</a>.</p>\n<p><b>Usas tu coche para trabajar.</b>', 1)
assert 'autonomia-coche-electrico-invierno.html">autonomía pierde' in S['home_extra']
S['about_data'] = "<p>Los datos en directo salen de fuentes públicas oficiales: el fichero de distintivos ambientales y los microdatos de matriculaciones de la <a href=\"https://www.dgt.es/\" rel=\"noopener\" target=\"_blank\">DGT</a>, que descargamos cada día, y los precios de las gasolineras que publica el Ministerio para la Transición Ecológica. Las fórmulas de impuestos, multas y plazos siguen la normativa publicada en el <a href=\"https://www.boe.es/\" rel=\"noopener\" target=\"_blank\">BOE</a>, que enlazamos en cada página. No mostramos datos de los titulares de los vehículos.</p>"


# --- Guía (20/12/2026, para AdSense: contenido original más allá de las calculadoras) ---
S['tools'].append(("guia-viaje-coche-navidad", "Guía: viaje en coche en Navidad", "Qué revisar antes de salir, cuánto cuesta el viaje y qué multas evitar estas fiestas.", "Guía"))
for _c in S['cats']:
    if _c[0] == "gasolina":
        _c[3].append("guia-viaje-coche-navidad")
S['src']["guia-viaje-coche-navidad"] = [_DGT, _LTRAF, _GEO]
P.append(("guia-viaje-coche-navidad", "Viaje en coche en Navidad: qué revisar, cuánto cuesta y multas",
"Guía para viajar en coche estas fiestas: revisión antes de salir, coste del viaje con el precio de la gasolina de hoy, paradas, alcohol y las multas más comunes.",
"""<p class="lead">En Navidad millones de personas cogen el coche para ver a la familia, muchas veces de noche, con frío y después de comidas largas. Esta guía reúne lo que conviene revisar antes de salir, cuánto cuesta realmente el viaje y las sanciones que más se ponen estos días.</p>
<h2>Antes de salir: 6 cosas que revisar en 15 minutos</h2>
<ol><li><b>Neumáticos.</b> El dibujo debe tener al menos 1,6 mm (el mínimo legal), aunque en invierno conviene bastante más. Revisa la presión en frío con la carga del viaje: suele venir en una pegatina en el marco de la puerta del conductor.</li>
<li><b>Luces y escobillas.</b> Anochece antes de las 18:30: comprueba cortas, largas, antiniebla e intermitentes, y cambia las escobillas si dejan rayas.</li>
<li><b>Líquidos.</b> Aceite, refrigerante con anticongelante y el líquido del limpiaparabrisas apto para heladas. La proporción de anticongelante la calculas en la <a href="calculadora-anticongelante.html">calculadora de anticongelante</a>.</li>
<li><b>Baliza V16 conectada.</b> Desde el 1 de enero de 2026 es la forma de señalizar una avería o un accidente en vía interurbana, en lugar de los triángulos. Llévala a mano, no en el fondo del maletero.</li>
<li><b>Documentación e ITV.</b> Permiso de circulación, seguro en vigor e ITV al día. Si dudas de la fecha, mírala en <a href="cuando-pasar-itv.html">cuándo pasar la ITV</a>.</li>
<li><b>Si vas a la montaña,</b> cadenas o neumáticos de invierno, y consulta el estado de las carreteras en la DGT antes de salir.</li></ol>
<h2>¿Cuánto cuesta el viaje?</h2>
<p>El gasto principal es el combustible: kilómetros × consumo real ÷ 100 × precio del litro. Un viaje de 500 km con un coche que gasta 6,5 l/100 km consume 32,5 litros: a 1,45 €/l son unos <b>47 € por trayecto</b>, 94 € ida y vuelta, sin contar peajes. Con cuatro personas, menos de 24 € por cabeza. Lo calculas con tus datos en el <a href="coste-viaje-coche.html">coste del viaje en coche</a>, compáralo con el tren o el autobús en <a href="coche-o-tren.html">¿coche o tren?</a> y busca dónde repostar en <a href="gasolineras-baratas.html">gasolineras baratas cerca de ti</a>: entre la gasolinera más cara y la más barata de una misma ciudad puede haber 15-20 céntimos por litro, unos 8-10 € en cada depósito.</p>
<h2>Paradas y tiempo real de viaje</h2>
<p>La DGT recomienda parar a descansar cada 2 horas o 200 km. En un viaje de 6 horas son al menos dos paradas de 20 minutos, así que la hora de llegada real se retrasa casi una hora respecto a lo que dice el navegador. Calcúlalo con paradas incluidas en el <a href="tiempo-viaje-coche.html">tiempo de viaje en coche</a>. Si conducen dos personas, turnaos en cada parada.</p>
<h2>Alcohol: los límites y lo que tarda en bajar</h2>
<p>El límite general es de 0,25 mg/l en aire espirado (0,5 g/l en sangre) y de 0,15 mg/l para conductores noveles y profesionales. Superarlo supone 500 € y 4 puntos, y por encima de 0,50 mg/l, 1.000 € y 6 puntos; a partir de 0,60 mg/l ya es delito. El cuerpo elimina el alcohol despacio, y ni el café ni una ducha lo aceleran: después de una comida larga con vino puedes seguir por encima del límite a la mañana siguiente. Haz una estimación en la <a href="calculadora-alcoholemia.html">calculadora de alcoholemia</a>, y si has bebido, no conduzcas.</p>
<h2>Las multas más comunes en estas fechas</h2>
<ul><li><b>Velocidad:</b> los controles se multiplican en las operaciones especiales de Navidad. Qué te puede caer según la velocidad lo ves en la <a href="multa-exceso-velocidad.html">calculadora de multas</a>, y cómo funcionan los radares de tramo en <a href="radar-de-tramo.html">radar de tramo</a>.</li>
<li><b>Móvil al volante y cinturón:</b> sanciones con pérdida de puntos; los niños, siempre en su sistema de retención adecuado a su talla.</li>
<li><b>Carga mal colocada:</b> los regalos y maletas no pueden tapar la visión ni ir sueltos en el habitáculo.</li></ul>
<p>Si te ponen una multa, pagarla en los primeros 20 días naturales tiene un 50 % de descuento: la fecha exacta la calculas en el <a href="plazo-pronto-pago-multa.html">plazo de pronto pago</a>. Y si has perdido puntos, mira cómo recuperarlos en <a href="recuperar-puntos-carnet.html">recuperar puntos del carnet</a>.</p>""",
[("¿Es obligatoria la baliza V16 en 2026?", "Sí. Desde el 1 de enero de 2026 la baliza V16 conectada es el dispositivo para señalizar un vehículo detenido en vía interurbana en lugar de los triángulos."),
 ("¿Cada cuánto hay que parar en un viaje largo?", "La DGT recomienda descansar cada 2 horas o 200 km, unos 20 minutos, y no conducir más de 8 horas al día."),
 ("¿Cuánto cuesta un viaje de 500 km en coche?", "Con un consumo de 6,5 l/100 km y la gasolina a 1,45 €/l, unos 47 € de combustible por trayecto, sin peajes. Con tus datos lo calculas en la calculadora de coste del viaje.")],
"Viaje en coche en Navidad: qué revisar, cuánto cuesta y qué multas evitar"))


# --- Guía 2 (20/12/2026): comprar coche de segunda mano ---
S['tools'].append(("guia-comprar-coche-segunda-mano", "Guía: comprar coche de segunda mano", "Lo que cuesta además del precio, qué revisar antes de pagar y cómo no equivocarte con el papeleo.", "Guía"))
for _c in S['cats']:
    if _c[0] == "comprar":
        _c[3].append("guia-comprar-coche-segunda-mano")
S['src']["guia-comprar-coche-segunda-mano"] = [_DGT, _INF, _AEAT, _BDE]
P.append(("guia-comprar-coche-segunda-mano", "Comprar coche de segunda mano: lo que cuesta y qué revisar",
"Guía para comprar un coche usado sin sorpresas: transferencia e ITP, informe de la DGT, ITV, contrato, financiación y gastos del primer año, con un ejemplo en euros.",
"""<p class="lead">El precio del anuncio es solo una parte de lo que cuesta un coche de segunda mano. A la cuenta hay que sumar el impuesto y la tasa del cambio de nombre, el seguro, el mantenimiento que suele tocar al comprarlo y, si lo financias, los intereses. Esta guía ordena todo lo que conviene revisar y pagar, en el orden en que te lo vas a encontrar.</p>
<h2>1. Antes de ir a verlo: el informe de la DGT</h2>
<p>Con la matrícula puedes pedir a la DGT el informe del vehículo: número de propietarios, fechas de cada cambio, kilómetros anotados en las ITV, si tiene embargos o cargas y si consta como robado. Un coche con un embargo puede impedirte ponerlo a tu nombre. Te explicamos cómo leerlo en el <a href="historial-coche-matricula.html">historial del coche por matrícula</a>, y la <a href="etiqueta-dgt.html">etiqueta ambiental</a> la consultas al momento: importa si vives en una ciudad con zona de bajas emisiones.</p>
<h2>2. Cuando lo ves: qué mirar</h2>
<ul><li><b>Kilómetros coherentes</b> con los de las ITV del informe y con el desgaste del volante, los pedales y los asientos.</li>
<li><b>ITV en vigor</b> y la fecha de la próxima: si vence pronto, cuéntalo en el precio (<a href="cuando-pasar-itv.html">cuándo pasar la ITV</a>).</li>
<li><b>Neumáticos, frenos y correa de distribución:</b> pide facturas del mantenimiento. Cambiar la distribución o cuatro ruedas puede costar varios cientos de euros.</li>
<li><b>Prueba en carretera</b> en frío y en caliente, y si puedes, una revisión en un taller de confianza antes de cerrar el trato.</li></ul>
<h2>3. Lo que pagas además del precio</h2>
<p>Si compras a un <b>particular</b>, pagas el impuesto de transmisiones (ITP) a tu comunidad autónoma: un porcentaje que depende de la comunidad, calculado sobre el precio o sobre el valor que fija Hacienda para ese modelo y antigüedad si es mayor. Además, la tasa de cambio de titularidad de la DGT, 55,70 € para coches y motos, y la gestoría si la usas. Si compras a un <b>concesionario o compraventa con factura</b>, normalmente no pagas ITP porque la operación ya lleva su impuesto. Calcula tu caso en la <a href="transferencia-coche.html">calculadora de transferencia</a>.</p>
<h2>Ejemplo con números</h2>
<p>Compras a un particular un coche de 9.000 € en una comunidad con un ITP del 4 %, y el valor de Hacienda es menor que el precio. ITP: 360 €. Tasa DGT: 55,70 €. Sin gestoría, el cambio de nombre cuesta <b>415,70 €</b>. Si además le tocan ruedas nuevas (unos 300-400 €) y el seguro del primer año, el coste real del primer mes puede pasar de los 10.000 €. Pon todos los gastos del año en el <a href="coste-anual-coche.html">coste anual del coche</a>, incluido el <a href="impuesto-circulacion.html">impuesto de circulación</a>.</p>
<h2>4. El papeleo: contrato y pago</h2>
<ul><li><b>Señal:</b> si vas a reservarlo, deja por escrito el importe y qué pasa si alguno se echa atrás. Tienes un modelo en el <a href="contrato-senal-coche.html">contrato de señal</a>.</li>
<li><b>Contrato de compraventa:</b> con los datos de los dos, el coche, el precio, los kilómetros y la fecha y hora de entrega (desde ese momento las multas son del comprador). Rellénalo en el <a href="contrato-compraventa-coche.html">contrato de compraventa</a>.</li>
<li><b>Pago:</b> mejor por transferencia o cheque bancario que en efectivo, y siempre contra la entrega de la documentación.</li></ul>
<h2>5. Si lo financias</h2>
<p>Fíjate en la <b>TAE</b>, no solo en el TIN, y en las comisiones de apertura: un préstamo de 8.000 € a 5 años puede costar más de 1.500 € en intereses. Calcula la cuota y el coste total en la <a href="cuota-financiacion-coche.html">calculadora de financiación</a>, y antes de decidir el presupuesto, mira <a href="que-coche-me-puedo-permitir.html">qué coche te puedes permitir</a> con tus ingresos. Para saber cuánto valdrá dentro de unos años, la <a href="depreciacion-coche.html">calculadora de depreciación</a>.</p>""",
[("¿Cuánto cuesta cambiar de nombre un coche de segunda mano?", "Comprando a un particular: el ITP de tu comunidad (un porcentaje del precio o del valor de Hacienda) más la tasa de la DGT de 55,70 €, y la gestoría si la usas. Comprando a un profesional con factura, normalmente solo la tasa."),
 ("¿Qué debo revisar antes de comprar un coche usado?", "El informe de la DGT (cargas, propietarios y kilómetros en las ITV), la ITV en vigor, las facturas de mantenimiento, el estado de neumáticos y frenos, y una prueba en carretera."),
 ("¿Quién paga las multas después de vender el coche?", "Desde la fecha y hora de entrega que figura en el contrato, el comprador. Por eso conviene ponerlas por escrito y notificar la venta a la DGT cuanto antes.")],
"Comprar un coche de segunda mano: lo que cuesta y qué revisar"))


# --- Guía 3 (20/12/2026): qué hacer con una multa de tráfico ---
S['tools'].append(("guia-multa-trafico", "Guía: qué hacer con una multa de tráfico", "Pagar con descuento, recurrir o identificar al conductor: plazos, puntos y errores que salen caros.", "Guía"))
for _c in S['cats']:
    if _c[0] == "multas":
        _c[3].append("guia-multa-trafico")
S['src']["guia-multa-trafico"] = [_DGT, _LTRAF]
P.append(("guia-multa-trafico", "Qué hacer con una multa de tráfico: pagar, recurrir y plazos",
"Guía para saber qué hacer al recibir una multa de tráfico: pagar con el 50 % de descuento, recurrir, identificar al conductor, puntos y plazos, con ejemplos.",
"""<p class="lead">Al recibir una multa de tráfico tienes tres caminos: pagarla con descuento, recurrirla o, si no conducías tú, identificar a quien lo hacía. Elegir bien y a tiempo puede ahorrarte la mitad del importe o los puntos del carnet.</p>
<h2>1. Comprueba que la multa es tuya y está bien</h2>
<p>Revisa la matrícula, la fecha, la hora y el lugar, la infracción y si conlleva pérdida de puntos. Las multas de la DGT se pueden consultar en su sede electrónica y en el tablón edictal (TESTRA), que es donde se publican las que no se han podido notificar en mano.</p>
<h2>2. Pagar con un 50 % de descuento</h2>
<p>Si pagas en los <b>20 días naturales</b> siguientes a la notificación, el importe se reduce a la mitad: una multa de 200 € se queda en 100 €. A cambio, renuncias a presentar alegaciones y el procedimiento termina. Si la infracción quita puntos, los pierdes igualmente. Calcula la fecha límite en el <a href="plazo-pronto-pago-multa.html">plazo de pronto pago</a>.</p>
<h2>3. Recurrir</h2>
<p>Tienes el mismo plazo de 20 días naturales para presentar alegaciones. Merece la pena si hay un error claro (matrícula, lugar, señalización que no existía) o si puedes probar que no cometiste la infracción. Si recurres y pierdes, pagarás el importe completo, sin descuento. En una multa de radar, comprueba también el margen de error: cuánto te pueden multar según la velocidad lo ves en la <a href="multa-exceso-velocidad.html">calculadora de multas</a>, y cómo se calcula en un tramo, en <a href="radar-de-tramo.html">radar de tramo</a>.</p>
<h2>4. Si no conducías tú</h2>
<p>El titular del vehículo debe identificar al conductor en el plazo de la notificación. No hacerlo sin causa justificada es una infracción muy grave con una multa mucho mayor que la original. Si vendiste el coche y el contrato tiene fecha y hora de entrega anterior a la multa, aporta el <a href="contrato-compraventa-coche.html">contrato de compraventa</a>.</p>
<h2>Los puntos del carnet</h2>
<p>Las infracciones graves y muy graves pueden quitar de 2 a 6 puntos. Si te quedas sin ninguno, pierdes la vigencia del permiso. Los puntos se recuperan pasando un tiempo sin infracciones o con un curso de sensibilización: cómo y cuándo, en <a href="recuperar-puntos-carnet.html">recuperar puntos del carnet</a>.</p>
<h2>Errores que salen caros</h2>
<ul><li><b>Dejar pasar los 20 días</b> sin pagar ni recurrir: pierdes el descuento.</li>
<li><b>Recurrir sin pruebas</b> solo para ganar tiempo: si pierdes, pagas el doble que con el descuento.</li>
<li><b>No identificar al conductor</b> cuando te lo piden.</li>
<li><b>Ignorar el TESTRA:</b> si cambiaste de domicilio y no lo actualizaste en la DGT, la multa se da por notificada allí.</li></ul>""",
[("¿Cuánto descuento tiene pagar una multa pronto?", "Un 50 % si se paga en los 20 días naturales siguientes a la notificación. A cambio, se renuncia a presentar alegaciones."),
 ("¿Si pago con descuento pierdo los puntos?", "Sí. El pronto pago reduce el importe, pero no evita la pérdida de puntos si la infracción la lleva aparejada."),
 ("¿Qué pasa si no identifico al conductor?", "Es una infracción muy grave para el titular, con una multa mucho mayor que la original.")],
"Qué hacer con una multa de tráfico: pagar, recurrir y plazos"))


# --- Autoría (20/12/2026, Pedro lo autorizó): firma de revisión en las guías y en «Sobre CocheCuentas» ---
_BYLINE = '<p class="byline" style="margin-top:28px;padding-top:14px;border-top:1px solid #e5e7eb;color:#4a5165;font-size:.95rem">Revisado por <b>Pedro Godino</b>, asesor comercial y tasador de vehículos en Málaga, con experiencia en venta de coches nuevos y de ocasión, tasación y financiación en concesionario.</p>'
for _i, _p in enumerate(P):
    if _p[0].startswith("guia-") and "class=\"byline\"" not in _p[3]:
        _p = list(_p); _p[3] = _p[3] + _BYLINE; P[_i] = tuple(_p)
S['about_data'] = S['about_data'] + "<h2>Quién revisa los contenidos</h2><p>Las guías y los textos sobre compra, venta, tasación y financiación de coches los revisa Pedro Godino, asesor comercial y tasador de vehículos en Málaga, que trabaja a diario con compradores de coches nuevos y de ocasión. Las cifras oficiales (DGT, Hacienda, Ministerio) se enlazan siempre a su fuente.</p>"


# --- Enlaces a las guías desde sus calculadoras (20/12/2026) ---
_GL = {'guia-viaje-coche-navidad': ['coste-viaje-coche', 'tiempo-viaje-coche', 'calculadora-alcoholemia', 'gasolineras-baratas', 'llenar-deposito', 'coche-o-tren'], 'guia-comprar-coche-segunda-mano': ['transferencia-coche', 'historial-coche-matricula', 'contrato-compraventa-coche', 'contrato-senal-coche', 'cuota-financiacion-coche', 'depreciacion-coche', 'que-coche-me-puedo-permitir'], 'guia-multa-trafico': ['multa-exceso-velocidad', 'radar-de-tramo', 'plazo-pronto-pago-multa', 'recuperar-puntos-carnet', 'calculadora-alcoholemia']}
_GT = {t[0]: (lambda x: x[:1].upper() + x[1:])(t[1].replace("Guía: ", "")) for t in S['tools'] if t[0].startswith("guia-")}
_by = {}
for _g, _ps in _GL.items():
    for _s in _ps:
        _by.setdefault(_s, []).append(_g)
for _i, _p in enumerate(P):
    if _p[0] in _by and 'class="relguia"' not in _p[3]:
        _l = " · ".join(f'<a href="{_g}.html">{_GT[_g]}</a>' for _g in _by[_p[0]] if _g in _GT)
        _p = list(_p); _p[3] = _p[3] + f'<p class="relguia" style="margin-top:22px"><b>Guía relacionada:</b> {_l}</p>'; P[_i] = tuple(_p)


# --- Firma de revisión también en las calculadoras de compra, venta, tasación y financiación (20/12/2026) ---
_REV = {"cuota-financiacion-coche", "que-coche-me-puedo-permitir", "depreciacion-coche", "renting-vs-compra",
        "transferencia-coche", "historial-coche-matricula", "contrato-compraventa-coche", "contrato-senal-coche"}
for _i, _p in enumerate(P):
    if _p[0] in _REV and 'class="byline"' not in _p[3]:
        _p = list(_p); _p[3] = _p[3] + _BYLINE; P[_i] = tuple(_p)


# --- Mejoras (22/12/2026, 6:23; foco de Pedro: visitas y AdSense) ---
# Financiación (147 impresiones en posición 29 a 28 días; tema con anunciantes que pagan más): concesionario con descuento frente a préstamo del banco, con un ejemplo calculado
# (cuotas con la fórmula francesa; TAE con la comisión; amortización anticipada con el máximo del 1 % del art. 30 de la Ley 16/2011).
def _fin2(l):
    old = "<h2>Cómo calculamos la TAE</h2>"
    assert old in l[3]
    l[3] = l[3].replace(old, """<h2>¿Financiar en el concesionario o pedir un préstamo al banco?</h2>
<p>El concesionario suele ofrecer un <b>descuento si financias con su financiera</b>, a cambio de un interés más alto y una comisión de apertura. El banco da un préstamo más barato, pero pagas el precio sin descuento. Para saber qué sale mejor hay que comparar el <b>dinero total que pagas</b>, no la cuota ni el TIN. Ejemplo con un coche de 20.000 €, 4.000 € de entrada y 60 meses:</p>
<div style="overflow-x:auto"><table><tr><th></th><th>Concesionario</th><th>Préstamo del banco</th></tr>
<tr><td>Precio del coche</td><td>18.500 € (1.500 € de descuento por financiar)</td><td>20.000 €</td></tr>
<tr><td>Importe financiado</td><td>14.500 € + 435 € de comisión (3 %) = 14.935 €</td><td>16.000 €, sin comisión</td></tr>
<tr><td>TIN</td><td>9,99 %</td><td>7,5 %</td></tr>
<tr><td>TAE</td><td>11,88 %</td><td>7,76 %</td></tr>
<tr><td>Cuota mensual</td><td>317,25 €</td><td>320,61 €</td></tr>
<tr><td>Intereses y comisión</td><td>4.535 €</td><td>3.236 €</td></tr>
<tr><td><b>Total pagado (con la entrada)</b></td><td><b>23.035 €</b></td><td><b>23.236 €</b></td></tr></table></div>
<p>Con una TAE mucho más alta, el concesionario sale <b>unos 200 € más barato</b> gracias al descuento. Con un descuento de 500 € en vez de 1.500 €, sería al revés. Por eso conviene pedir siempre las dos ofertas por escrito y meterlas en la calculadora de arriba.</p>
<p><b>La jugada del préstamo corto:</b> si tienes el dinero, puedes aceptar la financiación para conseguir el descuento y devolverla pronto. Por ley, la comisión por amortizar antes no puede pasar del <b>1 % de lo que devuelves</b> si queda más de un año de préstamo (0,5 % si queda menos). En el ejemplo, devolver todo tras la primera cuota cuesta 317 € de cuota, unos 14.742 € de capital pendiente y 147 € de comisión: el coche saldría por unos <b>19.207 €</b>, casi 800 € menos que pagándolo al contado. Antes de firmar, lee si el descuento exige mantener la financiación un tiempo mínimo o contratar un seguro: si es así, súmalo a la cuenta.</p>
<h2>Cómo calculamos la TAE</h2>""", 1)
    l[4] = list(l[4]) + [
        ("¿Es mejor financiar el coche con el concesionario o con el banco?", "Depende del descuento que te hagan por financiar. Compara el total pagado: en un coche de 20.000 € a 60 meses, un descuento de 1.500 € con un TIN del 9,99 % y un 3 % de comisión sale unos 200 € más barato que un préstamo bancario al 7,5 % sin descuento. Con menos descuento, gana el banco."),
        ("¿Puedo financiar en el concesionario y devolverlo al mes siguiente?", "Sí. La Ley 16/2011 de crédito al consumo permite amortizar en cualquier momento con una comisión máxima del 1 % de lo que devuelves (0,5 % si queda menos de un año). Comprueba antes si el descuento te obliga a mantener la financiación un tiempo mínimo.")]
_mt("cuota-financiacion-coche", _fin2)
_seo({'cuota-financiacion-coche': ('Calculadora de financiación de coche: cuota, TAE y total', 'Calcula la cuota de tu coche financiado, la TAE con la comisión y el total que pagas. ¿Concesionario con descuento o préstamo del banco? Ejemplo con cifras.'),
      'calculadora-alcoholemia': ('Calculadora de alcoholemia: ¿cuándo puedo conducir?', 'Calcula tu tasa de alcohol según lo que has bebido y tu peso, y a qué hora vuelves a estar a cero. Límites de la DGT (0,25 mg/l), multas y puntos.')})


# --- Mejoras (25/12/2026, 6:23; foco de Pedro: visitas y AdSense) ---
# Transferencia (7 vistas; muchas compraventas de usados en diciembre y enero): comprar a final de año, impuesto de circulación y tabla de Hacienda que se aplica.
# Llenar el depósito (10 vistas; viajes de vuelta de Navidad): kilómetros que da un depósito según el consumo.
_ins("transferencia-coche", "<h2>Pasos para hacer la transferencia</h2>", """<h2>Comprar un coche usado en diciembre o en enero: lo que hay que saber</h2>
<ul><li><b>Impuesto de circulación:</b> lo paga entero quien figure como titular en la DGT el <b>1 de enero</b>. Si el cambio de nombre no está hecho antes de esa fecha, el recibo del año le llegará al vendedor. La ley no reparte el impuesto entre comprador y vendedor; si queréis repartirlo, ponedlo por escrito en el <a href="contrato-compraventa-coche.html">contrato de compraventa</a>. Calcula cuánto es en el <a href="impuesto-circulacion.html">impuesto de circulación de tu ayuntamiento</a>.</li>
<li><b>Tablas de Hacienda:</b> el ITP se calcula con la Orden de precios medios vigente en la <b>fecha de la compra</b> (la del contrato), no en la de la gestión. Hacienda publica una orden nueva para cada año, con los precios de los modelos y la tabla de antigüedad.</li>
<li><b>La antigüedad cuenta por años cumplidos:</b> si el coche cumple un año más desde su primera matriculación pocos días después de la compra, su valor fiscal baja de tramo. En un coche de 5 años con un modelo nuevo de 20.000 €, pasar del 47 % al 39 % baja el valor fiscal de 9.400 € a 7.800 € (64 € menos de ITP al 4 %), aunque solo importa si el precio que pagas es menor que ese valor.</li>
<li><b>Plazo:</b> el ITP se paga en un mes desde la firma del contrato, y el vendedor debe comunicar la venta a la DGT. Antes de firmar, mira el <a href="historial-coche-matricula.html">historial del coche por su matrícula</a> y la <a href="guia-comprar-coche-segunda-mano.html">guía para comprar un coche de segunda mano</a>.</li></ul>
""", [("Si compro un coche en diciembre, ¿quién paga el impuesto de circulación del año siguiente?", "Quien sea titular en la DGT el 1 de enero. Si la transferencia no está tramitada para entonces, el ayuntamiento cobrará el año entero al vendedor, salvo que hayáis pactado otra cosa en el contrato y os lo compenséis entre vosotros."),
 ("¿Qué tabla de Hacienda se aplica si compro en enero?", "La Orden de precios medios de venta vigente en la fecha del contrato. Si firmas en enero, se aplica la del nuevo año, con los precios de los modelos actualizados y el coche un año más antiguo si ya ha cumplido años desde su primera matriculación.")])

def _km_dep():
    r = ""
    for cap in (40, 50, 60, 70):
        r += f"<tr><td>{cap} litros</td>" + "".join(f"<td>{int(cap / c * 100 / 10 + .5) * 10:,} km</td>".replace(",", ".") for c in (5, 6.5, 8)) + "</tr>"
    return r
_ins("llenar-deposito", "<h2>Cómo pagar menos cada vez que llenas</h2>", f"""<h2>¿Cuántos kilómetros hago con un depósito lleno?</h2>
<p>Depende del tamaño del depósito y del consumo real de tu coche (en viaje por autovía a 120 km/h suele ser 1 o 2 litros más que el homologado). Autonomía aproximada con el depósito lleno hasta vaciarlo (deja siempre un margen de reserva):</p>
<div style="overflow-x:auto"><table><tr><th>Depósito</th><th>A 5 l/100 km</th><th>A 6,5 l/100 km</th><th>A 8 l/100 km</th></tr>{_km_dep()}</table></div>
<p>Para el viaje de vuelta de las fiestas: Madrid-Valencia (unos 360 km) o Madrid-Sevilla (unos 530 km) se hacen con un solo depósito en casi cualquier compacto, así que no hace falta parar a repostar en la autovía, donde el litro suele ser más caro. Llena antes de salir en la gasolinera más barata de tu zona, que encuentras en el <a href="gasolineras-baratas.html">mapa de gasolineras baratas</a>, y calcula lo que cuesta el trayecto completo, con peajes y por persona, en el <a href="coste-viaje-coche.html">coste del viaje en coche</a>. Si no sabes cuánto gasta tu coche de verdad, calcúlalo con dos repostajes en el <a href="consumo-real-coche.html">consumo real</a>.</p>
""", [("¿Cuántos kilómetros hago con un depósito de 50 litros?", "Unos 1.000 km si tu coche gasta 5 l/100 km, unos 770 km a 6,5 l/100 km y unos 630 km a 8 l/100 km. En autovía a 120 km/h, cuenta con algo menos que en el consumo homologado.")])


# --- Mejoras (29/12/2026, 6:23; foco de Pedro: visitas y AdSense) ---
# Tiempo de viaje (211 impresiones en posición 6,4 y 0 clics a 28 días): título con la pregunta real, tabla de 12 trayectos más
# calculada con el mismo método de la página y la vuelta de Reyes (miércoles 6/1/2027).
def _tv_tabla():
    import math
    rr = [("Madrid–Zaragoza", 315), ("Madrid–Valladolid", 195), ("Madrid–Salamanca", 215), ("Madrid–Granada", 420), ("Madrid–Alicante", 420),
          ("Madrid–Murcia", 400), ("Madrid–Badajoz", 400), ("Madrid–Oviedo", 445), ("Madrid–Santander", 390), ("Sevilla–Málaga", 205),
          ("Barcelona–Zaragoza", 305), ("Valencia–Alicante", 170)]
    hm = lambda m: f"{int(m // 60)} h {int(round(m % 60)):02d} min"
    r = ""
    for n, d in rr:
        vol = d / 100 * 60; par = max(0, math.ceil((d - 30) / 200) - 1)  # sin parar a menos de 30 km del destino
        r += f"<tr><td>{n}</td><td>{d}</td><td>{hm(vol)}</td><td>{hm(vol + 20 * par)}</td><td>{par}</td><td>{d * 6.5 / 100 * 1.55:.0f} €</td></tr>"
    return r
def _tv(l):
    o = "<h2>Consejos para un viaje largo en invierno</h2>"; assert o in l[3]
    l[3] = l[3].replace(o, """<h2>Más trayectos: cuánto se tarda en coche entre ciudades</h2>
<p>Con el mismo método de la calculadora (100 km/h de media por autovía, una parada de 20 minutos cada 2 horas o 200 km y un coche que gasta 6,5 litros a los 100 con el litro a 1,55 €):</p>
<div style="overflow-x:auto"><table><tr><th>Trayecto</th><th>Km aprox.</th><th>Al volante</th><th>Con paradas</th><th>Paradas</th><th>Gasolina</th></tr>""" + _tv_tabla() + """</table></div>
<p>Si tu ruta tiene puertos de montaña, travesías o mucho tráfico a la salida de la ciudad, baja la velocidad media a 85-90 km/h en la calculadora: en un trayecto de 400 km eso suma media hora. Para el gasto exacto con peajes y entre varios, usa el <a href="coste-viaje-coche.html">coste de un viaje en coche</a>, y para el precio de hoy en tu ruta, las <a href="gasolineras-baratas.html">gasolineras más baratas</a>.</p>
<h2>La vuelta de Reyes en coche: cuándo salir</h2>
<p>En 2027 el Día de Reyes cae en <b>miércoles 6 de enero</b>, así que la vuelta se reparte entre la tarde del miércoles 6 (quien vuelve al trabajo el jueves) y el fin de semana del 9 y 10 de enero. En los días de retorno, las horas más cargadas suelen ser la tarde del festivo y la del domingo: salir por la mañana temprano o después de cenar ahorra atascos, pero no conduzcas cansado de noche. Antes de salir, mira en la web de la DGT si hay operación especial, el estado de las carreteras y si se esperan nevadas en tu ruta.</p>
<p>Un truco sencillo: calcula arriba tu hora de llegada saliendo a dos horas distintas y compara. Si con una sales y llegas de día, y con la otra conduces las dos últimas horas de noche y con frío, la primera suele compensar aunque llegues algo más tarde. Y si vuelves de una comida de Reyes, recuerda que el alcohol tarda horas en eliminarse: la <a href="calculadora-alcoholemia.html">calculadora de alcoholemia</a> explica por qué la única tasa segura es cero.</p>
""" + o, 1)
    l[4] = list(l[4]) + [
        ("¿Cuánto se tarda de Madrid a Granada en coche?", "Unos 420 km por la A-4 y la A-44: unas 4 h 12 min al volante a 100 km/h de media y unas 4 h 32 min con una parada de 20 minutos. Con tráfico en la salida de Madrid, cuenta 15-30 minutos más."),
        ("¿Cuándo es mejor volver de las vacaciones de Reyes en coche?", "En 2027 Reyes cae en miércoles. Las horas con más tráfico de retorno suelen ser la tarde del 6 de enero y la del domingo 10: salir por la mañana temprano evita los atascos. Consulta antes la web de la DGT por si hay operación especial o nieve.")]
_mt("tiempo-viaje-coche", _tv)
_seo({'tiempo-viaje-coche': ('¿Cuánto se tarda en coche? Tiempo de viaje con paradas', 'Calcula cuánto se tarda en coche con las paradas cada 2 horas o 200 km que pide la DGT, a qué hora llegas y la gasolina. Tabla de tiempos entre ciudades y vuelta de Reyes.')})

# Kilometraje (274 impresiones a 28 días; en enero se busca «kilometraje 2027»): el importe exento sigue en 0,26 €/km (Orden HFP/792/2023,
# BOE-A-2023-16461; sin orden nueva a 29/12/2026). Título, H1 y textos pasan a 2027 y se añade qué cambia (y qué no) al empezar el año.
def _km27(l):
    b = l[3].replace("<h2>A cuánto se paga el kilometraje en 2026</h2>", "<h2>A cuánto se paga el kilometraje en 2027</h2>", 1)
    o = "<h2>Dietas exentas de IRPF</h2>"; assert o in b
    l[3] = b.replace(o, """<h2>¿Cambia el kilometraje en 2027?</h2>
<p>No, de momento. El límite exento de <b>0,26 € por kilómetro</b> lo fija la <a href="https://www.boe.es/diario_boe/txt.php?id=BOE-A-2023-16461" rel="noopener" target="_blank">Orden HFP/792/2023</a> y no tiene fecha de caducidad: sigue valiendo el 1 de enero de 2027 mientras Hacienda no publique otra orden en el BOE (a 29 de diciembre de 2026 no hay ninguna nueva). Lo que sí puede cambiar en enero es lo que te paga tu empresa: muchos convenios colectivos actualizan cada año su precio por kilómetro, a veces por encima de 0,26 € (la parte que pase de ahí tributa en tu nómina).</p>
<table><tr><th>Concepto</th><th>2026</th><th>2027</th></tr>
<tr><td>Kilometraje exento con tu coche</td><td>0,26 €/km</td><td>0,26 €/km (sin cambios publicados)</td></tr>
<tr><td>Peajes y aparcamiento justificados</td><td>Exentos</td><td>Exentos</td></tr>
<tr><td>Dieta en España sin dormir fuera</td><td>26,67 €/día</td><td>26,67 €/día</td></tr>
<tr><td>Dieta en España durmiendo fuera</td><td>53,34 €/día + hotel</td><td>53,34 €/día + hotel</td></tr></table>
<p>Ejemplo para enero: si haces 40 km al día por trabajo con tu coche durante 20 días, son 800 km y <b>208 € exentos</b> en el mes. Si tu convenio paga 0,30 €/km, cobrarás 240 €, de los que 32 € tributan como salario. Para ver si esos 0,26 € cubren lo que te cuesta de verdad cada kilómetro, calcula el <a href="coste-por-km.html">coste por km de tu coche</a>, y para un viaje concreto, el <a href="coste-viaje-coche.html">coste del viaje en coche</a>.</p>
""" + o, 1)
    l[4] = [(q.replace("en 2026", "en 2027"), a) for q, a in l[4]] + [
        ("¿Ha subido el kilometraje en 2027?", "No. El importe exento de IRPF sigue en 0,26 € por kilómetro, el que fijó la Orden HFP/792/2023 en julio de 2023. Solo cambiaría si Hacienda publica una orden nueva en el BOE. Tu convenio sí puede subir lo que te paga la empresa.")]
    l[5] = "¿A cuánto se paga el kilometraje en 2027?"
_mt("kilometraje-dietas", _km27)
_seo({'kilometraje-dietas': ('¿A cuánto se paga el kilometraje en 2027? 0,26 €/km', 'El kilometraje exento sigue en 0,26 € por km en 2027. Calcula lo que te corresponde por tus viajes de trabajo, las dietas exentas y qué parte tributa.')})


# --- Mejoras (01/01/2027, 6:23; foco de Pedro: visitas y AdSense; CocheCuentas es la más atrasada en indexación) ---
# 1) Multa por exceso de velocidad: título 2027 y tabla original «¿a partir de qué velocidad multa el radar?», calculada con el mismo margen
#    de la página (Orden ICT/155/2020: 5/7 km/h hasta 100 km/h y 5 %/7 % por encima, velocidad corregida redondeada a la baja) y la tabla del anexo IV.
import math as _math
def _rc(v, mov):
    m = 7 if mov else 5
    return v - m if v <= 100 else _math.floor(v * (1 - m / 100))
def _rfirst(lim, mov, over):
    v = lim
    while _rc(v, mov) <= lim + over:
        v += 1
    return v
def _radar_tabla():
    r = ""
    for lim in (30, 50, 90, 100, 120):
        ov = (20, 30, 50) if lim <= 50 else (30, 50, 70)
        r += (f"<tr><td>{lim} km/h</td><td>{_rfirst(lim, 0, 0)} km/h</td><td>{_rfirst(lim, 1, 0)} km/h</td>"
              f"<td>{_rfirst(lim, 0, ov[0])} km/h</td><td>{_rfirst(lim, 0, ov[1])} km/h</td><td>{_rfirst(lim, 0, ov[2])} km/h</td></tr>")
    return r
def _multa27(l):
    o = "<h2>Pronto pago y recursos</h2>"; assert o in l[3]
    l[3] = l[3].replace(o, """<h2>¿A partir de qué velocidad multa un radar?</h2>
<p>Velocidad <b>marcada por el radar</b> a partir de la cual llega la multa, una vez descontado el margen legal. Las tres últimas columnas son para un radar fijo o de tramo: desde qué velocidad pasas a perder 2 puntos, 6 puntos o a la multa muy grave de 600 €.</p>
<div style="overflow-x:auto"><table><tr><th>Límite</th><th>Multa con radar fijo</th><th>Multa con radar móvil</th><th>300 € y 2 puntos</th><th>500 € y 6 puntos</th><th>600 € y 6 puntos</th></tr>""" + _radar_tabla() + """</table></div>
<p>Por ejemplo, en una autovía a 120 un radar fijo no multa hasta que marca <b>128 km/h</b> (128 × 0,95 = 121,6, que se queda en 121). Un radar móvil, con un 7 % de margen, a partir de 131 km/h. Ojo: el margen es para el error del aparato, no una tolerancia. La multa se pone con la velocidad corregida, y en los tramos de obras o con límite variable cuenta el límite señalizado en ese momento.</p>
<p>Los radares de tramo miden tu velocidad media entre dos puntos y aplican el mismo margen que los fijos: puedes calcularla con la <a href="radar-de-tramo.html">calculadora de radar de tramo</a>. Si ya te ha llegado la multa, paga con el 50 % de descuento dentro del plazo (mira la fecha límite en el <a href="plazo-pronto-pago-multa.html">plazo para pagar una multa</a>) y revisa cuándo recuperas los puntos con <a href="recuperar-puntos-carnet.html">¿cuándo recupero los puntos del carnet?</a>. La <a href="guia-multa-trafico.html">guía de qué hacer con una multa de tráfico</a> explica cómo recurrir paso a paso.</p>
""" + o, 1)
    l[4] = list(l[4]) + [
        ("¿A partir de qué velocidad multa un radar en autovía a 120?", "Un radar fijo o de tramo multa a partir de 128 km/h marcados (se descuenta un 5 %: 121 km/h corregidos) y un radar móvil a partir de 131 km/h (7 %). Con la velocidad corregida, hasta 150 km/h son 100 € sin puntos."),
        ("¿A partir de qué velocidad multan en una calle de 50?", "Con un radar fijo, a partir de 56 km/h marcados (5 km/h de margen) y con uno móvil, desde 58 km/h (7 km/h). A partir de 76 km/h marcados con radar fijo, la multa sube a 300 € y 2 puntos.")]
_mt("multa-exceso-velocidad", _multa27)
_seo({'multa-exceso-velocidad': ('Multa por exceso de velocidad 2027: calculadora y margen', 'Calcula tu multa por velocidad en 2027 con el margen del radar fijo, de tramo o móvil: euros, puntos y pronto pago. Tabla de a partir de qué velocidad multa cada radar.')})

# 2) Contrato de compraventa (12 vistas; enero es mes de muchas compraventas de usados): cláusulas útiles, vicios ocultos (arts. 1484-1490 del
#    Código Civil: 6 meses desde la entrega) y quién paga el impuesto de circulación del año (titular a 1 de enero).
_ins("contrato-compraventa-coche", "<h2>Después de firmar</h2>", """<h2>Cláusulas que conviene añadir al contrato</h2>
<p>El modelo de arriba recoge lo imprescindible. Estas cláusulas evitan los problemas más habituales entre particulares; puedes escribirlas en el apartado de observaciones:</p>
<ul><li><b>Kilómetros declarados:</b> «El vendedor declara que el vehículo tiene X km y que el cuentakilómetros no ha sido manipulado». Si luego se demuestra que los km eran falsos, tienes una base clara para reclamar. Comprueba antes si son normales para su edad en el <a href="historial-coche-matricula.html">historial por matrícula</a>.</li>
<li><b>Libre de cargas:</b> que el coche no tiene embargos, reserva de dominio de una financiera ni multas pendientes. Pide al vendedor el informe de la DGT o sácalo tú con la matrícula en su sede electrónica antes de pagar.</li>
<li><b>Impuesto de circulación:</b> lo paga entero quien sea titular el 1 de enero. Si compras en enero y el recibo del año llegará al vendedor, pactad por escrito si le devuelves la parte proporcional. Calcula cuánto es en el <a href="impuesto-circulacion.html">impuesto de circulación</a>.</li>
<li><b>Fecha y hora de entrega:</b> desde ese momento, las multas y accidentes son responsabilidad del comprador. Es la prueba del vendedor si el cambio de nombre tarda.</li>
<li><b>Forma de pago:</b> mejor por transferencia, con el número de cuenta en el contrato. Si hay una <a href="contrato-senal-coche.html">señal previa</a>, descuéntala del precio y di que queda incluida.</li></ul>
<h2>¿Y si aparece una avería después de comprarlo?</h2>
<p>Entre particulares no hay garantía comercial como en un concesionario, pero el vendedor responde de los <b>vicios ocultos</b>: defectos graves que ya existían al vender, que no se podían ver con una revisión normal y que hacen el coche impropio para su uso o que, de haberlos conocido, habrías pagado menos (artículos 1484 a 1490 del Código Civil). El plazo para reclamar es de <b>seis meses desde la entrega</b>. Un ruido que se oía en la prueba o el desgaste normal de un coche con años no cuentan como vicio oculto. Si compras a un profesional de la compraventa, tienes además una garantía de al menos un año en vehículos de segunda mano.</p>
""", [("¿El vendedor particular tiene que dar garantía?", "No tiene que dar una garantía comercial, pero sí responde de los vicios ocultos durante seis meses desde la entrega (artículo 1490 del Código Civil): defectos graves anteriores a la venta que no se podían detectar al revisarlo."),
      ("Si compro un coche en enero, ¿quién paga el impuesto de circulación?", "El ayuntamiento lo cobra entero a quien figuraba como titular en la DGT el 1 de enero, normalmente el vendedor. Si queréis repartirlo, ponedlo en el contrato y compensadlo entre vosotros.")])

# 3) Portada: la guía por situaciones pasa a enero (vuelta de Reyes, impuesto de circulación, coches más vendidos de 2026) y «Lo más buscado» de enero.
_old_v = S['home_extra'][S['home_extra'].index('<p><b>Te vas de viaje en Navidad.</b>'):]
_old_v = _old_v[:_old_v.index('</p>') + 4]
S['home_extra'] = S['home_extra'].replace(_old_v, """<p><b>Vuelves de Reyes en coche.</b> Calcula <a href="tiempo-viaje-coche.html">cuánto se tarda</a> con las paradas que recomienda la DGT, busca las <a href="gasolineras-baratas.html">gasolineras más baratas</a> de tu ruta y reparte la <a href="coste-viaje-coche.html">gasolina y los peajes del viaje</a> entre los que vais. Si hay comida de Reyes por medio, la <a href="calculadora-alcoholemia.html">calculadora de alcoholemia</a> te dice cuándo podrías volver a conducir.</p>
<p><b>Empieza 2027.</b> El <a href="impuesto-circulacion.html">impuesto de circulación</a> del año lo paga quien era titular el 1 de enero; si tu coche cumple años, mira <a href="cuando-pasar-itv.html">cuándo le toca la ITV</a>; el <a href="kilometraje-dietas.html">kilometraje exento</a> sigue en 0,26 €/km, y en <a href="matriculaciones.html">coches más vendidos</a> tienes el ranking de 2026 con los datos de la DGT. Si te ha llegado una multa de radar, mira <a href="multa-exceso-velocidad.html">a partir de qué velocidad multa cada radar</a>.</p>""", 1)
assert 'Empieza 2027.' in S['home_extra']
_chm = ('<a href="historial-coche-matricula.html">Consultar matrícula</a><a href="matriculaciones.html">Coches más vendidos 2026</a>'
    '<a href="tiempo-viaje-coche.html">Vuelta de Reyes: tiempo de viaje</a><a href="gasolineras-baratas.html">Gasolineras baratas</a>'
    '<a href="calculadora-alcoholemia.html">Alcoholemia: cuándo conducir</a><a href="multa-exceso-velocidad.html">Multas de radar</a><a href="kilometraje-dietas.html">Kilometraje 2027</a>')
S['home_hero'] = _re.sub(r'(<nav class="hchips" aria-label="Lo más buscado estos días"><span>Lo más buscado:</span>).*?(</nav>)', lambda m: m.group(1) + _chm + m.group(2), S['home_hero'], count=1, flags=_re.S)
assert 'Multas de radar' in S['home_hero']
