import json, datetime
from gen import amz, ext
S['aff'] = {
    "index": amz("agenda 2027", "Agendas 2027") + amz("calendario pared 2027", "Calendarios 2027"),
    "dias-habiles": amz("agenda 2027 semana vista", "Agendas semana vista") + amz("planificador mensual", "Planificadores"),
    "cuantos-dias-faltan": amz("calendario adviento", "Calendarios de adviento") + amz("ideas regalo", "Ideas de regalo"),
    "calcular-edad": amz("ideas regalo cumpleaños", "Ideas de regalo de cumpleaños"),
    "calculadora-vacaciones": amz("maleta cabina", "Maletas de cabina") + amz("organizador maleta", "Organizadores de viaje"),
    "calculadora-horas": amz("reloj fichar", "Relojes de fichaje") + amz("temporizador cocina digital", "Temporizadores"),
}
S['tools'] += [("calculadora-vacaciones", "Calculadora de días de vacaciones", "Cuántos días de vacaciones te corresponden según lo trabajado.", ""),
               ("calculadora-horas", "Calculadora de horas trabajadas", "Horas entre entrada y salida, descansos y total semanal.", ""),
               ("que-dia-de-la-semana", "¿Qué día de la semana fue o será?", "El día de la semana de cualquier fecha.", "")]

P.append(("calculadora-vacaciones", "Calculadora de vacaciones 2026 y 2027: días que me corresponden | CalculadoraDías",
"Calcula los días de vacaciones que te corresponden según lo trabajado (30 naturales o 22 laborables), cuántos te quedan antes del 31 de diciembre y cuánto valen en el finiquito.",
"""<p class="lead">Pon desde cuándo trabajas este año y los días que ya has disfrutado. Verás las vacaciones generadas, las que te quedan y lo que valen si dejas la empresa.</p>
<div class="card"><div class="row"><div><label for="a">Fecha de inicio (alta o 1 de enero)</label><input id="a" type="date" value="2026-01-01"></div>
<div><label for="b">Fecha de fin (31 de diciembre, baja o hoy)</label><input id="b" type="date" value="2026-12-31"></div>
<div><label for="d">Días de vacaciones al año</label><select id="d"><option value="30">30 días naturales</option><option value="22">22 días laborables</option><option value="x">Otro (convenio)</option></select></div>
<div><label for="dx">Días según convenio</label><input id="dx" inputmode="numeric" value="23"></div>
<div><label for="u">Días ya disfrutados</label><input id="u" inputmode="numeric" value="0"></div>
<div><label for="sm">Salario bruto mensual (opcional, para valorar los días)</label><input id="sm" inputmode="decimal" value=""></div></div>
<button onclick="calc()">Calcular vacaciones</button><div class="res" id="r" aria-live="polite"></div></div>
<p class="note">El Estatuto de los Trabajadores fija un mínimo de 30 días naturales al año; tu convenio puede mejorarlo. Si dejas la empresa, los días generados y no disfrutados se pagan en el finiquito.</p>
<h2>Cómo se calculan</h2><p>Las vacaciones se generan de forma proporcional al tiempo trabajado: <b>días trabajados ÷ 365 × días anuales</b>. Si entraste el 1 de julio con 30 días naturales al año, a 31 de diciembre habrás generado unos 15 días (184 ÷ 365 × 30 = 15,1).</p>
<table><tr><th>Alta en 2026</th><th>30 naturales</th><th>22 laborables</th></tr>
<tr><td>1 de enero</td><td>30</td><td>22</td></tr><tr><td>1 de abril</td><td>22,6</td><td>16,6</td></tr><tr><td>1 de julio</td><td>15,1</td><td>11,1</td></tr><tr><td>1 de septiembre</td><td>10</td><td>7,4</td></tr><tr><td>1 de noviembre</td><td>5</td><td>3,7</td></tr></table>
<h2>¿Se pierden las vacaciones que no gastes antes del 31 de diciembre?</h2><p>Por regla general, las vacaciones son del año natural y no se acumulan al siguiente: si tu convenio no dice otra cosa, lo normal es disfrutarlas antes de que acabe el año. Hay excepciones importantes. Si no pudiste cogerlas por una <b>incapacidad temporal</b>, embarazo, parto o lactancia, tienes derecho a disfrutarlas después, aunque haya terminado el año (en caso de baja por enfermedad, hasta 18 meses después del final del año en que se generaron). Y la empresa no puede alegar que se han perdido si no te dio la oportunidad real de disfrutarlas. El calendario de vacaciones debes conocerlo al menos dos meses antes del comienzo del disfrute (artículo 38 del Estatuto).</p>
<p>Para planificar los días que te quedan, mira los <a href="calendario-laboral-2027.html">puentes del calendario laboral 2027</a> y cuenta los <a href="dias-habiles.html">días laborables entre dos fechas</a>. Si te vas de la empresa, calcula tu <a href="calcular-finiquito.html">finiquito</a> completo con las vacaciones y las pagas extra.</p>
<p>¿Vas a tener un bebé? Las vacaciones se pueden disfrutar justo después del <a href="permiso-nacimiento.html">permiso por nacimiento</a> aunque haya terminado el año natural.</p>""",
[("¿Cuántos días de vacaciones me corresponden al año?", "Como mínimo 30 días naturales (equivalen aproximadamente a 22 laborables), salvo que tu convenio establezca más."),
 ("¿Las vacaciones no disfrutadas se pagan?", "Solo cuando termina la relación laboral: se incluyen en el finiquito. Mientras sigues en la empresa no pueden sustituirse por dinero."),
 ("¿Puedo pasar las vacaciones que me quedan al año que viene?", "Solo si lo permite tu convenio o lo acuerdas con la empresa, o si no pudiste disfrutarlas por una baja médica, por embarazo, parto o lactancia. En esos casos se pueden coger después del 31 de diciembre."),
 ("¿Cuántos días de vacaciones me corresponden si entré a mitad de año?", "La parte proporcional: días trabajados ÷ 365 × 30. Entrando el 1 de julio te corresponden unos 15 días naturales hasta el 31 de diciembre.")],
None, DATEJS + """function calc(){const a=pd('a'),b=pd('b');if(!a||!b||b<a){show('r','Revisa las fechas.');return;}const s=document.getElementById('d').value,an=s=='x'?v('dx'):parseFloat(s);const t=diff(a,b)+1,g=t/365*an,p=g-v('u'),sm=v('sm');
const ud=s=='30'?'naturales':s=='22'?'laborables':'de convenio';
let h='Vacaciones generadas:<b class="big">'+nf(g,1)+' días</b>Días trabajados: '+t+' · '+(p>=0?'Pendientes de disfrutar: <b>'+nf(p,1)+'</b>':'Has disfrutado <b>'+nf(-p,1)+' días de más</b>')+' ('+ud+')';
if(sm>0&&p>0){const nat=s=='30'?p:p*30/an;h+='<br>Si dejas la empresa, en el finiquito valen unos <b>'+eur(nat*sm/30)+'</b> brutos ('+nf(nat,1)+' días naturales × '+eur(sm/30)+').';}
const fin=new Date(b.getFullYear(),11,31),rest=diff(today,fin);if(p>0&&rest>=0&&rest<62&&b.getFullYear()==today.getFullYear())h+='<br>Quedan <b>'+rest+' días</b> para el 31 de diciembre: revisa si tu convenio permite pasarlas al año que viene.';
show('r',h);}"""))

P.append(("calculadora-horas", "Calculadora de horas trabajadas: jornada, descansos y horas extra | CalculadoraDías",
"Calcula las horas trabajadas entre la entrada y la salida, restando descansos, con turno partido o de noche: total del día, la semana y el mes, horas extra sobre 40 h y paso a horas decimales.",
"""<p class="lead">Pon tu hora de entrada, de salida y el descanso, y te sumamos las horas del día, la semana y el mes. Si haces jornada partida, añade el segundo tramo.</p>
<div class="card"><div class="row"><div><label for="e">Entrada</label><input id="e" type="time" value="09:00"></div><div><label for="s">Salida</label><input id="s" type="time" value="18:00"></div>
<div><label for="e2">Entrada de tarde (jornada partida, opcional)</label><input id="e2" type="time" value=""></div><div><label for="s2">Salida de tarde (opcional)</label><input id="s2" type="time" value=""></div>
<div><label for="p">Descanso no retribuido (minutos)</label><input id="p" inputmode="numeric" value="60"></div><div><label for="dd">Días trabajados a la semana</label><input id="dd" inputmode="decimal" value="5"></div>
<div><label for="jc">Jornada de tu contrato (horas a la semana)</label><input id="jc" inputmode="decimal" value="40"></div>
<div><label for="ph">Precio por hora (€, opcional)</label><input id="ph" inputmode="decimal" value="0"></div></div>
<button onclick="calc()">Calcular horas</button><div class="res" id="r" aria-live="polite"></div></div>
<p class="note">Si sales después de medianoche (turno de noche) también funciona: se suma el día siguiente. El mes se calcula con 52 semanas ÷ 12 = 4,33 semanas.</p>
<h2>Cómo se calculan las horas trabajadas</h2><p><b>Horas del día = salida − entrada − descanso</b>. Si la salida es anterior a la entrada, el turno termina al día siguiente y se suman 24 horas. Para la semana se multiplica por los días trabajados, y para el mes por 4,33 semanas. Ejemplo: de 9:00 a 18:00 con una hora para comer son 8 horas al día, 40 a la semana y unas 173 al mes.</p>
<h2>Pasar minutos a horas decimales</h2><p>Las nóminas y muchas apps de fichaje usan horas decimales. Divide los minutos entre 60:</p>
<table><tr><th>Minutos</th><th>Horas decimales</th></tr><tr><td>15 min</td><td>0,25 h</td></tr><tr><td>20 min</td><td>0,33 h</td></tr><tr><td>30 min</td><td>0,5 h</td></tr><tr><td>45 min</td><td>0,75 h</td></tr><tr><td>7 h 50 min</td><td>7,83 h</td></tr></table>
<h2>Jornada máxima y horas extra en España</h2><p>Según el Estatuto de los Trabajadores, la jornada ordinaria máxima es de <b>40 horas semanales</b> de trabajo efectivo de promedio en cómputo anual, con un máximo de 9 horas ordinarias al día salvo que el convenio las distribuya de otra forma, y al menos <b>12 horas de descanso</b> entre el final de una jornada y el inicio de la siguiente. Las horas que superan tu jornada son <b>horas extraordinarias</b>: se pagan (en la cuantía que fije el convenio, nunca por debajo de la hora ordinaria) o se compensan con descanso en los cuatro meses siguientes, y no pueden pasar de 80 al año. Si trabajas a tiempo parcial, las horas por encima de tu contrato son horas complementarias, que deben estar pactadas por escrito.</p>
<p>Desde 2019 todas las empresas deben llevar un <b>registro diario de jornada</b> con la hora de inicio y fin de cada trabajador y guardarlo cuatro años: si te salen más horas de las de tu contrato, ese registro es tu prueba.</p>
<p>¿Necesitas contar días en vez de horas? Usa la <a href="dias-entre-fechas.html">calculadora de días entre fechas</a> o la de <a href="dias-habiles.html">días hábiles</a>. Si vas a dejar el trabajo, calcula tu <a href="calcular-finiquito.html">finiquito</a>.</p>""",
[("¿Cómo paso minutos a horas decimales?", "Divide los minutos entre 60: 7 horas y 45 minutos son 7,75 horas; 30 minutos son 0,5 horas."),
 ("¿El descanso del bocadillo cuenta como tiempo trabajado?", "Solo si así lo establece tu convenio o contrato. Por ley, en jornadas continuadas de más de 6 horas hay derecho a una pausa mínima de 15 minutos (30 minutos para menores de 18 años con más de 4 horas y media)."),
 ("¿Cuántas horas al mes son 40 horas semanales?", "Unas 173 horas: 40 × 52 semanas ÷ 12 meses = 173,3 horas al mes. Con 37,5 horas semanales salen unas 162,5 al mes."),
 ("¿Cuántas horas extra puedo hacer al año?", "Como máximo 80 horas extraordinarias al año. No cuentan en ese límite las que se compensan con descanso en los cuatro meses siguientes ni las hechas para prevenir o reparar daños urgentes.")],
None, """function mn(id){const x=document.getElementById(id).value;if(!x)return null;const [h,m]=x.split(':').map(Number);return h*60+m;}
function hm(x){x=Math.round(x);return Math.floor(x/60)+' h '+String(x%60).padStart(2,'0')+' min';}
function tr(a,b){const e=mn(a),s=mn(b);if(e===null||s===null)return 0;let d=s-e;if(d<0)d+=1440;return d;}
function calc(){let d=tr('e','s')+tr('e2','s2')-v('p');d=Math.max(0,d);const w=d*v('dd'),m=w*52/12,ph=v('ph'),jc=v('jc');
let h='Horas al día:<b class="big">'+hm(d)+'</b>('+nf(d/60,2)+' h decimales) · Semana: <b>'+hm(w)+'</b> · Mes: <b>'+nf(m/60,1)+' h</b>';
if(jc>0){const x=w/60-jc;if(x>0.01)h+='<br>Superas tu jornada en <b>'+nf(x,2)+' h a la semana</b> (unas '+nf(x*52/12,1)+' h al mes): son horas extra o complementarias.';else if(x<-0.01)h+='<br>Te quedan '+nf(-x,2)+' h a la semana por debajo de tu jornada de '+nf(jc,1)+' h.';else h+='<br>Coincide con tu jornada de '+nf(jc,1)+' h semanales.';}
if(d>540)h+='<br>Más de 9 horas al día: solo es posible si tu convenio distribuye así la jornada.';
if(ph>0)h+='<br>Ingresos: '+eur(d/60*ph)+'/día · '+eur(w/60*ph)+'/semana · '+eur(m/60*ph)+'/mes';
show('r',h);}
document.querySelectorAll('.card input').forEach(x=>x.addEventListener('input',()=>calc()));"""))

P.append(("que-dia-de-la-semana", "¿Qué día de la semana cae? Cualquier fecha, Navidad y Reyes 2027 | CalculadoraDías",
"Descubre qué día de la semana cae cualquier fecha: Nochebuena 2026 es jueves, Reyes 2027 miércoles. Tu cumpleaños, una boda o el día en que naciste, y cómo cae los próximos años.",
"""<p class="lead">Elige una fecha y verás qué día de la semana fue o será, y cómo cae en los próximos años.</p>
<div class="card"><label for="a">Fecha</label><input id="a" type="date" value="2027-12-25"><button onclick="calc()">Ver día</button><div class="res" id="r"></div></div>
<h2>¿Por qué cada año cambia el día?</h2><p>Un año normal tiene 365 días, es decir, 52 semanas y 1 día. Por eso una misma fecha avanza un día de la semana cada año, y dos cuando hay un 29 de febrero de por medio. Así, si tu cumpleaños es martes este año, el que viene será miércoles.</p>
<h2>Qué día cae cada fiesta de estas Navidades y de 2027</h2>
<table><tr><th>Fecha</th><th>Día de la semana</th></tr>
<tr><td>Nochebuena, 24 de diciembre de 2026</td><td>jueves</td></tr><tr><td>Navidad, 25 de diciembre de 2026</td><td>viernes</td></tr>
<tr><td>Nochevieja, 31 de diciembre de 2026</td><td>jueves</td></tr><tr><td>Año Nuevo, 1 de enero de 2027</td><td>viernes</td></tr>
<tr><td>Reyes, 6 de enero de 2027</td><td>miércoles</td></tr><tr><td>San Valentín, 14 de febrero de 2027</td><td>domingo</td></tr>
<tr><td>Jueves y Viernes Santo de 2027</td><td>25 y 26 de marzo</td></tr><tr><td>Navidad, 25 de diciembre de 2027</td><td>sábado</td></tr></table>
<p>Con Navidad y Año Nuevo en viernes, estas fiestas dejan dos fines de semana largos seguidos. Mira los puentes de todo el año en el <a href="calendario-laboral-2027.html">calendario laboral 2027</a>, cuenta los días con la <a href="cuantos-dias-faltan.html">cuenta atrás para Navidad</a> o calcula <a href="dias-entre-fechas.html">los días entre dos fechas</a>.</p>""",
[("¿Qué día de la semana cae Nochebuena en 2026?", "En jueves. Navidad, el 25 de diciembre de 2026, cae en viernes, y Año Nuevo de 2027 también es viernes."),
 ("¿Qué día de la semana nací?", "Pon tu fecha de nacimiento en la calculadora y te dirá el día exacto."),
 ("¿Qué día cae Navidad el año que viene?", "Elige el 25 de diciembre del año que quieras y lo verás al instante, junto con los años siguientes.")],
None, DATEJS + """function calc(){const a=pd('a');if(!a)return;let h='<table><tr><th>Año</th><th>Día</th></tr>';for(let i=1;i<=5;i++){const d=new Date(a);d.setFullYear(a.getFullYear()+i);h+='<tr><td>'+d.getFullYear()+'</td><td>'+d.toLocaleDateString('es-ES',{weekday:'long'})+'</td></tr>';}
show('r','Es:<b class="big">'+a.toLocaleDateString('es-ES',{weekday:'long'})+'</b>'+fmt(a)+h+'</table>');}calc();"""))

# --- Calendario laboral 2027 (BOE-A-2026-21254, Resolución de 8 de octubre de 2026) ---
CCAA = [("AN","Andalucía"),("AR","Aragón"),("AS","Asturias"),("IB","Illes Balears"),("CN","Canarias"),("CB","Cantabria"),("CL","Castilla-La Mancha"),("CM","Castilla y León"),("CT","Cataluña"),("VC","Comunitat Valenciana"),("EX","Extremadura"),("GA","Galicia"),("MD","Comunidad de Madrid"),("MC","Región de Murcia"),("NC","Navarra"),("PV","País Vasco"),("RI","La Rioja"),("CE","Ceuta"),("ML","Melilla")]
_ALL = "AN AR AS IB CN CB CL CM CT EX GA MD MC NC PV RI VC CE ML"
FEST27 = [("2027-01-01","Año Nuevo",_ALL),("2027-01-06","Epifanía del Señor",_ALL),("2027-03-01","Día de Andalucía","AN"),("2027-03-01","Día de les Illes Balears","IB"),
 ("2027-03-10","Fiesta del Eid Fitr","ML"),("2027-03-19","San José","GA MD MC NC VC"),("2027-03-25","Jueves Santo","AN AR AS IB CN CB CL CM EX GA MD MC NC PV RI CE ML"),
 ("2027-03-26","Viernes Santo",_ALL),("2027-03-29","Lunes de Pascua","IB CT NC PV RI VC"),("2027-04-23","San Jorge / Día de Aragón","AR"),("2027-04-23","Fiesta de Castilla y León","CM"),
 ("2027-05-01","Fiesta del Trabajo",_ALL),("2027-05-17","Día de las Letras Gallegas","GA"),("2027-05-17","Eidul Adha, Fiesta del Sacrificio","CE"),("2027-05-17","Fiesta del Sacrificio, Aid Al Adha","ML"),
 ("2027-05-27","Corpus Christi","CL"),("2027-05-31","Día de Castilla-La Mancha","CL"),("2027-06-09","Día de la Región de Murcia","MC"),("2027-06-09","Día de La Rioja","RI"),("2027-06-24","Día de San Juan","CT"),
 ("2027-07-28","Día de las Instituciones de Cantabria","CB"),("2027-08-05","Nuestra Señora de África","CE"),("2027-08-16","Lunes siguiente a la Asunción de la Virgen","AN AR AS CN CM MD"),
 ("2027-09-08","Día de Asturias","AS"),("2027-09-08","Día de Extremadura","EX"),("2027-09-11","Fiesta Nacional de Cataluña","CT"),("2027-09-15","La Bien Aparecida","CB"),
 ("2027-10-07","Aniversario del primer Gobierno vasco","PV"),("2027-10-09","Día de la Comunitat Valenciana","VC"),("2027-10-11","Sustitución del 15 de agosto","EX"),
 ("2027-10-12","Fiesta Nacional de España",_ALL),("2027-11-01","Todos los Santos",_ALL),("2027-12-06","Día de la Constitución Española",_ALL),("2027-12-08","Inmaculada Concepción",_ALL),("2027-12-25","Natividad del Señor",_ALL)]
ISLAS = [("","Selecciona tu isla"),("2027-09-24|El Hierro","El Hierro"),("2027-09-17|Fuerteventura","Fuerteventura"),("2027-09-08|Gran Canaria","Gran Canaria"),("2027-10-04|La Gomera","La Gomera"),("2027-08-05|La Palma","La Palma"),("2027-09-15|Lanzarote y La Graciosa","Lanzarote y La Graciosa"),("2027-02-02|Tenerife","Tenerife")]
_fj = json.dumps([[d, n, c.split()] for d, n, c in FEST27], ensure_ascii=False)
S['tools'].insert(0, ("calendario-laboral-2027", "Calendario laboral 2027", "Festivos de tu comunidad, puentes y días laborables de 2027, según el BOE.", "Calendario 2027"))
S['aff']["calendario-laboral-2027"] = amz("calendario pared 2027", "Calendarios 2027") + amz("agenda 2027", "Agendas 2027")
_opts = "".join(f'<option value="{c}"{" selected" if c=="MD" else ""}>{n}</option>' for c, n in CCAA)
_isl = "".join(f'<option value="{v}">{n}</option>' for v, n in ISLAS)
P.append(("calendario-laboral-2027", "Calendario laboral 2027: festivos por comunidad y puentes | CalculadoraDías",
"Calendario laboral 2027 oficial: festivos nacionales y de tu comunidad autónoma, puentes, días laborables por mes y opción de añadir tus festivos locales. Según el BOE.",
"""<p class="lead">Elige tu comunidad y te mostramos todos los festivos de 2027, los puentes y los días laborables de cada mes, según la relación oficial publicada en el BOE.</p>
<div class="card"><label for="cc">Comunidad autónoma</label><select id="cc" onchange="pinta()">""" + _opts + """</select>
<div id="isw" style="display:none"><label for="is">Isla (Canarias tiene una fiesta insular)</label><select id="is" onchange="pinta()">""" + _isl + """</select></div>
<label for="lo">Tus 2 festivos locales (opcional, dd/mm)</label><input id="lo" placeholder="15/05, 09/11" oninput="pinta()">
<div id="r2" style="margin-top:16px"></div></div>
<h2>Festivos comunes a toda España en 2027</h2><p>Nueve fiestas son iguales en todo el país: 1 de enero (Año Nuevo), 6 de enero (Epifanía), 26 de marzo (Viernes Santo), 1 de mayo (Fiesta del Trabajo), 12 de octubre (Fiesta Nacional), 1 de noviembre (Todos los Santos), 6 de diciembre (Constitución), 8 de diciembre (Inmaculada) y 25 de diciembre (Navidad). En 2027 el 15 de agosto cae en domingo, así que varias comunidades lo pasan al lunes 16 y otras lo sustituyen por otra fiesta.</p>
<h2>Festivos locales</h2><p>Además de estos, cada municipio tiene dos fiestas locales, que publica el boletín oficial de cada comunidad o provincia. Añádelas arriba para ver tu calendario completo y tus días laborables exactos.</p>
<p>¿Quieres saber qué días pedir de vacaciones para encadenar más descanso? Usa el <a href="puentes-2027.html">planificador de puentes 2027</a>.</p>
<p class="note">Fuente: Resolución de 8 de octubre de 2026, de la Dirección General de Trabajo, por la que se publica relación de fiestas laborales para el año 2027 (BOE núm. 254, de 13 de octubre de 2026, BOE-A-2026-21254). En el Valle de Arán, el 29 de marzo se sustituye por el 17 de junio (Fiesta de Arán).</p>""",
[("¿Cuántos festivos hay en 2027?", "Doce festivos de ámbito nacional y autonómico en cada comunidad (once en Canarias más la fiesta de cada isla), a los que se suman dos fiestas locales de cada municipio: catorce en total."),
 ("¿Qué festivos son iguales en toda España en 2027?", "Año Nuevo, Epifanía, Viernes Santo, Fiesta del Trabajo, Fiesta Nacional de España, Todos los Santos, Día de la Constitución, Inmaculada Concepción y Navidad."),
 ("¿Qué pasa con el 15 de agosto de 2027?", "Cae en domingo. Andalucía, Aragón, Asturias, Canarias, Castilla y León y Madrid lo trasladan al lunes 16 de agosto; Extremadura lo sustituye por el 11 de octubre."),
 ("¿Dónde consulto mis festivos locales?", "En el boletín oficial de tu comunidad o provincia, o en la web de tu ayuntamiento. Cuando los tengas, añádelos en el campo de festivos locales.")],
"Calendario laboral 2027",
"""const F=""" + _fj + """;
const MES=['Enero','Febrero','Marzo','Abril','Mayo','Junio','Julio','Agosto','Septiembre','Octubre','Noviembre','Diciembre'],DS=['L','M','X','J','V','S','D'];
const iso=(m,d)=>'2027-'+String(m+1).padStart(2,'0')+'-'+String(d).padStart(2,'0');
function pinta(){const cc=document.getElementById('cc').value;document.getElementById('isw').style.display=cc=='CN'?'block':'none';
const fs={};F.forEach(f=>{if(f[2].includes(cc))fs[f[0]]=f[1];});
if(cc=='CN'){const v=document.getElementById('is').value;if(v){const p=v.split('|');fs[p[0]]='Fiesta insular de '+p[1];}}
const loc=[];document.getElementById('lo').value.split(/[,;\\s]+/).forEach(x=>{const m=x.match(/^(\\d{1,2})[\\/.-](\\d{1,2})$/);if(m){const k=iso(+m[2]-1,+m[1]);if(!fs[k]){fs[k]='Festivo local';loc.push(k);}}});
const ks=Object.keys(fs).sort();const dow=k=>(new Date(k+'T12:00').getDay()+6)%7;
const lab=[];let tot=0;for(let m=0;m<12;m++){let n=0;const dim=new Date(2027,m+1,0).getDate();for(let d=1;d<=dim;d++){const w=(new Date(2027,m,d).getDay()+6)%7;if(w<5&&!fs[iso(m,d)])n++;}lab.push(n);tot+=n;}
const adj=k=>{const dt=new Date(k+'T12:00');dt.setDate(dt.getDate()+(dow(k)==1?-1:1));return dt;};const k2=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
const pu=ks.filter(k=>(dow(k)==1||dow(k)==3)&&!fs[k2(adj(k))]).map(k=>{const dt=new Date(k+'T12:00');const o=adj(k);return fmt(dt)+': coge libre el '+o.toLocaleDateString('es-ES',{weekday:'long',day:'numeric',month:'long'})+' y tienes 4 días';});
const lg=ks.filter(k=>dow(k)==0||dow(k)==4).map(k=>fmt(new Date(k+'T12:00'))+': fin de semana largo de 3 días');
let h='<b class="big" style="font-size:1.4rem">'+ks.filter(k=>dow(k)<5).length+' festivos entre semana · '+tot+' días laborables</b>';
h+='<table><tr><th>Fecha</th><th>Fiesta</th></tr>'+ks.map(k=>'<tr><td>'+new Date(k+'T12:00').toLocaleDateString('es-ES',{weekday:'short',day:'numeric',month:'short'})+'</td><td>'+fs[k]+(dow(k)>4?' <span class="note">(cae en fin de semana)</span>':'')+'</td></tr>').join('')+'</table>';
if(pu.length||lg.length)h+='<h3>Puentes y fines de semana largos</h3><ul>'+pu.concat(lg).map(x=>'<li>'+x+'</li>').join('')+'</ul>';
const cel=i=>'<td style="text-align:center"><b>'+MES[i].slice(0,3)+'</b><br>'+lab[i]+'</td>';h+='<h3>Días laborables por mes</h3><table><tr>'+[0,1,2,3,4,5].map(cel).join('')+'</tr><tr>'+[6,7,8,9,10,11].map(cel).join('')+'</tr></table>';
h+='<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px;margin-top:16px">';
for(let m=0;m<12;m++){const off=(new Date(2027,m,1).getDay()+6)%7,dim=new Date(2027,m+1,0).getDate();h+='<div><b>'+MES[m]+'</b><div style="display:grid;grid-template-columns:repeat(7,1fr);gap:2px;font-size:.75rem;text-align:center">'+DS.map(x=>'<span class="note">'+x+'</span>').join('')+'<span></span>'.repeat(off);
for(let d=1;d<=dim;d++){const k=iso(m,d),w=(off+d-1)%7,f=fs[k];h+='<span title="'+(f||'')+'" style="padding:3px 0;border-radius:4px;'+(f?'background:#b42318;color:#fff;font-weight:700':w>4?'color:#9aa0b0':'')+'">'+d+'</span>';}h+='</div></div>';}
h+='</div><p style="margin-top:14px"><a class="afl" href="dias-habiles.html?f='+encodeURIComponent(ks.map(k=>k.slice(8)+'/'+k.slice(5,7)+'/2027').join(','))+'">Calcular días hábiles con estos festivos →</a></p>';
document.getElementById('r2').innerHTML=h;}
function fmt(d){return d.toLocaleDateString('es-ES',{weekday:'long',day:'numeric',month:'long'});}
pinta();"""))

# --- Calculadora de jubilación ---
S['tools'].insert(3, ("calculadora-jubilacion", "¿Cuándo me jubilo?", "Fecha exacta de tu jubilación ordinaria y anticipada según tu edad y lo cotizado.", ""))
S['aff']["calculadora-jubilacion"] = amz("libro planificar jubilacion", "Libros para planificar la jubilación") + amz("agenda 2027", "Agendas 2027")
P.append(("calculadora-jubilacion", "Calculadora de jubilación: ¿cuándo me jubilo? Fecha exacta 2027 | CalculadoraDías",
"Calcula el día exacto en que podrás jubilarte según tu fecha de nacimiento y los años cotizados: 65 o 67 años con las reglas de 2027, jubilación anticipada y cuenta atrás.",
"""<p class="lead">Pon tu fecha de nacimiento y lo que llevas cotizado y te mostramos el día en que podrás jubilarte, a qué edad y cuánto te falta.</p>
<div class="card"><label for="a">Fecha de nacimiento</label><input id="a" type="date" value="1962-05-15">
<div class="row"><div><label for="cy">Años cotizados hasta hoy</label><input id="cy" inputmode="numeric" value="36"></div>
<div><label for="cm">Meses adicionales</label><input id="cm" inputmode="numeric" value="0"></div></div>
<label for="s">¿Seguirás cotizando hasta jubilarte?</label><select id="s"><option value="1">Sí, sigo trabajando o cobrando paro contributivo</option><option value="0">No, ya no cotizo</option></select>
<button onclick="calc()">Calcular mi jubilación</button><div class="res" id="r"></div></div>
<p class="note">Los años cotizados los ves en tu <a href="https://portal.seg-social.gob.es/wps/portal/importass/importass/tramites/informeVidaLaboral" rel="noopener" target="_blank">informe de vida laboral</a> (sección «Total de días cotizados»: divide entre 365). Cálculo orientativo con las reglas generales de la Ley General de la Seguridad Social; no incluye jubilaciones especiales (profesiones con coeficientes reductores, discapacidad) ni la jubilación activa o demorada.</p>
<h2>Cómo se calcula la edad de jubilación</h2><p>Desde 2013 la edad ordinaria sube poco a poco hasta los 67 años, salvo para quien ha cotizado mucho. En <b>2027 termina la transición</b>: podrás jubilarte a los <b>65 años si acumulas 38 años y 6 meses cotizados</b>; si no, a los <b>67</b>. Lo que cuenta es la regla del año en que te jubilas y lo cotizado en ese momento, así que alguien que cumple los 65 sin llegar a 38,5 años puede jubilarse antes de los 67 justo el día en que complete ese periodo.</p>
<table><tr><th>Año</th><th>Edad con menos cotizado</th><th>A los 65 si tienes</th></tr>
<tr><td>2024</td><td>66 años y 6 meses</td><td>38 años</td></tr><tr><td>2025</td><td>66 años y 8 meses</td><td>38 años y 3 meses</td></tr>
<tr><td>2026</td><td>66 años y 10 meses</td><td>38 años y 3 meses</td></tr><tr><td>2027 y siguientes</td><td>67 años</td><td>38 años y 6 meses</td></tr></table>
<h2>Jubilación anticipada</h2><p>La <b>voluntaria</b> permite adelantar hasta 2 años la edad que te corresponda si tienes al menos 35 años cotizados; la <b>involuntaria</b> (por despido o cierre), hasta 4 años con 33 cotizados. En ambos casos la pensión se reduce con un coeficiente por cada mes de adelanto, por lo que conviene pedir antes una simulación en <a href="https://portal.seg-social.gob.es/" rel="noopener" target="_blank">Tu Seguridad Social</a>.</p>
<p><b>Ejemplo:</b> una persona nacida el 15 de mayo de 1962 con 36 años cotizados en noviembre de 2026 cumple 65 en mayo de 2027, pero entonces solo tendrá unos 36 años y medio. Aunque siga cotizando, no llegará a 38 años y 6 meses hasta después de cumplir los 67, así que su jubilación ordinaria es el 15 de mayo de 2029. Como tendrá más de 35 años cotizados, podría adelantarla de forma voluntaria hasta el 15 de mayo de 2027, con la pensión reducida.</p>""",
[("¿Con cuántos años me puedo jubilar en 2027?", "A los 65 años si tienes 38 años y 6 meses cotizados o más; con menos, a los 67. Es la regla definitiva que se aplica desde 2027."),
 ("¿Cuántos años hay que cotizar para jubilarse a los 65?", "En 2026, 38 años y 3 meses; a partir de 2027, 38 años y 6 meses. Para cobrar pensión hacen falta al menos 15 años cotizados, 2 de ellos dentro de los últimos 15."),
 ("¿Cuándo puedo pedir la jubilación anticipada?", "La voluntaria, hasta 2 años antes de tu edad ordinaria si tienes 35 años cotizados; la involuntaria, hasta 4 años antes con 33 años cotizados. La pensión se reduce por cada mes de adelanto."),
 ("¿Dónde veo cuántos años he cotizado?", "En el informe de vida laboral de la Seguridad Social, que puedes descargar gratis en su web o app con certificado, Cl@ve o SMS.")],
"Calculadora de jubilación: ¿cuándo me jubilo?",
DATEJS + """const RQ={2013:[781,423],2014:[782,426],2015:[783,429],2016:[784,432],2017:[785,435],2018:[786,438],2019:[788,441],2020:[790,444],2021:[792,447],2022:[794,450],2023:[796,453],2024:[798,456],2025:[800,459],2026:[802,459]};
const rq=y=>y<2013?[780,0]:(RQ[y]||[804,462]);
const am=(d,n)=>{const y=d.getFullYear(),m=d.getMonth()+n,t=new Date(y,m,1),dim=new Date(t.getFullYear(),t.getMonth()+1,0).getDate();return new Date(t.getFullYear(),t.getMonth(),Math.min(d.getDate(),dim));};
const mb=(a,b)=>{let m=(b.getFullYear()-a.getFullYear())*12+b.getMonth()-a.getMonth();if(b.getDate()<a.getDate())m--;return m;};
const ym=m=>{const y=Math.floor(m/12),r=m%12;return (y?y+(y>1?' años':' año'):'')+(y&&r?' y ':'')+(r?r+(r>1?' meses':' mes'):'')||'0 meses';};
function calc(){const b=pd('a');if(!b)return;const hoy=new Date();hoy.setHours(0,0,0,0);const c0=Math.round(v('cy'))*12+Math.round(v('cm')),sg=document.getElementById('s').value=='1';
const cot=D=>D>hoy&&sg?c0+mb(hoy,D):c0;let n=780,D;for(;n<=804;n++){D=am(b,n);const r=rq(D.getFullYear());if(n>=r[0]||cot(D)>=r[1])break;}
const r0=rq(D.getFullYear());if(sg&&n>780&&n<r0[0]){const E=am(hoy,r0[1]-c0);if(E<D&&E>am(b,n-1))D=E;}
const ord=mb(b,D),cD=cot(D);let h='Podrás jubilarte el:<b class="big">'+fmt(D)+'</b>Con <b>'+ym(ord)+'</b> de edad y unos <b>'+ym(cD)+'</b> cotizados.';
const f=diff(hoy,D);if(f>0){const mm=mb(hoy,D),r2=am(hoy,mm),dd=diff(r2,D);h+='<br>Te faltan <b>'+ym(mm)+(dd?' y '+dd+' días':'')+'</b> ('+f.toLocaleString('es-ES')+' días).';}else h+='<br>Ya has alcanzado tu edad de jubilación ordinaria.';
if(cD<180)h+='<br><b>Ojo:</b> para cobrar pensión contributiva necesitas al menos 15 años cotizados.';
const F=am(b,780),ex=cot(F)>=rq(F.getFullYear())[1]?780:r0[0],A=am(b,ex-24),cA=cot(A);
if(A<D&&A>hoy)h+='<br><br>Jubilación anticipada voluntaria: '+(cA>=420?'desde el <b>'+fmt(A)+'</b> (a los '+ym(ex-24)+'), con la pensión reducida.':'necesitas 35 años cotizados en ese momento y tendrías unos '+ym(cA)+'.');
show('r',h);}"""))

# --- Calculadora de embarazo: semanas y fecha probable de parto ---
S['tools'].insert(4, ("calculadora-embarazo", "Semanas de embarazo y fecha de parto", "En qué semana estás, fecha probable de parto y calendario de pruebas.", ""))
S['aff']["calculadora-embarazo"] = amz("diario embarazo", "Diarios y agendas de embarazo") + amz("almohada embarazo", "Almohadas de embarazo")
P.append(("calculadora-embarazo", "Calculadora de embarazo: semanas y fecha probable de parto | CalculadoraDías",
"¿De cuántas semanas estás? Calcula la fecha probable de parto, el trimestre, los meses y el calendario de ecografías y pruebas a partir de tu última regla o de la ecografía.",
"""<p class="lead">Pon el primer día de tu última regla (o la fecha de la ecografía) y calculamos de cuántas semanas estás, la fecha probable de parto y cuándo tocan las pruebas.</p>
<div class="card"><label for="m">Calcular a partir de</label><select id="m" onchange="modo();calc()"><option value="f">Primer día de la última regla</option><option value="c">Fecha de concepción</option><option value="e">Una ecografía (semanas y días que te dieron)</option></select>
<div class="row"><div><label for="a" id="al">Primer día de la última regla</label><input id="a" type="date"></div>
<div id="bc"><label for="cl">Duración de tu ciclo (días)</label><input id="cl" inputmode="numeric" value="28"></div>
<div id="be1" style="display:none"><label for="es">Semanas en esa ecografía</label><input id="es" inputmode="numeric" value="12"></div>
<div id="be2" style="display:none"><label for="ed">Días adicionales</label><input id="ed" inputmode="numeric" value="3"></div></div>
<button onclick="calc()">Calcular</button><div class="res" id="r"></div></div>
<p class="note">Cálculo de fechas orientativo: la fecha que manda es la que te dé tu matrona o tu ginecólogo, normalmente corregida con la ecografía del primer trimestre. Solo un 4-5 % de los bebés nace justo el día de la fecha probable de parto.</p>
<h2>Cómo se calcula la fecha probable de parto</h2><p>Se usa la <b>regla de Naegele</b>: fecha de la última regla + <b>280 días</b> (40 semanas). Supone un ciclo de 28 días con ovulación el día 14, así que si tus ciclos son más largos o más cortos se suma o resta la diferencia. Si conoces la fecha de concepción (o de transferencia en una FIV), se cuentan <b>266 días</b> desde ese día; en FIV con embrión de 5 días, 261 días desde la transferencia. Las semanas de embarazo se cuentan siempre desde la última regla, por eso en la semana 2 aún no hay embarazo.</p>
<table><tr><th>Etapa</th><th>Semanas</th></tr><tr><td>Primer trimestre</td><td>1 a 13+6</td></tr><tr><td>Segundo trimestre</td><td>14 a 27+6</td></tr><tr><td>Tercer trimestre</td><td>28 al parto</td></tr><tr><td>Parto a término</td><td>37+0 a 41+6</td></tr></table>
<p><b>Ejemplo:</b> si tu última regla empezó el 1 de marzo de 2027 y tus ciclos son de 28 días, la fecha probable de parto es el 6 de diciembre de 2027. Con ciclos de 32 días, se retrasa 4 días, al 10 de diciembre. El 1 de junio estarías de 13 semanas y 1 día, acabando el primer trimestre.</p>
<h2>Calendario orientativo de pruebas</h2><p>Las fechas exactas dependen de tu comunidad y tu centro de salud, pero en la sanidad pública española el seguimiento suele incluir: analítica y cribado combinado del primer trimestre con ecografía entre las <b>semanas 11 y 14</b>, la ecografía morfológica hacia la <b>semana 20</b>, el test de O'Sullivan (glucosa) entre las <b>semanas 24 y 28</b>, la ecografía del tercer trimestre hacia la <b>semana 32-34</b> y el cultivo del estreptococo entre las <b>semanas 35 y 37</b>. La calculadora te da las fechas que corresponden a tu caso.</p>
<p>Con la fecha probable de parto, calcula también las fechas de tu <a href="permiso-nacimiento.html">permiso por nacimiento</a> (20 semanas por progenitor para los nacidos desde el 26 de noviembre de 2026).</p>
<p>¿Quieres saber cuántos días faltan exactamente o qué día de la semana caerá? Usa la <a href="cuantos-dias-faltan.html">cuenta atrás</a> o el <a href="que-dia-de-la-semana.html">día de la semana de cualquier fecha</a>.</p>""",
[("¿Cómo sé de cuántas semanas estoy?", "Cuenta los días desde el primer día de tu última regla y divide entre 7: el cociente son las semanas y el resto, los días. Por ejemplo, 93 días son 13 semanas y 2 días (se escribe 13+2)."),
 ("¿Cuántas semanas dura un embarazo?", "Unas 40 semanas (280 días) contando desde la última regla, que equivalen a unas 38 semanas desde la concepción. Se considera a término entre la semana 37 y la 41+6."),
 ("¿Cuántos meses de embarazo son 20 semanas?", "Unos 4 meses y medio. Como los meses no tienen 4 semanas exactas, 40 semanas son algo más de 9 meses naturales contados desde la última regla."),
 ("¿Es fiable la fecha probable de parto?", "Es una estimación: la mayoría de partos ocurre en las dos semanas anteriores o posteriores a esa fecha. La ecografía del primer trimestre es la forma más precisa de fecharla.")],
"Calculadora de semanas de embarazo y fecha probable de parto",
DATEJS + """const ad=(d,n)=>{const x=new Date(d);x.setDate(x.getDate()+n);return x;};
const sd=n=>Math.floor(n/7)+' semanas'+(n%7?' y '+(n%7)+(n%7>1?' días':' día'):'');
function modo(){const m=document.getElementById('m').value;document.getElementById('al').textContent=m=='f'?'Primer día de la última regla':m=='c'?'Fecha de concepción':'Fecha de la ecografía';
document.getElementById('bc').style.display=m=='f'?'':'none';document.getElementById('be1').style.display=m=='e'?'':'none';document.getElementById('be2').style.display=m=='e'?'':'none';}
(function(){const e=document.getElementById('a');if(!e.value)e.value=iso(ad(new Date(),-93));})();
function calc(){const m=document.getElementById('m').value,a=pd('a');if(!a)return;let f;
if(m=='f'){const c=Math.min(45,Math.max(20,v('cl')||28));f=ad(a,c-28);}else if(m=='c')f=ad(a,-14);else f=ad(a,-(Math.round(v('es'))*7+Math.round(v('ed'))));
const fpp=ad(f,280),h=new Date();h.setHours(0,0,0,0);const g=diff(f,h),q=diff(h,fpp);
let r='Fecha probable de parto:<b class="big">'+fmt(fpp)+'</b>';
if(g<0)r+='La fecha de la regla es posterior a hoy: revisa el dato.';
else if(g<=300){const w=Math.floor(g/7),t=w<14?'primer':w<28?'segundo':'tercer';r+='Hoy estás de <b>'+sd(g)+'</b> ('+w+'+'+(g%7)+'), en el <b>'+t+' trimestre</b>, unos '+nf(g/30.44,1)+' meses.';
r+=q>0?' Faltan <b>'+q+' días</b> para la fecha probable.':' Ya has superado la fecha probable de parto en '+(-q)+' días.';
r+='<br>A término desde el <b>'+ad(f,259).toLocaleDateString('es-ES')+'</b> (semana 37).';}
const T=[['Ecografía y cribado del 1.er trimestre',77,97],['Ecografía morfológica',133,146],["Test de O'Sullivan",168,195],['Ecografía del 3.er trimestre',224,237],['Cultivo de estreptococo',245,258]];
r+='<table><tr><th>Prueba orientativa</th><th>Entre</th></tr>'+T.map(x=>'<tr><td>'+x[0]+'</td><td>'+ad(f,x[1]).toLocaleDateString('es-ES',{day:'numeric',month:'short'})+' y '+ad(f,x[2]).toLocaleDateString('es-ES',{day:'numeric',month:'short',year:'numeric'})+'</td></tr>').join('')+'</table>';
show('r',r);}"""))

# --- Lotería de Navidad y del Niño: premio neto tras Hacienda (gravamen especial: 20 % sobre lo que pasa de 40.000 € por décimo) ---
S['tools'].insert(1, ("premio-loteria-navidad", "Premio de la Lotería de Navidad y del Niño", "Cuánto te queda tras Hacienda, hasta cuándo puedes cobrar y dónde.", "Lotería"))
S['aff']["premio-loteria-navidad"] = amz("cartera porta decimos loteria", "Fundas para guardar décimos") + amz("agenda 2027", "Agendas 2027")
P.append(("premio-loteria-navidad", "Calculadora Lotería de Navidad 2026: premio neto tras Hacienda | CalculadoraDías",
"Calcula el premio neto de tu décimo o participación de la Lotería de Navidad (22 de diciembre) o del Niño: retención del 20 % a partir de 40.000 €, fecha límite para cobrar y dónde hacerlo.",
"""<p class="lead">Elige el sorteo, el premio y lo que juegas de ese número (un décimo son 20 €). Sabrás cuánto se queda Hacienda, lo que cobras limpio y hasta qué día puedes cobrarlo.</p>
<div class="card"><label for="so">Sorteo</label><select id="so" onchange="lista()"><option value="n">Lotería de Navidad · martes 22 de diciembre de 2026</option><option value="k">Lotería del Niño · miércoles 6 de enero de 2027</option></select>
<label for="pz">Premio</label><select id="pz" onchange="calc()"></select>
<div class="row"><div><label for="ju">Lo que juegas de ese número (€)</label><input id="ju" inputmode="decimal" value="20"></div>
<div><label for="ot">Premio por décimo si eliges «Otro importe» (€)</label><input id="ot" inputmode="decimal" value="1000"></div></div>
<p class="note">Un décimo entero = 20 €. Una participación de 5 € es la cuarta parte de un décimo; dos décimos del mismo número = 40 €.</p>
<button onclick="calc()">Calcular premio neto</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>Cómo tributa el premio</h2><p>Los premios de Loterías y Apuestas del Estado pagan un <b>gravamen especial del 20 %</b>, pero solo sobre la parte del premio que supera los <b>40.000 € por décimo</b>. Si juegas una fracción, la parte exenta se reduce en la misma proporción: con una participación de 5 € (un cuarto de décimo) tienes exentos 10.000 €. La retención se aplica al cobrar y es definitiva: no tienes que volver a pagar por el premio en la declaración de la renta.</p>
<p><b>Fórmula:</b> premio bruto = premio por décimo × (lo jugado ÷ 20). Impuesto = 20 % × (premio bruto − 40.000 × lo jugado ÷ 20), si sale positivo.</p>
<table><tr><th>Premio (por décimo)</th><th>Bruto</th><th>Hacienda</th><th>Te queda</th></tr>
<tr><td>Primer premio («el Gordo»)</td><td>400.000 €</td><td>72.000 €</td><td><b>328.000 €</b></td></tr>
<tr><td>Segundo premio</td><td>125.000 €</td><td>17.000 €</td><td><b>108.000 €</b></td></tr>
<tr><td>Tercer premio</td><td>50.000 €</td><td>2.000 €</td><td><b>48.000 €</b></td></tr>
<tr><td>Cuarto premio (hay 2)</td><td>20.000 €</td><td>0 €</td><td><b>20.000 €</b></td></tr>
<tr><td>Quinto premio (hay 8)</td><td>6.000 €</td><td>0 €</td><td><b>6.000 €</b></td></tr>
<tr><td>Aproximaciones al 1.º / 2.º / 3.º</td><td>2.000 / 1.250 / 960 €</td><td>0 €</td><td>íntegro</td></tr>
<tr><td>Pedrea, centenas y dos últimas cifras</td><td>100 €</td><td>0 €</td><td>100 €</td></tr>
<tr><td>Reintegro (última cifra del Gordo)</td><td>20 €</td><td>0 €</td><td>20 €</td></tr></table>
<p><b>Ejemplo:</b> compartes un décimo del Gordo a medias con tu pareja (10 € cada uno). A cada uno le corresponden 200.000 €, con 20.000 € exentos: Hacienda retiene el 20 % de 180.000 €, es decir 36.000 €, y cada uno cobra <b>164.000 €</b>.</p>
<h2>Plazos y dónde cobrar</h2><p>Hay <b>tres meses</b> para cobrar desde el día siguiente al sorteo: los premios de Navidad 2026 se pueden cobrar hasta el <b>22 de marzo de 2027</b> y los del Niño, hasta el <b>6 de abril de 2027</b>. Después, el dinero pasa al Estado. Los premios de menos de 2.000 € por décimo se cobran en cualquier administración de lotería; los mayores, en las entidades bancarias colaboradoras de Loterías y Apuestas del Estado. Firma el décimo por detrás y hazle una foto en cuanto sepas que tiene premio. Comprueba siempre los números con la lista oficial en la web de <a href="https://www.loteriasyapuestas.es/" rel="noopener" target="_blank">Loterías y Apuestas del Estado</a>.</p>
<p>¿Cuánto queda para el sorteo? Míralo en la <a href="cuantos-dias-faltan.html">cuenta atrás para la Lotería y Navidad</a>, y organiza los días libres de 2027 con el <a href="calendario-laboral-2027.html">calendario laboral y los puentes</a>.</p>""",
[("¿Cuánto se queda Hacienda del Gordo de Navidad?", "De un décimo de 20 € premiado con el Gordo (400.000 €) los primeros 40.000 € están exentos y el resto paga el 20 %: Hacienda retiene 72.000 € y cobras 328.000 €."),
 ("¿Los premios de menos de 40.000 € pagan impuestos?", "No. Un premio de hasta 40.000 € por décimo está exento y se cobra íntegro. Ojo: si juegas una participación, el mínimo exento se reduce en proporción a lo que juegas."),
 ("¿Hasta cuándo se puede cobrar la Lotería de Navidad 2026?", "Tienes tres meses desde el día siguiente al sorteo del 22 de diciembre de 2026, es decir, hasta el 22 de marzo de 2027. Los premios del Niño (6 de enero de 2027) caducan el 6 de abril de 2027."),
 ("¿Tengo que declarar el premio en la renta?", "No. La retención del 20 % que se practica al cobrar es el gravamen especial definitivo y el premio no se suma al resto de ingresos del IRPF.")],
"Calculadora del premio de la Lotería de Navidad y del Niño",
"""const PZ={n:[['Primer premio (el Gordo)',400000],['Segundo premio',125000],['Tercer premio',50000],['Cuarto premio',20000],['Quinto premio',6000],['Aproximación al primer premio',2000],['Aproximación al segundo premio',1250],['Aproximación al tercer premio',960],['Pedrea, centena o dos últimas cifras',100],['Reintegro',20],['Otro importe',0]],
k:[['Primer premio',200000],['Segundo premio',75000],['Tercer premio',25000],['Aproximación al primer premio',1200],['Aproximación al segundo premio',610],['Terminación de 4 cifras',350],['Terminación de 3 cifras',100],['Terminación de 2 cifras',40],['Reintegro',20],['Otro importe',0]]};
const SD={n:[new Date(2026,11,22),new Date(2027,2,22),'22 de marzo de 2027'],k:[new Date(2027,0,6),new Date(2027,3,6),'6 de abril de 2027']};
function lista(){const s=document.getElementById('so').value;document.getElementById('pz').innerHTML=PZ[s].map((x,i)=>'<option value="'+i+'">'+x[0]+(x[1]?' · '+x[1].toLocaleString('es-ES')+' € el décimo':'')+'</option>').join('');calc();}
function calc(){const s=document.getElementById('so').value,p=PZ[s][+document.getElementById('pz').value||0],pd=p[1]||v('ot'),j=v('ju'),f=j/20;
if(j<=0||pd<=0){show('r','Escribe lo que juegas y el importe del premio.');return;}
const br=pd*f,ex=40000*f,tx=Math.max(0,br-ex)*0.2,ne=br-tx,hoy=new Date();hoy.setHours(0,0,0,0);
const ds=Math.round((SD[s][0]-hoy)/864e5),ok=Math.round((SD[s][1]-hoy)/864e5);
let h='Cobras limpio:<b class="big">'+eur(ne)+'</b>Premio bruto: <b>'+eur(br)+'</b> ('+nf(f,2)+(f==1?' décimo':' décimos')+' × '+eur(pd)+')<br>';
h+=tx>0?'Exento: '+eur(ex)+' · Retención del 20 % sobre '+eur(br-ex)+': <b>'+eur(tx)+'</b>':'<b>Sin impuestos</b>: no supera los '+eur(ex)+' exentos que corresponden a lo que juegas.';
h+='<br>'+(br/f<2000?'Se cobra en cualquier administración de lotería.':'Más de 2.000 € por décimo: se cobra en las entidades bancarias colaboradoras.');
h+='<br>'+(ds>0?'Faltan <b>'+ds+' días</b> para el sorteo. ':'')+'Fecha límite para cobrar: <b>'+SD[s][2]+'</b>'+(ds<=0&&ok>=0?' (quedan '+ok+' días)':'')+'.';
show('r',h);}
lista();"""))

# --- Paga extra de Navidad: parte proporcional según días trabajados en el periodo de devengo (art. 31 ET; cuantía y devengo según convenio) ---
S['tools'].insert(2, ("paga-extra-navidad", "Paga extra de Navidad", "Cuánto cobras de paga extra según los días trabajados, tu jornada y el IRPF.", "Paga extra"))
S['aff']["paga-extra-navidad"] = amz("agenda 2027", "Agendas 2027") + amz("hucha ahorro", "Huchas y libretas de ahorro")
P.append(("paga-extra-navidad", "Calcular paga extra de Navidad 2026 por días trabajados | CalculadoraDías",
"Calcula tu paga extra de Navidad: parte proporcional por días trabajados si entraste este año, devengo anual o semestral, jornada parcial e IRPF. Bruto y neto al instante.",
"""<p class="lead">Pon lo que cobras en una paga extra completa y desde cuándo trabajas en la empresa. Calculamos los días que generan paga dentro del periodo de tu convenio y lo que te llegará en bruto y en neto.</p>
<div class="card"><div class="row"><div><label for="pe">Paga extra completa según convenio (€ brutos)</label><input id="pe" inputmode="decimal" value="1600"></div>
<div><label for="dv">Periodo de devengo de la paga de Navidad</label><select id="dv"><option value="a">Anual: 1 de enero a 31 de diciembre de 2026</option><option value="s">Semestral: 1 de julio a 31 de diciembre de 2026</option><option value="d">Anual: 1 de diciembre de 2025 a 30 de noviembre de 2026</option></select></div>
<div><label for="al">Fecha de alta en la empresa</label><input id="al" type="date" value="2026-03-02"></div>
<div><label for="fb">Fecha de baja (si dejas la empresa; si no, vacío)</label><input id="fb" type="date"></div>
<div><label for="nc">Días que no generan paga (excedencia, permiso sin sueldo, huelga)</label><input id="nc" inputmode="numeric" value="0"></div>
<div><label for="jo">Jornada (% de la completa)</label><input id="jo" inputmode="decimal" value="100"></div>
<div><label for="ir">Retención de IRPF de tu nómina (%)</label><input id="ir" inputmode="decimal" value="15"></div></div>
<button onclick="calc()">Calcular paga extra</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>Cómo se calcula la paga extra</h2><p>El <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2015-11430#a31" rel="noopener" target="_blank">artículo 31 del Estatuto de los Trabajadores</a> reconoce al menos dos pagas extraordinarias al año, una de ellas en Navidad. Su importe y el periodo en el que se «genera» (devengo) los fija tu convenio colectivo: lo más habitual es que la de Navidad se genere a lo largo de todo el año natural, pero hay convenios con devengo semestral (de julio a diciembre) o de diciembre a noviembre. Si no has trabajado el periodo completo, cobras la parte proporcional:</p>
<p><b>Fórmula:</b> paga = paga completa × (días trabajados en el periodo ÷ días del periodo) × % de jornada.</p>
<p><b>Ejemplo:</b> entraste el 2 de marzo de 2026, tu paga completa es de 1.600 € y el devengo es anual. Del 2 de marzo al 31 de diciembre van 305 de los 365 días del año: 1.600 × 305 ÷ 365 = <b>1.336,99 € brutos</b>. Con un 15 % de IRPF te llegan unos 1.136 €. Si el devengo fuera semestral, cobrarías la paga entera porque has trabajado todo el semestre.</p>
<table><tr><th>Alta en 2026 (devengo anual)</th><th>Días computados</th><th>% de la paga</th></tr>
<tr><td>2 de enero</td><td>364</td><td>99,7 %</td></tr><tr><td>1 de abril</td><td>275</td><td>75,3 %</td></tr><tr><td>1 de julio</td><td>184</td><td>50,4 %</td></tr><tr><td>1 de octubre</td><td>92</td><td>25,2 %</td></tr></table>
<h2>Impuestos y cuándo se cobra</h2><p>La paga extra no paga cotizaciones a la Seguridad Social el mes en que la cobras: ya se cotiza repartida en las nóminas de todo el año. Sí lleva la <b>retención de IRPF</b> de tu nómina. La fecha la marca el convenio, normalmente antes del 20-22 de diciembre. Si tus pagas están <b>prorrateadas</b>, ya cobras cada mes la doceava parte y en diciembre no recibirás nada extra. Si dejas la empresa antes, la parte generada se paga en el finiquito.</p>
<p>Organiza los días libres de Navidad con la <a href="calculadora-vacaciones.html">calculadora de vacaciones</a> y el <a href="calendario-laboral-2027.html">calendario laboral 2027 con puentes</a>, o cuenta los <a href="dias-entre-fechas.html">días entre dos fechas</a>.</p>""",
[("¿Cuánto me corresponde de paga extra si empecé a trabajar este año?", "La parte proporcional a los días trabajados dentro del periodo de devengo. Con devengo anual y alta el 1 de julio, te corresponde algo más de la mitad: 184 de 365 días, el 50,4 % de la paga completa."),
 ("¿La paga extra de Navidad lleva descuento de Seguridad Social?", "No en el mes en que se cobra, porque se cotiza prorrateada en todas las nóminas del año. Sí se le aplica la retención de IRPF, así que el neto es la paga bruta menos ese porcentaje."),
 ("¿Las bajas por enfermedad o por nacimiento reducen la paga extra?", "Depende del convenio. Durante esas bajas la prestación ya incluye la parte proporcional de las pagas extra, por lo que muchas empresas descuentan ese periodo. Si tu convenio lo dice, indica esos días como días que no generan paga."),
 ("¿Cuándo cobran los pensionistas la paga extra de Navidad?", "Las pensiones contributivas se pagan en 14 pagas: la extra de Navidad se abona junto con la pensión de noviembre, a finales de ese mes.")],
"Calculadora de la paga extra de Navidad",
DATEJS + """const PER={a:[new Date(2026,0,1),new Date(2026,11,31)],s:[new Date(2026,6,1),new Date(2026,11,31)],d:[new Date(2025,11,1),new Date(2026,10,30)]};
function calc(){const p=PER[document.getElementById('dv').value],pe=v('pe'),jo=(v('jo')||100)/100,al=pd('al'),fb=pd('fb'),irp=v('ir');
if(pe<=0){show('r','Escribe el importe de una paga extra completa.');return;}
const ini=al&&al>p[0]?al:p[0],fin=fb&&fb<p[1]?fb:p[1],tot=diff(p[0],p[1])+1;
let d=Math.max(0,diff(ini,fin)+1-Math.max(0,Math.round(v('nc'))));if(d>tot)d=tot;
const br=pe*d/tot*jo,ne=br*(1-irp/100),f=x=>x.toLocaleDateString('es-ES',{day:'numeric',month:'long',year:'numeric'});
let h='Paga extra de Navidad (bruto):<b class="big">'+eur(br)+'</b>Neto aproximado con '+nf(irp,1)+' % de IRPF: <b>'+eur(ne)+'</b>';
h+='<br>Días que generan paga: <b>'+d+' de '+tot+'</b> ('+nf(d/tot*100,1)+' %), del '+f(ini)+' al '+f(fin)+(jo<1?' · Jornada al '+nf(jo*100,1)+' %':'')+'.';
if(d==0)h+='<br>No has trabajado ningún día de este periodo, así que no te corresponde esta paga.';
if(fb&&fb<p[1])h+='<br>Como dejas la empresa, esta cantidad debe aparecer en tu <b>finiquito</b>.';
h+='<br><span class="note">Si tienes las pagas prorrateadas, ya cobras cada mes '+eur(pe*jo/12)+' brutos por esta paga y en diciembre no recibirás nada aparte.</span>';
show('r',h);}
calc();"""))

# --- Indemnización por despido según antigüedad (arts. 49.1.c, 53.1.b y 56.1 ET y DT 11.ª del Estatuto de los Trabajadores) ---
S['tools'].insert(3, ("indemnizacion-despido", "Indemnización por despido", "Cuánto te corresponde según tu antigüedad, tu salario y el tipo de despido.", "Despido"))
S['aff']["indemnizacion-despido"] = amz("estatuto de los trabajadores 2026", "Estatuto de los Trabajadores") + amz("agenda 2027", "Agendas 2027")
P.append(("indemnizacion-despido", "Calcular indemnización por despido 2026: improcedente y objetivo | CalculadoraDías",
"Calcula tu indemnización por despido improcedente (33 o 45 días por año), objetivo (20 días) o fin de contrato (12 días) con tus fechas exactas y los topes legales.",
"""<p class="lead">Pon tu fecha de alta, la del despido y tu salario bruto anual. Calculamos la antigüedad exacta, el salario diario y la indemnización que marca el Estatuto de los Trabajadores, con sus topes.</p>
<div class="card"><div class="row"><div><label for="al">Fecha de alta en la empresa</label><input id="al" type="date" value="2018-03-01"></div>
<div><label for="de">Fecha del despido o fin de contrato</label><input id="de" type="date" value="2026-11-30"></div>
<div><label for="sa">Salario bruto anual, con pagas extra (€)</label><input id="sa" inputmode="decimal" value="24000"></div>
<div><label for="ti">Tipo de extinción</label><select id="ti"><option value="i">Despido improcedente (33 días por año)</option><option value="o">Despido objetivo o ERE (20 días por año)</option><option value="t">Fin de contrato temporal (12 días por año)</option><option value="d">Despido disciplinario declarado procedente (sin indemnización)</option></select></div></div>
<button onclick="calc()">Calcular indemnización</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>Cuánto se cobra por cada tipo de despido</h2>
<div style="overflow-x:auto"><table><tr><th>Tipo</th><th>Días por año</th><th>Tope</th></tr>
<tr><td>Improcedente</td><td>33 (45 por el tiempo antes del 12/02/2012)</td><td>24 meses de salario (720 días si hay tiempo anterior a 2012, hasta 42 meses)</td></tr>
<tr><td>Objetivo o colectivo (ERE)</td><td>20</td><td>12 mensualidades</td></tr><tr><td>Fin de contrato temporal</td><td>12</td><td>Sin tope</td></tr>
<tr><td>Disciplinario procedente</td><td>0</td><td>—</td></tr></table></div>
<p><b>Fórmula:</b> indemnización = salario diario × días por año × años de servicio. El salario diario es el salario bruto anual (con pagas extra y complementos salariales) ÷ 365. Los periodos de menos de un año se prorratean por meses y, como hacen los tribunales y la mayoría de calculadoras oficiales, la fracción de mes se cuenta como mes completo.</p>
<p><b>Ejemplo:</b> entraste el 1 de marzo de 2018 y te despiden el 30 de noviembre de 2026 con 24.000 € brutos al año. Llevas 8 años y 9 meses (105 meses) y tu salario diario es de 65,75 €. Si el despido es improcedente te corresponden 33 × 105 ÷ 12 = 288,75 días: <b>18.986 €</b>. Si es objetivo, 175 días: <b>11.507 €</b>.</p>
<h2>Impuestos, plazos y finiquito</h2><p>La indemnización por despido está <b>exenta de IRPF</b> hasta la cuantía obligatoria que marca el Estatuto, con un máximo de 180.000 € (artículo 7.e de la Ley del IRPF); en un despido improcedente la exención exige que se reconozca en conciliación o por sentencia. Si no estás de acuerdo con el despido, tienes <b>20 días hábiles</b> para presentar la papeleta de conciliación: calcula la fecha límite con <a href="sumar-dias.html">sumar días hábiles</a>. Aparte de la indemnización, el finiquito incluye el salario del mes, las <a href="calculadora-vacaciones.html">vacaciones no disfrutadas</a> y la parte proporcional de la <a href="paga-extra-navidad.html">paga extra</a>. Puedes revisar la norma en el <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2015-11430" rel="noopener" target="_blank">Estatuto de los Trabajadores (BOE)</a>.</p>""",
[("¿Cuánto me corresponde por despido improcedente?", "33 días de salario por año trabajado, prorrateando por meses, con un máximo de 24 mensualidades. Si empezaste antes del 12 de febrero de 2012, el tiempo anterior se paga a 45 días por año. Con 5 años y 30.000 € brutos al año son unos 13.562 €."),
 ("¿Cómo se calcula el salario diario para la indemnización?", "Se divide el salario bruto anual entre 365. Debe incluir las pagas extra y los complementos salariales fijos; no entran las dietas ni los gastos de locomoción."),
 ("¿Tengo que pagar IRPF por la indemnización por despido?", "No hasta la cuantía obligatoria que marca la ley, con un límite de 180.000 €. Lo que la empresa pague de más sí tributa."),
 ("¿Cuánto se cobra al terminar un contrato temporal?", "12 días de salario por año trabajado, prorrateando por meses. Con un contrato de 6 meses y 20.000 € al año, unos 329 €.")],
"Calculadora de indemnización por despido",
DATEJS + """function meses(a,b){if(b<a)return 0;const e=new Date(b);e.setDate(e.getDate()+1);let m=(e.getFullYear()-a.getFullYear())*12+e.getMonth()-a.getMonth();const add=k=>{const x=new Date(a.getFullYear(),a.getMonth()+k,1);x.setDate(Math.min(a.getDate(),new Date(x.getFullYear(),x.getMonth()+1,0).getDate()));return x;};while(m>0&&add(m)>e)m--;return m+(add(m)<e?1:0);}
function calc(){const a=pd('al'),b=pd('de'),sa=v('sa'),ti=document.getElementById('ti').value;
if(!a||!b||b<a||sa<=0){show('r','Revisa las fechas y el salario.');return;}
const sd=sa/365,mens=sa/12,m=meses(a,b),y=Math.floor(m/12),mm=m%12,ant='Antigüedad: <b>'+y+' años y '+mm+' meses</b> ('+m+' meses computados, '+(diff(a,b)+1)+' días)<br>Salario diario: <b>'+eur(sd)+'</b>';
let d=0,tope='',det='';
if(ti=='d'){show('r','Indemnización:<b class="big">'+eur(0)+'</b>'+ant+'<br>El despido disciplinario declarado procedente no da derecho a indemnización. Sí te corresponde el finiquito y puedes cobrar el paro si cumples los requisitos.');return;}
if(ti=='o'){d=Math.min(20*m/12,365);tope=20*m/12>365?' (aplicado el tope de 12 mensualidades)':'';det='20 días × '+nf(m/12,2)+' años';}
else if(ti=='t'){d=12*m/12;det='12 días × '+nf(m/12,2)+' años';}
else{const R=new Date(2012,1,12);if(a<R){const pre=new Date(2012,1,11),m1=meses(a,b<pre?b:pre),m2=b>=R?meses(R,b):0,d1=45*m1/12,d2=33*m2/12;
det='45 días × '+nf(m1/12,2)+' años (hasta el 11/02/2012) + 33 días × '+nf(m2/12,2)+' años';
if(d1>720){d=Math.min(d1,42*365/12);tope=' (el tiempo anterior a 2012 ya supera los 720 días: se mantiene, con un máximo de 42 mensualidades)';}else{d=Math.min(d1+d2,720);tope=d1+d2>720?' (aplicado el tope de 720 días)':'';}}
else{d=Math.min(33*m/12,730);tope=33*m/12>730?' (aplicado el tope de 24 mensualidades)':'';det='33 días × '+nf(m/12,2)+' años';}}
const imp=d*sd;
show('r','Indemnización:<b class="big">'+eur(imp)+'</b>'+ant+'<br>Días de indemnización: <b>'+nf(d,2)+'</b> = '+det+tope+'<br>Equivale a '+nf(imp/mens,1)+' mensualidades. Exenta de IRPF hasta lo que marca la ley'+(imp>180000?', con un máximo de 180.000 €':'')+'.');}
calc();"""))

# --- Finiquito: salario pendiente, vacaciones no disfrutadas (art. 38 ET), parte proporcional de pagas extra (art. 31 ET) y descuento de preaviso ---
S['tools'].insert(4, ("calcular-finiquito", "Calculadora de finiquito", "Salario pendiente, vacaciones no disfrutadas y parte de las pagas extra al dejar la empresa.", ""))
S['aff']["calcular-finiquito"] = amz("estatuto de los trabajadores 2026", "Estatuto de los Trabajadores") + amz("archivador documentos", "Archivadores para nóminas y papeles")
P.append(("calcular-finiquito", "Calcular finiquito 2026: vacaciones y pagas extra | CalculadoraDías",
"Calcula tu finiquito con tus fechas exactas: días del último mes, vacaciones no disfrutadas, parte proporcional de las pagas extra y descuento por no avisar con 15 días. Baja voluntaria, despido o fin de contrato.",
"""<p class="lead">Pon tu fecha de alta, el último día que trabajas y tu sueldo. Te desglosamos lo que tiene que pagarte la empresa al irte: el finiquito, que te corresponde siempre, te despidan o te vayas tú.</p>
<div class="card"><div class="row"><div><label for="al">Fecha de alta en la empresa</label><input id="al" type="date" value="2024-03-01"></div>
<div><label for="fb">Último día trabajado (fecha de baja)</label><input id="fb" type="date" value="2026-12-15" onchange="dia()"></div>
<div><label for="sm">Salario bruto mensual sin pagas extra (€)</label><input id="sm" inputmode="decimal" value="1800"></div>
<div><label for="pg">Pagas extra</label><select id="pg"><option value="a">2 pagas · devengo anual</option><option value="s">2 pagas · devengo semestral</option><option value="p">Prorrateadas en la nómina</option></select></div>
<div><label for="pe">Importe de cada paga extra completa (€)</label><input id="pe" inputmode="decimal" value="1800"></div>
<div><label for="dm">Días del último mes sin cobrar</label><input id="dm" inputmode="numeric" value="15"></div>
<div><label for="vu">Tus vacaciones se cuentan en</label><select id="vu"><option value="n">Días naturales</option><option value="l">Días laborables</option></select></div>
<div><label for="va">Vacaciones al año</label><input id="va" inputmode="numeric" value="30"></div>
<div><label for="vd">Vacaciones ya disfrutadas este año</label><input id="vd" inputmode="numeric" value="22"></div>
<div><label for="pa">Días de preaviso que no has dado (solo baja voluntaria)</label><input id="pa" inputmode="numeric" value="0"></div>
<div><label for="ir">Retención de IRPF de tu nómina (%)</label><input id="ir" inputmode="decimal" value="15"></div></div>
<label style="font-weight:400"><input type="checkbox" id="yc" onchange="calc()" style="width:auto;margin-right:8px">Ya he cobrado la paga de Navidad de este año</label>
<button onclick="calc()">Calcular finiquito</button><div class="res" id="r" aria-live="polite"></div></div>
<p class="note">Si tu convenio cuenta las vacaciones en días laborables (normalmente 22 al año), elige «días laborables»: cada día laborable vale más que uno natural porque los fines de semana no cuentan. Si tienes una tercera paga (de beneficios), súmala aparte con la misma regla que las otras.</p>
<h2>Qué incluye el finiquito</h2><ul><li><b>Salario de los días trabajados</b> en el último mes que aún no has cobrado: salario mensual ÷ 30 × días.</li>
<li><b>Vacaciones generadas y no disfrutadas</b>: se generan en proporción a lo trabajado en el año (días trabajados ÷ 365 × días de vacaciones). Las que no hayas disfrutado se pagan, ya que el <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2015-11430#a38" rel="noopener" target="_blank">artículo 38 del Estatuto</a> solo prohíbe cambiarlas por dinero mientras sigues en la empresa. Si disfrutaste más de las generadas, la empresa puede descontarlas.</li>
<li><b>Parte proporcional de las pagas extra</b> generadas desde la última que cobraste (art. 31 ET). Con devengo anual, la de Navidad se genera de enero a diciembre y la de verano de julio a junio; con devengo semestral, la de verano de enero a junio y la de Navidad de julio a diciembre. Si están prorrateadas, ya las has cobrado cada mes.</li>
<li><b>Descuento por falta de preaviso</b>: si te vas por tu cuenta sin avisar con la antelación de tu convenio (lo más habitual son 15 días), la empresa puede descontar un día de salario por cada día que falte.</li></ul>
<p><b>Ejemplo:</b> alta el 1 de marzo de 2024, baja el 15 de diciembre de 2026, 1.800 € al mes y dos pagas de 1.800 € con devengo anual, 22 días de vacaciones disfrutados. Te corresponden 900 € de los 15 días de diciembre, 6,7 días de vacaciones (401 €), 1.721 € de la paga de Navidad (349 de 365 días) y 828 € de la de verano (168 días desde el 1 de julio): <b>3.851 € brutos</b>.</p>
<h2>Finiquito e indemnización no son lo mismo</h2><p>El finiquito es lo que la empresa te debe por el trabajo ya hecho y se cobra en <b>todos los casos</b>, también en una baja voluntaria. La indemnización solo existe en algunos despidos y al terminar un contrato temporal: calcúlala con la <a href="indemnizacion-despido.html">calculadora de indemnización por despido</a>. El finiquito tributa en el IRPF y cotiza a la Seguridad Social como una nómina más. Antes de firmarlo, comprueba las cuentas: puedes firmar añadiendo «no conforme» y, si es por despido, pedir que esté presente un representante de los trabajadores (art. 49.2 ET). Para reclamar un despido tienes 20 días hábiles: calcula la fecha con <a href="sumar-dias.html">sumar días hábiles</a>.</p>
<p>Revisa también la <a href="paga-extra-navidad.html">paga extra de Navidad</a> con su periodo de devengo o los <a href="calculadora-vacaciones.html">días de vacaciones que te corresponden</a>.</p>""",
[("¿Cuánto me corresponde de finiquito si me voy de la empresa?", "El salario de los días trabajados del último mes, las vacaciones generadas y no disfrutadas y la parte proporcional de las pagas extra que no hayas cobrado. Si no avisas con el preaviso del convenio, te pueden descontar los días que falten."),
 ("¿Se cobra finiquito en una baja voluntaria?", "Sí. El finiquito se paga siempre que termina el contrato, sea por despido, por fin de contrato o porque te vas tú. Lo que no hay en una baja voluntaria es indemnización ni, por lo general, derecho a paro."),
 ("¿Cómo se calculan las vacaciones no disfrutadas en el finiquito?", "Se multiplican los días trabajados en el año por los días de vacaciones anuales y se divide entre 365. A esa cifra se le restan los días ya disfrutados y cada día pendiente se paga a tu salario diario (salario mensual ÷ 30)."),
 ("¿Cuánto tarda la empresa en pagar el finiquito?", "El Estatuto no fija un plazo concreto: lo habitual es pagarlo el último día de trabajo o con la nómina de ese mes, y muchos convenios lo concretan. Si se retrasa, puedes reclamarlo con un 10 % de interés por mora (artículo 29.3 del Estatuto). Tienes un año para reclamar las cantidades que te deban."),
 ("¿Cuántos días de preaviso hay que dar al dejar un trabajo?", "Los que diga tu convenio o tu contrato; lo más habitual son 15 días naturales. Si no das el preaviso, la empresa puede descontarte del finiquito un día de salario por cada día que falte.")],
"Calculadora de finiquito",
DATEJS + """function per(t,b){const y=b.getFullYear(),m=b.getMonth();
if(t=='a')return [['Paga de Navidad',new Date(y,0,1),new Date(y,11,31)],['Paga de verano',m<6?new Date(y-1,6,1):new Date(y,6,1),m<6?new Date(y,5,30):new Date(y+1,5,30)]];
return m<6?[['Paga de verano',new Date(y,0,1),new Date(y,5,30)]]:[['Paga de Navidad',new Date(y,6,1),new Date(y,11,31)]];}
function dia(){const b=pd('fb');if(b){const ul=new Date(b.getFullYear(),b.getMonth()+1,0).getDate();document.getElementById('dm').value=b.getDate()==ul?30:Math.min(30,b.getDate());document.getElementById('yc').checked=b.getMonth()==11&&b.getDate()>=22;}calc();}
function calc(){const al=pd('al'),b=pd('fb'),sm=v('sm'),t=document.getElementById('pg').value,pe=v('pe'),irp=v('ir');
if(!al||!b||b<al||sm<=0){show('r','Revisa las fechas y el salario.');return;}
const sd=sm/30,dm=Math.min(30,Math.max(0,v('dm'))),sdm=t=='p'?(sm+pe*2/12)/30:sd,sal=sdm*dm;
const y0=new Date(b.getFullYear(),0,1),ini=al>y0?al:y0,dy=diff(ini,b)+1,dya=diff(y0,new Date(b.getFullYear(),11,31))+1;
const lab=document.getElementById('vu').value=='l',va=v('va'),gen=dy/dya*va,pend=gen-v('vd'),vac=va>0?pend*(lab?30/va:1)*sd:0,ud=lab?' laborables':'',fe=x=>x.toLocaleDateString('es-ES',{day:'numeric',month:'short',year:'numeric'});
const fila=(c,d,x)=>'<tr><td>'+c+'<br><span class="note">'+d+'</span></td><td style="text-align:right;white-space:nowrap"><b>'+eur(x)+'</b></td></tr>';
let rows=fila('Salario del último mes',nf(dm,0)+' días × '+eur(sdm)+(t=='p'?' (con la parte de pagas)':''),sal);
rows+=fila(pend>=0?'Vacaciones no disfrutadas':'Vacaciones disfrutadas de más',nf(Math.abs(pend),1)+' días'+ud+' (generadas '+nf(gen,1)+' de '+nf(va,0)+')'+(lab?' · cada uno vale '+eur(sd*30/va):''),vac);
let pag=0;if(t!='p'){per(t,b).filter(p=>!(document.getElementById('yc').checked&&p[0]=='Paga de Navidad')).forEach(p=>{const i=al>p[1]?al:p[1],d=Math.max(0,diff(i,b)+1),tot=diff(p[1],p[2])+1,x=pe*d/tot;pag+=x;rows+=fila(p[0],d+' de '+tot+' días, desde el '+fe(i),x);});}
const pre=sd*Math.max(0,v('pa'));if(pre>0)rows+=fila('Descuento por falta de preaviso',nf(v('pa'),0)+' días × '+eur(sd),-pre);
const br=sal+vac+pag-pre,ss=Math.max(0,sal+vac-pre)*0.065,ne=Math.max(0,br*(1-irp/100)-ss);
let h='Finiquito (bruto):<b class="big">'+eur(br)+'</b>Neto aproximado: <b>'+eur(ne)+'</b> (IRPF del '+nf(irp,1)+' % y 6,5 % de Seguridad Social sobre salario y vacaciones)';
h+='<table style="margin-top:10px">'+rows+'<tr><th>Total bruto</th><th style="text-align:right">'+eur(br)+'</th></tr></table>';
if(document.getElementById('yc').checked&&t!='p')h+='<span class="note">No contamos la paga de Navidad porque ya la has cobrado.</span><br>';
if(t=='p')h+='<span class="note">Pagas prorrateadas: ya las has cobrado cada mes, solo queda la parte del último mes incluida en el salario.</span><br>';
h+='<button type="button" onclick="window.print()" style="width:auto;padding:9px 14px;margin:8px 0;font-size:.95rem">Imprimir o guardar en PDF</button><br>';
h+='<span class="note">La parte de las pagas extra no vuelve a cotizar: ya se cotizó repartida en cada nómina. Si te despiden, la indemnización va aparte.</span>';
show('r',h);}
document.querySelectorAll('.card input,.card select').forEach(e=>e.addEventListener(e.tagName=='SELECT'||e.type=='checkbox'||e.type=='date'?'change':'input',()=>calc()));
calc();"""))

# --- Puentes 2027: planificador de vacaciones con los festivos oficiales del BOE (usa FEST27, CCAA e ISLAS) ---
S['tools'].insert(1, ("puentes-2027", "Puentes 2027: aprovecha tus vacaciones", "Qué días pedir para encadenar el máximo de descanso con los festivos de tu comunidad.", "Puentes 2027"))
S['aff']["puentes-2027"] = amz("calendario pared 2027", "Calendarios 2027") + amz("maleta cabina", "Maletas de cabina") + ext("https://www.booking.com/", "Buscar alojamiento para tu escapada")
_opts2 = "".join(f'<option value="{c}"{" selected" if c=="MD" else ""}>{n}</option>' for c, n in CCAA)
P.append(("puentes-2027", "Puentes 2027: qué días pedir para tener más vacaciones | CalculadoraDías",
"Puentes 2027 en tu comunidad y planificador de vacaciones: dinos cuántos días tienes y verás qué fechas pedir para encadenar el máximo de días libres. Festivos oficiales del BOE.",
"""<p class="lead">Elige tu comunidad y cuántos días de vacaciones quieres usar. Te mostramos qué días pedir en 2027 para juntarlos con fines de semana y festivos y conseguir el máximo de días libres seguidos.</p>
<div class="card"><div class="row"><div><label for="cc">Comunidad autónoma</label><select id="cc">""" + _opts2 + """</select></div>
<div><label for="n">Días de vacaciones (laborables) a usar</label><input id="n" inputmode="numeric" value="10"></div>
<div><label for="mx">Días como máximo por escapada</label><select id="mx"><option value="99">Sin límite</option><option value="5" selected>Hasta 5 días (una semana)</option><option value="3">Hasta 3 días (puentes cortos)</option><option value="1">Solo 1 día (puentes)</option></select></div>
<div id="isw" style="display:none"><label for="is">Isla</label><select id="is">""" + _isl + """</select></div></div>
<label for="lo">Tus festivos locales (opcional, dd/mm)</label><input id="lo" placeholder="15/05, 09/11">
<div class="res" id="r" aria-live="polite"></div></div>
<h2>Cómo elegimos los días</h2><p>Para cada combinación posible de fines de semana y festivos de tu comunidad, contamos cuántos días laborables tendrías que pedir para unirlos y cuántos días libres seguidos conseguirías. Después elegimos el reparto que, con los días que indiques, te da <b>más días de descanso en total</b>. Los días que pides son siempre de lunes a viernes no festivos: sábados, domingos y festivos no gastan vacaciones.</p>
<p><b>Ejemplo en la Comunidad de Madrid:</b> el 12 de octubre de 2027 cae en martes. Pidiendo solo el lunes 11 tienes 4 días libres (del sábado 9 al martes 12). Y en diciembre, con el 6 en lunes y el 8 en miércoles, pidiendo el martes 7 enlazas cinco días, del sábado 4 al miércoles 8; si añades el jueves 9 y el viernes 10, son 9 días seguidos gastando solo 3.</p>
<h2>Los puentes de 2027 en toda España</h2><ul><li><b>Año Nuevo y Reyes:</b> el 1 de enero es viernes (fin de semana de tres días) y el 6 de enero, miércoles.</li>
<li><b>Semana Santa:</b> Jueves Santo 25 de marzo (en casi todas las comunidades) y Viernes Santo 26. En las comunidades con Lunes de Pascua (29 de marzo) son cinco días seguidos sin pedir ninguno.</li>
<li><b>1 de mayo:</b> cae en sábado, así que no hay puente nacional.</li>
<li><b>15 de agosto:</b> es domingo. Seis comunidades lo pasan al lunes 16.</li>
<li><b>12 de octubre:</b> martes; puente pidiendo el lunes 11.</li>
<li><b>1 de noviembre:</b> lunes; fin de semana largo de tres días.</li>
<li><b>Constitución e Inmaculada:</b> lunes 6 y miércoles 8 de diciembre: el gran puente del año.</li>
<li><b>Navidad:</b> el 25 de diciembre es sábado. Algunas comunidades podrían trasladarlo; consulta el <a href="calendario-laboral-2027.html">calendario laboral 2027</a> de la tuya.</li></ul>
<p class="note">Fuente de los festivos: Resolución de 8 de octubre de 2026 de la Dirección General de Trabajo (BOE-A-2026-21254). Los festivos locales los fija cada ayuntamiento: añádelos arriba. Si trabajas a turnos o en fin de semana, tu cuadrante manda. Las vacaciones se fijan de común acuerdo con la empresa: pídelas con antelación. ¿Cuántos días te corresponden? Calcúlalo con la <a href="calculadora-vacaciones.html">calculadora de vacaciones</a>.</p>""",
[("¿Cuáles son los mejores puentes de 2027?", "En casi toda España: el 12 de octubre (martes), pidiendo el lunes 11, y el puente de diciembre, con el 6 en lunes y el 8 en miércoles: pidiendo el martes 7 tienes cinco días libres, y con tres días de vacaciones, nueve. Además, Semana Santa (25 y 26 de marzo) y el 1 de noviembre, que cae en lunes."),
 ("¿Cuántos días de vacaciones tengo al año?", "El Estatuto de los Trabajadores fija un mínimo de 30 días naturales al año, que suelen equivaler a 22 días laborables. Tu convenio puede mejorarlo."),
 ("¿Los festivos que caen en sábado se recuperan?", "No automáticamente. Si un festivo nacional cae en domingo, las comunidades pueden trasladarlo al lunes; los que caen en sábado, como el 1 de mayo y el 25 de diciembre de 2027, normalmente se pierden salvo que tu comunidad decida otra cosa."),
 ("¿Puedo pedir solo días sueltos para hacer puente?", "Sí, si tu empresa lo acepta. Las vacaciones se acuerdan con la empresa; muchos convenios permiten fraccionarlas, aunque a veces exigen un periodo mínimo seguido. Revisa tu convenio.")],
"Puentes 2027: qué días pedir de vacaciones",
"""const F=""" + _fj + """;
const D0=new Date(2027,0,1),ND=365,k2=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
const DAY=i=>new Date(2027,0,1+i),fc=d=>d.toLocaleDateString('es-ES',{weekday:'short',day:'numeric',month:'short'});
function plan(cc,isla,locs,N,MX){const fs={};F.forEach(f=>{if(f[2].includes(cc))fs[f[0]]=f[1];});if(cc=='CN'&&isla){const p=isla.split('|');fs[p[0]]='Fiesta insular de '+p[1];}locs.forEach(k=>{if(!fs[k])fs[k]='Festivo local';});
const off=[];for(let i=0;i<ND;i++){const d=DAY(i),w=d.getDay();off.push(w==0||w==6||!!fs[k2(d)]);}
const B=[];for(let i=0;i<ND;i++){if(off[i]&&(i==0||!off[i-1])){let j=i;while(j+1<ND&&off[j+1])j++;B.push([i,j]);}}
const m=B.length;
const C=[];for(let a=0;a<m;a++){C[a]=[];let c=0;C[a][a]=0;for(let b=a+1;b<m;b++){c+=B[b][0]-B[b-1][1]-1;C[a][b]=c;}}
const W=[];for(let a=0;a<m;a++)for(let b=a+1;b<m;b++){const c=C[a][b];if(c>MX)break;if(c>=1&&c<=N)W.push([a,b,c,B[b][1]-B[a][0]+1]);}
const f=[],ch=[];for(let i=0;i<=m;i++){f.push(new Array(N+1).fill(0));ch.push(new Array(N+1).fill(null));}
for(let i=1;i<=m;i++)for(let n=0;n<=N;n++){f[i][n]=f[i-1][n];ch[i][n]=null;W.forEach((w,x)=>{if(w[1]==i-1&&w[2]<=n){const val=f[w[0]][n-w[2]]+w[3]+w[3]*w[3]/1e4;if(val>f[i][n]){f[i][n]=val;ch[i][n]=x;}}});}
const sel=[];let i=m,n=N;while(i>0){const x=ch[i][n];if(x===null){i--;}else{const w=W[x];sel.unshift(w);n-=w[2];i=w[0];}}
const pide=w=>{const r=[];for(let t=B[w[0]][0];t<=B[w[1]][1];t++)if(!off[t])r.push(DAY(t));return r;};
const top=W.filter(w=>w[2]<=2).map(w=>[w,w[3]/w[2]]).sort((p,q)=>q[1]-p[1]||q[0][3]-p[0][3]).slice(0,8).map(p=>p[0]);
return {fs,sel,top,pide,B,tot:sel.reduce((s,w)=>s+w[3],0),used:sel.reduce((s,w)=>s+w[2],0)};}
function calc(){const cc=document.getElementById('cc').value;document.getElementById('isw').style.display=cc=='CN'?'block':'none';
const locs=[];document.getElementById('lo').value.split(/[,;\\s]+/).forEach(x=>{const mm=x.match(/^(\\d{1,2})[\\/.-](\\d{1,2})$/);if(mm)locs.push('2027-'+mm[2].padStart(2,'0')+'-'+mm[1].padStart(2,'0'));});
const N=Math.max(0,Math.min(40,Math.round(v('n')))),MX=+document.getElementById('mx').value;if(N<1){show('r','Escribe cuántos días de vacaciones quieres usar.');return;}
const p=plan(cc,document.getElementById('is').value,locs,N,MX);
if(!p.sel.length){show('r','Con estos datos no encontramos ninguna combinación. Prueba con más días o sin límite por escapada.');return;}
let h='Con <b>'+p.used+' días</b> de vacaciones consigues:<b class="big">'+p.tot+' días libres</b>en '+p.sel.length+' '+(p.sel.length==1?'escapada':'escapadas')+(p.used<N?' (te sobran '+(N-p.used)+' días: úsalos cuando quieras)':'')+'.';
h+='<table style="margin-top:10px;font-size:.92rem"><tr><th>Descansas</th><th>Días libres</th><th>Pide</th></tr>'+p.sel.map(w=>{const a=DAY(p.B[w[0]][0]),b=DAY(p.B[w[1]][1]);return '<tr><td>'+fc(a)+' – '+fc(b)+'</td><td><b>'+w[3]+'</b></td><td>'+p.pide(w).map(fc).join(', ')+'</td></tr>';}).join('')+'</table>';
if(p.top.length)h+='<h3 style="margin-bottom:4px">Mejores puentes pidiendo 1 o 2 días</h3><ul style="margin-top:4px">'+p.top.map(w=>'<li>'+fc(DAY(p.B[w[0]][0]))+' – '+fc(DAY(p.B[w[1]][1]))+': <b>'+w[3]+' días</b> pidiendo '+p.pide(w).map(fc).join(' y ')+'</li>').join('')+'</ul>';
show('r',h);}
document.querySelectorAll('.card input,.card select').forEach(e=>e.addEventListener(e.tagName=='SELECT'?'change':'input',()=>calc()));
calc();"""))

# --- Plazo de devolución y garantía: desistimiento de 14 días, garantía de 3 años (RDL 7/2021) ---
S['tools'].insert(2, ("plazo-devolucion-garantia", "Plazo de devolución y garantía", "Hasta qué día puedes devolver una compra online y cuándo termina la garantía de 3 años.", "Devoluciones"))
S['aff']["plazo-devolucion-garantia"] = amz("archivador tickets facturas", "Archivadores para tickets y garantías") + amz("cinta embalar dispensador", "Cinta y cajas para devoluciones") + ext("https://www.consumo.gob.es/", "Ministerio de Consumo: tus derechos")
P.append(("plazo-devolucion-garantia", "Plazo de devolución de compras online y garantía: calculadora | CalculadoraDías",
"Plazo de devolución y garantía de tu compra: pon la fecha en que la recibiste y calculamos hasta qué día puedes devolverla (14 días online) y cuándo vence la garantía de 3 años.",
"""<p class="lead">Pon cuándo recibiste el pedido o compraste en la tienda y sabrás hasta qué día puedes devolverlo, cuánto tiempo tiene la tienda para reembolsarte y hasta cuándo te cubre la garantía legal. Ideal para los regalos de Black Friday, Navidad y Reyes.</p>
<div class="card"><div class="row"><div><label for="t">Dónde compraste</label><select id="t"><option value="o">Online, por teléfono o a distancia</option><option value="f">En tienda física</option><option value="x">Fuera del establecimiento (a domicilio, excursión…)</option></select></div>
<div><label for="g">Qué compraste</label><select id="g"><option value="n">Producto nuevo</option><option value="s">Producto de segunda mano</option><option value="d">Contenido o servicio digital</option></select></div>
<div><label for="a">Fecha de entrega o de compra</label><input id="a" type="date" data-today></div>
<div><label for="b">La tienda acepta devoluciones hasta (opcional)</label><input id="b" type="date"></div></div>
<p class="note">Si la tienda anuncia un plazo ampliado (muchas lo alargan en Navidad hasta finales de enero), ponlo en el último campo: ese compromiso también obliga al vendedor.</p>
<div class="res" id="r" aria-live="polite"></div></div>
<h2>Cuánto tiempo tienes para devolver una compra</h2><p>En las compras <b>online, por teléfono o fuera de la tienda</b>, la ley te da <b>14 días naturales</b> para desistir sin dar explicaciones (artículo 102 y siguientes de la Ley General para la Defensa de los Consumidores). Se cuentan desde el día en que recibes el producto, sin incluir ese día. Si la tienda no te informó de este derecho, el plazo se alarga <b>12 meses</b> más. Tras avisar de que desistes, tienes otros 14 días para enviar el producto, y la tienda debe devolverte el dinero, incluidos los gastos de envío estándar, en un máximo de 14 días desde tu aviso (puede esperar a recibir el producto o la prueba de que lo has enviado).</p>
<p>En una <b>tienda física</b> no hay obligación legal de aceptar devoluciones si el producto está bien: depende de la política de la tienda. Pero si la anuncia (en el ticket, en carteles o en su web), está obligada a cumplirla, también en rebajas, salvo que avise claramente de lo contrario.</p>
<p><b>Ejemplo:</b> si recibes un pedido el viernes 27 de noviembre de 2026, puedes desistir hasta el viernes 11 de diciembre. Si avisas ese día, tienes hasta el 25 de diciembre para enviarlo y la tienda debe reembolsarte como tarde también el 25 de diciembre. La garantía de ese producto nuevo dura hasta el 27 de noviembre de 2029.</p>
<h2>La garantía legal: 3 años</h2><table><tr><th>Producto</th><th>Garantía legal</th></tr><tr><td>Nuevo, comprado desde 2022</td><td>3 años desde la entrega</td></tr><tr><td>Segunda mano</td><td>Se puede pactar menos, pero nunca menos de 1 año</td></tr><tr><td>Contenido o servicio digital</td><td>2 años (o lo que dure el suministro)</td></tr></table>
<p>Si el producto falla en los <b>2 primeros años</b>, se presume que el defecto ya existía y no tienes que demostrarlo: la tienda debe repararlo o cambiarlo gratis y, si no es posible, rebajar el precio o devolverte el dinero. A partir del tercer año sigues cubierto, pero puede pedirte que acredites que el fallo es de origen. Además, el fabricante debe tener repuestos durante 10 años desde que deja de fabricar el producto. Fuente: Real Decreto-ley 7/2021 y portal del <a href="https://portal-cec.consumo.gob.es/es/informacion-general/temas-de-consumo/garantias" rel="noopener" target="_blank">Centro Europeo del Consumidor (Ministerio de Consumo)</a>.</p>
<p>¿Te ha tocado devolver un regalo de Reyes? Mira <a href="que-dia-de-la-semana.html">qué día de la semana cae</a> el último día del plazo, o calcula cualquier otro plazo con <a href="sumar-dias.html">sumar días a una fecha</a>.</p>""",
[("¿Cuántos días tengo para devolver una compra online?", "14 días naturales desde que recibes el producto, sin dar explicaciones. Si la tienda no te informó de ese derecho, el plazo se amplía 12 meses. Algunas tiendas dan más días por su cuenta, sobre todo en Navidad."),
 ("¿Una tienda física está obligada a devolverme el dinero?", "No, si el producto no tiene ningún defecto. Solo si la tienda lo ofrece en su política de devoluciones; si lo anuncia, debe cumplirlo. Si el producto está defectuoso, sí te cubre la garantía legal."),
 ("¿Cuánto dura la garantía de un producto en España?", "3 años para productos nuevos comprados desde el 1 de enero de 2022, 2 años para contenidos y servicios digitales y un mínimo de 1 año pactado para productos de segunda mano."),
 ("¿Desde cuándo se cuenta el plazo de devolución?", "Desde el día siguiente a la entrega del producto. Si el pedido llega en varios envíos, desde que recibes el último.")],
"Calculadora del plazo de devolución y la garantía",
DATEJS + """const add=(d,n)=>{const x=new Date(d);x.setDate(x.getDate()+n);return x;},addY=(d,n)=>{const x=new Date(d.getFullYear()+n,d.getMonth(),d.getDate());if(x.getDate()!=d.getDate())x.setDate(0);return x;};
const lab=d=>{const x=new Date(d);while(x.getDay()==0||x.getDay()==6)x.setDate(x.getDate()+1);return x;};
function fila(n,d,x){const f=diff(today,d);return '<tr><td>'+n+'</td><td><b>'+d.toLocaleDateString('es-ES',{weekday:'short',day:'numeric',month:'short',year:'numeric'})+'</b>'+(x?'<br><span class="note">'+x+'</span>':'')+'</td><td>'+(f<0?'vencido':f==0?'hoy':'faltan '+nf(f,0)+' días')+'</td></tr>';}
function calc(){const a=pd('a'),b=pd('b'),t=document.getElementById('t').value,g=document.getElementById('g').value;if(!a){show('r','Escribe la fecha de entrega o de compra.');return;}
let h='',R=[];if(t!='f'){const e=add(a,14),e2=lab(e),ok=diff(today,e)>=0;
h='Puedes devolverlo (desistir) hasta el:<b class="big">'+fmt(e)+'</b>'+(ok?'Te quedan <b>'+nf(diff(today,e),0)+' días</b> para avisar a la tienda.':'El plazo legal de 14 días ya ha pasado'+(b&&diff(today,b)>=0?', pero la tienda te deja devolverlo hasta el '+fmt(b)+'.':'.'));
if(e2-e)h+='<br>El día 14 cae en fin de semana: según las normas europeas de cómputo de plazos pasa al '+fmt(e2)+', pero para ir sobre seguro avisa antes.';
R.push(fila('Último día para desistir (14 días)',e,'Avisa por escrito: correo, formulario de la web o el modelo de desistimiento.'));
const base=ok?today:e;R.push(fila('Enviar el producto si desistes '+(ok?'hoy':'el último día'),add(base,14),'14 días desde que avisas.'));R.push(fila('Plazo máximo de reembolso',add(base,14),'14 días desde tu aviso, incluido el envío estándar.'));
R.push(fila('Si no te informaron del derecho a desistir',addY(e,1),'El plazo se amplía 12 meses.'));}
else h='En tienda física, la devolución depende de la política de la tienda.<b class="big">'+(b?'Hasta el '+fmt(b):'Mira el ticket')+'</b>'+(b?(diff(today,b)>=0?'Te quedan <b>'+nf(diff(today,b),0)+' días</b>.':'Ese plazo ya ha pasado.'):'Si no anuncia política de devoluciones, solo está obligada a responder por defectos (garantía).');
if(b&&t!='f')R.push(fila('Plazo que ofrece la tienda',b,'Compromiso comercial: también te obliga a cumplirlo a la tienda.'));if(b&&t=='f')R.push(fila('Plazo que ofrece la tienda',b,''));
if(g=='n'){R.push(fila('Fin de la presunción de defecto de origen',addY(a,2),'Hasta aquí no tienes que demostrar que el fallo es de fábrica.'));R.push(fila('Fin de la garantía legal (3 años)',addY(a,3),''));}
else if(g=='s')R.push(fila('Garantía mínima pactable (1 año)',addY(a,1),'Si no pactasteis nada por escrito, se aplican los 3 años.'));
else R.push(fila('Fin de la garantía (2 años)',addY(a,2),'O lo que dure el suministro, si es más.'));
show('r',h+'<table style="margin-top:12px;font-size:.92rem"><tr><th>Qué vence</th><th>Fecha</th><th>Cuándo</th></tr>'+R.join('')+'</table>');}
document.querySelectorAll('.card input,.card select').forEach(e=>e.addEventListener(e.tagName=='SELECT'?'change':'input',()=>calc()));
calc();"""))

# --- Cuánto paro me corresponde: duración según los días cotizados (art. 269 LGSS) y fecha de fin ---
S['tools'].insert(5, ("calcular-paro", "¿Cuánto paro me corresponde?", "Días de prestación por desempleo según lo cotizado en los últimos 6 años y fecha en que se acaba.", "Paro"))
S['aff']["calcular-paro"] = amz("libro entrevista de trabajo", "Libros para preparar entrevistas") + amz("agenda 2027", "Agendas 2027")
P.append(("calcular-paro", "¿Cuánto paro me corresponde? Calculadora de días y fecha de fin | CalculadoraDías",
"Calcula cuánto paro te corresponde según los días cotizados en los últimos 6 años (de 120 a 720 días), hasta qué fecha lo cobrarás y cuánto te falta para el siguiente tramo.",
"""<p class="lead">Pon lo que has trabajado en los últimos 6 años y el día en que empiezas a cobrar. Verás cuántos días de paro te corresponden, hasta qué fecha y cuánto te falta para el siguiente tramo.</p>
<div class="card"><div class="row"><div><label for="an">Años trabajados en los últimos 6 años</label><input id="an" inputmode="numeric" value="3"></div>
<div><label for="me">Meses (además de los años)</label><input id="me" inputmode="numeric" value="4"></div>
<div><label for="dc">O días cotizados exactos (opcional)</label><input id="dc" inputmode="numeric" value="" placeholder="Del informe de vida laboral"></div>
<div><label for="fi">Primer día de paro</label><input id="fi" type="date" data-today></div>
<div><label for="br">Base reguladora mensual (€, opcional)</label><input id="br" inputmode="decimal" value="" placeholder="Media de tus bases de cotización"></div></div>
<button onclick="calc()">Calcular mi paro</button><div class="res" id="r" aria-live="polite"></div></div>
<p class="note">Cuenta solo lo cotizado por desempleo en los 6 años anteriores (contratos por cuenta ajena) que no hayas usado ya para cobrar otro paro. Los días exactos los tienes en tu informe de vida laboral de la Seguridad Social. Resultado orientativo: el SEPE es quien reconoce la prestación.</p>
<h2>Tabla de duración del paro</h2><p>La duración de la prestación contributiva la fija el artículo 269 de la Ley General de la Seguridad Social según los días cotizados en los últimos seis años:</p>
<table><tr><th>Días cotizados</th><th>Días de paro</th><th>Meses</th></tr>
<tr><td>De 360 a 539</td><td>120</td><td>4</td></tr><tr><td>De 540 a 719</td><td>180</td><td>6</td></tr><tr><td>De 720 a 899</td><td>240</td><td>8</td></tr>
<tr><td>De 900 a 1.079</td><td>300</td><td>10</td></tr><tr><td>De 1.080 a 1.259</td><td>360</td><td>12</td></tr><tr><td>De 1.260 a 1.439</td><td>420</td><td>14</td></tr>
<tr><td>De 1.440 a 1.619</td><td>480</td><td>16</td></tr><tr><td>De 1.620 a 1.799</td><td>540</td><td>18</td></tr><tr><td>De 1.800 a 1.979</td><td>600</td><td>20</td></tr>
<tr><td>De 1.980 a 2.159</td><td>660</td><td>22</td></tr><tr><td>Desde 2.160</td><td>720</td><td>24 (máximo)</td></tr></table>
<p>En la práctica: por cada año cotizado tienes unos 4 meses de paro, hasta un máximo de 2 años de prestación con 6 años cotizados. Los días que superan el mínimo de tu tramo no dan más paro: con 539 días cotizados cobras lo mismo que con 360.</p>
<p><b>Ejemplo:</b> has trabajado 3 años y 4 meses en los últimos 6 años, unos 1.215 días. Estás en el tramo de 1.080 a 1.259 días: te corresponden <b>360 días de paro</b> (12 meses). Si empiezas a cobrar el 1 de diciembre de 2026, el último día de prestación es el 25 de noviembre de 2027. Con 45 días más cotizados habrías llegado al tramo de 420 días.</p>
<h2>Cuánto se cobra</h2><p>La cuantía se calcula sobre la <b>base reguladora</b>: la media de tus bases de cotización por desempleo de los últimos 180 días trabajados. Los primeros 180 días de paro cobras el <b>70 %</b> de esa base, y a partir del día 181 el porcentaje baja. Además, el SEPE aplica unos importes mínimos y máximos que dependen del IPREM y de si tienes hijos a cargo, y descuenta la cotización a la Seguridad Social y, si toca, el IRPF. Para el importe exacto usa el simulador del <a href="https://www.sepe.es/" rel="noopener" target="_blank">SEPE</a>.</p>
<h2>Plazos que no debes pasar</h2><ul><li>Tienes <b>15 días hábiles</b> desde el despido o el fin del contrato para pedir el paro sin perder días de prestación.</li><li>Si en el finiquito te pagan vacaciones no disfrutadas, el paro empieza a contar cuando terminan esos días.</li><li>Antes, inscríbete como demandante de empleo en el servicio de empleo de tu comunidad.</li></ul>
<p>Calcula también tu <a href="calcular-finiquito.html">finiquito</a> y la <a href="indemnizacion-despido.html">indemnización por despido</a>, o cuenta los <a href="dias-habiles.html">días hábiles</a> que te quedan para pedir el paro.</p>""",
[("¿Cuánto paro me corresponde por año trabajado?", "Unos 4 meses por cada año cotizado: con 1 año (360 días) cobras 120 días, con 2 años 240 días, con 3 años 360 días, y así hasta el máximo de 720 días (2 años) con 6 años o más cotizados."),
 ("¿Cuántos días tengo que haber trabajado para cobrar el paro?", "Al menos 360 días cotizados por desempleo en los 6 años anteriores, que no se hayan usado para otra prestación. Con menos, puede que tengas derecho al subsidio por desempleo: consúltalo en el SEPE."),
 ("¿Se pierden los días cotizados que sobran del tramo?", "No te dan más paro: la duración es la del tramo en el que caes. Por eso, si estás cerca del siguiente tramo, unos días más de trabajo pueden darte 2 meses más de prestación."),
 ("¿Cuándo tengo que pedir el paro?", "En los 15 días hábiles siguientes al despido o al fin del contrato. Si lo pides tarde, no lo pierdes, pero se descuentan de la prestación los días de retraso.")],
"¿Cuánto paro me corresponde?",
DATEJS + """const TR=[[360,120],[540,180],[720,240],[900,300],[1080,360],[1260,420],[1440,480],[1620,540],[1800,600],[1980,660],[2160,720]];
const fd=d=>d.toLocaleDateString('es-ES',{day:'numeric',month:'long',year:'numeric'});
function calc(){const dc=v('dc');let d=dc>0?Math.round(dc):Math.round(v('an')*365+v('me')*30);const fi=pd('fi')||today,br=v('br');
if(d>2190)d=2190;let k=-1;TR.forEach((t,i)=>{if(d>=t[0])k=i;});
if(k<0){show('r','Con <b>'+d+' días</b> cotizados aún no llegas a la prestación contributiva:<b class="big">Te faltan '+(360-d)+' días</b>Necesitas 360 días cotizados en los últimos 6 años. Mientras, pregunta en el SEPE si tienes derecho al subsidio por desempleo.');return;}
const p=TR[k][1],f=new Date(fi.getFullYear(),fi.getMonth(),fi.getDate()+p-1);
let h='Te corresponden:<b class="big">'+p+' días de paro ('+(p/30)+' meses)</b>Con '+d.toLocaleString('es-ES')+' días cotizados (tramo de '+TR[k][0].toLocaleString('es-ES')+(k<10?' a '+(TR[k+1][0]-1).toLocaleString('es-ES'):' o más')+')';
h+='<br>Cobrando desde el '+fd(fi)+', el último día de paro es el <b>'+fmt(f)+'</b>.';
if(k<10)h+='<br>Con <b>'+(TR[k+1][0]-d)+' días</b> más cotizados pasarías a '+TR[k+1][1]+' días de paro (2 meses más).';
if(br>0){const m=br*0.7,c=Math.min(180,p);h+='<br>Primeros '+c+' días: unos <b>'+eur(m)+' al mes</b> brutos (70 % de tu base reguladora), antes de aplicar los topes del SEPE.';}
show('r',h);}"""))

# --- Portada: accesos a lo más buscado en temporada (Navidad e invierno) ---
S['home_intro'] += '<nav class="share" aria-label="Lo más buscado estos días"><span>Lo más buscado estos días:</span><a href="premio-loteria-navidad.html">Lotería de Navidad</a><a href="puentes-2027.html">Puentes 2027</a><a href="calendario-laboral-2027.html">Calendario laboral 2027</a><a href="paga-extra-navidad.html">Paga extra</a><a href="cuantos-dias-faltan.html">Días para Navidad</a><a href="calculadora-vacaciones.html">Vacaciones que me quedan</a></nav>'

# --- Permiso por nacimiento 2026 (20 semanas desde el 26/11/2026, RDL 42/2026) ---
S['tools'].insert(3, ("permiso-nacimiento", "Permiso por nacimiento: fechas de tus 20 semanas", "Fin de las 6 semanas obligatorias, plazo de las semanas flexibles y de las semanas hasta los 8 años, con la ampliación de noviembre de 2026.", "Permiso nacimiento"))
S['aff']["permiso-nacimiento"] = amz("agenda bebe primer año", "Agendas del primer año del bebé") + amz("vigilabebes", "Vigilabebés") + amz("mochila portabebes ergonomica", "Mochilas portabebés")
P.append(("permiso-nacimiento", "Permiso por nacimiento 2026: calculadora de las 20 semanas | CalculadoraDías",
"Nuevo permiso por nacimiento de 20 semanas (34 monoparental) para nacidos desde el 26/11/2026: calcula el fin de las 6 obligatorias, los plazos y tu vuelta al trabajo.",
"""<p class="lead">Pon la fecha de nacimiento (o la prevista) y te mostramos cuántas semanas te corresponden, hasta qué día van las 6 obligatorias, cuándo vuelves al trabajo si las coges seguidas y hasta cuándo puedes usar las semanas flexibles.</p>
<div class="card"><div class="row"><div><label for="a">Fecha de nacimiento (o prevista)</label><input id="a" type="date" data-today></div>
<div><label for="q">¿Quién lo disfruta?</label><select id="q"><option value="o">Progenitor distinto de la madre biológica</option><option value="m">Madre biológica</option></select></div>
<div><label for="an">Semanas antes del parto (solo madre biológica)</label><select id="an"><option value="0">Ninguna</option><option value="1">1 semana</option><option value="2">2 semanas</option><option value="3">3 semanas</option><option value="4">4 semanas</option></select></div>
<div><label for="ex">Semanas extra (parto múltiple o discapacidad)</label><select id="ex"><option value="0">Ninguna</option><option value="1">1 semana (discapacidad o gemelos)</option><option value="2">2 semanas (trillizos, o gemelos con discapacidad)</option><option value="3">3 semanas</option></select></div></div>
<label class="chk"><input type="checkbox" id="mo"><span>Familia monoparental</span></label>
<button onclick="calc()">Calcular mi permiso</button><div class="res" id="r" aria-live="polite"></div></div>
<p class="note">Cálculo orientativo de los plazos que marca la ley. El día concreto en que empieza y termina lo fija la resolución del INSS a partir de lo que solicites.</p>
<h2>Cuántas semanas son desde noviembre de 2026</h2><p>El Consejo de Ministros aprobó el 24 de noviembre de 2026 ampliar el permiso por nacimiento y cuidado de menor de <b>19 a 20 semanas por progenitor</b>, y de 32 a 34 en las familias monoparentales (Real Decreto-ley 42/2026). La semana nueva se suma a las semanas flexibles que se pueden usar hasta que el niño cumpla 8 años. Se aplica a los hijos <b>nacidos a partir del 26 de noviembre de 2026</b>, y esa semana adicional se podrá solicitar desde el 1 de marzo de 2027.</p>
<table><tr><th>Tramo</th><th>Cada progenitor</th><th>Monoparental</th><th>Plazo</th></tr>
<tr><td>Obligatorias, a jornada completa</td><td>6 semanas</td><td>6 semanas</td><td>Justo después del parto</td></tr>
<tr><td>Resto hasta el año</td><td>11 semanas</td><td>22 semanas</td><td>Antes de que cumpla 12 meses</td></tr>
<tr><td>Flexibles hasta los 8 años</td><td>3 semanas</td><td>6 semanas</td><td>Antes de que cumpla 8 años</td></tr>
<tr><td><b>Total</b></td><td><b>20 semanas</b></td><td><b>34 semanas</b></td><td></td></tr></table>
<p class="note">Para nacidos entre el 31 de julio de 2025 y el 25 de noviembre de 2026 son 19 semanas (6 + 11 + 2; 32 en monoparentales: 6 + 22 + 4). Las 2 semanas hasta los 8 años (4 en monoparentales) también corresponden a los nacidos desde el 2 de agosto de 2024. La calculadora aplica el régimen que toca según la fecha que pongas. Fuente: <a href="https://www.lamoncloa.gob.es/serviciosdeprensa/notasprensa/inclusion/Paginas/2025/solicitud-permiso-nacimiento-y-cuidado-menor.aspx" rel="noopener" target="_blank">La Moncloa, 25/11/2026</a> y <a href="https://www.seg-social.es/" rel="noopener" target="_blank">Seguridad Social</a>. Al ser un real decreto-ley, el Congreso debe convalidarlo en los 30 días siguientes.</p>
<h2>Cómo se calculan las fechas</h2><p>Las <b>6 primeras semanas</b> se disfrutan seguidas y a jornada completa desde el día del parto: terminan el día anterior a cumplirse 42 días. Las <b>11 siguientes</b> se pueden coger justo después o repartir en periodos de semanas completas, a jornada completa o parcial si lo acuerdas con la empresa, pero siempre antes de que el bebé cumpla 12 meses. La madre biológica puede adelantar hasta <b>4 semanas antes de la fecha prevista del parto</b>; esas semanas salen de las 11 flexibles, no se suman.</p>
<p><b>Ejemplo:</b> un bebé nace el 10 de diciembre de 2026. Cada progenitor tiene 20 semanas. Las 6 obligatorias van del 10 de diciembre al 20 de enero de 2027. Si se encadenan las 11 siguientes, el permiso dura hasta el 7 de abril de 2027 y se vuelve al trabajo el 8 de abril. Las 3 semanas restantes se pueden pedir en cualquier momento hasta el 10 de diciembre de 2034.</p>
<h2>Cuánto se cobra y cómo se pide</h2><p>La Seguridad Social paga el <b>100 % de la base reguladora</b> durante las semanas del permiso, y la prestación está exenta de IRPF. Se solicita en <a href="https://sede.seg-social.gob.es/" rel="noopener" target="_blank">Tu Seguridad Social</a> con certificado digital o Cl@ve, por correo o con cita previa en el INSS. ¿Quieres saber en qué semana de embarazo estás o la fecha probable de parto? Usa la <a href="calculadora-embarazo.html">calculadora de embarazo</a>. Para planificar el resto del año, mira tus <a href="calculadora-vacaciones.html">días de vacaciones</a> (se pueden encadenar con el permiso) y el <a href="calendario-laboral-2027.html">calendario laboral 2027</a>.</p>""",
[("¿Cuántas semanas de baja por nacimiento hay en 2026?", "Para los hijos nacidos desde el 26 de noviembre de 2026, 20 semanas por progenitor (34 en familias monoparentales): 6 obligatorias tras el parto, 11 hasta que cumpla un año y 3 flexibles hasta los 8 años. Para nacidos entre el 31 de julio de 2025 y el 25 de noviembre de 2026, 19 semanas."),
 ("¿Las 20 semanas se aplican a bebés nacidos antes del 26 de noviembre?", "No. Según el Gobierno, la nueva semana es para hijos nacidos a partir del 26 de noviembre de 2026. Los nacidos antes mantienen 19 semanas (17 hasta el año y 2 hasta los 8 años) si nacieron desde el 31 de julio de 2025."),
 ("¿Cuándo vuelvo al trabajo si cojo el permiso seguido?", "Con 17 semanas seguidas desde el parto (6 obligatorias y 11 voluntarias), al día siguiente de cumplirse 119 días. Pon la fecha de nacimiento en la calculadora y te dice el día exacto."),
 ("¿Puede la madre empezar el permiso antes del parto?", "Sí, la madre biológica puede adelantar hasta 4 semanas antes de la fecha prevista del parto. Esas semanas se descuentan de las 11 que no son obligatorias, así que el permiso total no aumenta.")],
"Calculadora del permiso por nacimiento",
DATEJS + """const addD=(d,n)=>{const x=new Date(d);x.setDate(x.getDate()+n);return x;},addY=(d,n)=>{const x=new Date(d.getFullYear()+n,d.getMonth(),d.getDate());if(x.getDate()!=d.getDate())x.setDate(0);return x;};
const fc=d=>d.toLocaleDateString('es-ES',{day:'numeric',month:'long',year:'numeric'});
function calc(){const p=pd('a');if(!p){show('r','Escribe la fecha de nacimiento.');return;}
const mo=document.getElementById('mo').checked,mb=document.getElementById('q').value=='m',an=mb?+document.getElementById('an').value:0,ex=+document.getElementById('ex').value;
document.getElementById('an').disabled=!mb;
const k=iso(p);let y1,y8,reg;
if(k>='2026-11-26'){y1=mo?28:17;y8=mo?6:3;reg='nacimientos desde el 26/11/2026 (RDL 42/2026)';}
else if(k>='2025-07-31'){y1=mo?28:17;y8=mo?4:2;reg='nacimientos del 31/07/2025 al 25/11/2026';}
else if(k>='2024-08-02'){show('r','Para nacimientos entre el 2 de agosto de 2024 y el 30 de julio de 2025, el permiso hasta el año era de 16 semanas y ya habrá terminado. Te quedan <b>'+(mo?4:2)+' semanas</b> flexibles que puedes pedir desde el 1 de enero de 2026 y usar hasta el <b>'+fmt(addY(p,8))+'</b>, día en que cumple 8 años.');return;}
else{show('r','Para nacimientos anteriores al 2 de agosto de 2024 no hay semanas pendientes de este permiso. Revisa la fecha.');return;}
y1+=ex;const tot=y1+y8,ini=addD(p,-7*an),ob=addD(p,41),fin=addD(ini,7*y1-1),ret=addD(fin,1),hoy=new Date();hoy.setHours(0,0,0,0);
let h='Te corresponden:<b class="big">'+tot+' semanas</b>'+(mo?'Familia monoparental · ':'')+'Régimen de '+reg+'.';
h+='<table style="margin-top:12px;font-size:.92rem"><tr><th>Tramo</th><th>Semanas</th><th>Fechas</th></tr>';
if(an)h+='<tr><td>Antes del parto</td><td>'+an+'</td><td>Desde el '+fc(ini)+'</td></tr>';
h+='<tr><td>Obligatorias tras el parto</td><td>6</td><td>Del '+fc(p)+' al <b>'+fc(ob)+'</b></td></tr>';
h+='<tr><td>Resto hasta el año</td><td>'+(y1-6-an)+'</td><td>Antes del <b>'+fc(addY(p,1))+'</b></td></tr>';
h+='<tr><td>Flexibles hasta los 8 años</td><td>'+y8+'</td><td>Antes del <b>'+fc(addY(p,8))+'</b>'+(k>='2026-11-26'?' (la nueva se pide desde el 1/3/2027)':'')+'</td></tr></table>';
h+='Si encadenas las '+y1+' semanas del primer año desde el '+fc(ini)+', el permiso termina el <b>'+fmt(fin)+'</b> y vuelves al trabajo el <b>'+fmt(ret)+'</b>.';
if(fin<hoy)h+='<br>Según esas fechas, el tramo del primer año ya habría terminado si lo cogiste seguido.';
else if(p>hoy)h+='<br>Faltan '+diff(hoy,p)+' días para la fecha prevista.';
show('r',h);}
document.querySelectorAll('.card input,.card select').forEach(e=>e.addEventListener(e.tagName=='SELECT'||e.type=='checkbox'?'change':'input',()=>calc()));
(function(){const d=new Date();d.setDate(d.getDate()+14);document.getElementById('a').value=iso(d);})();calc();"""))

# --- Hora de amanecer y anochecer por ciudad (algoritmo solar de la NOAA, hora oficial de España con cambio de hora) ---
CIUD = [("A Coruña",43.362,-8.411),("Albacete",38.994,-1.858),("Alicante",38.345,-0.481),("Almería",36.834,-2.464),("Ávila",40.656,-4.681),("Badajoz",38.879,-6.970),
("Barcelona",41.385,2.173),("Bilbao",43.263,-2.935),("Burgos",42.344,-3.697),("Cáceres",39.475,-6.372),("Cádiz",36.527,-6.288),("Castellón de la Plana",39.986,-0.051),
("Ceuta",35.889,-5.320),("Ciudad Real",38.985,-3.927),("Córdoba",37.888,-4.779),("Cuenca",40.070,-2.137),("Gijón",43.532,-5.661),("Girona",41.979,2.821),("Granada",37.177,-3.599),
("Guadalajara",40.633,-3.167),("Huelva",37.261,-6.945),("Huesca",42.136,-0.409),("Ibiza",38.909,1.433),("Jaén",37.779,-3.785),("Las Palmas de Gran Canaria",28.124,-15.430,1),
("León",42.599,-5.567),("Lleida",41.617,0.620),("Logroño",42.465,-2.445),("Lugo",43.012,-7.556),("Madrid",40.417,-3.704),("Málaga",36.721,-4.421),("Melilla",35.292,-2.938),
("Murcia",37.992,-1.131),("Ourense",42.336,-7.864),("Oviedo",43.362,-5.849),("Palencia",42.010,-4.533),("Palma",39.570,2.650),("Pamplona",42.812,-1.646),("Pontevedra",42.431,-8.645),
("Salamanca",40.970,-5.663),("San Sebastián",43.318,-1.981),("Santa Cruz de Tenerife",28.464,-16.251,1),("Santander",43.462,-3.810),("Santiago de Compostela",42.878,-8.544),
("Segovia",40.942,-4.108),("Sevilla",37.389,-5.984),("Soria",41.764,-2.465),("Tarragona",41.119,1.245),("Teruel",40.345,-1.106),("Toledo",39.863,-4.027),("Valencia",39.470,-0.376),
("Valladolid",41.652,-4.725),("Vigo",42.240,-8.720),("Vitoria",42.847,-2.672),("Zamora",41.504,-5.745),("Zaragoza",41.649,-0.889)]
_copt = "".join(f'<option value="{c[1]},{c[2]},{c[3] if len(c)>3 else 0}"{" selected" if c[0]=="Madrid" else ""}>{c[0]}</option>' for c in CIUD)
S['tools'].insert(4, ("hora-amanecer-anochecer", "¿A qué hora amanece y anochece?", "Salida y puesta del sol en tu ciudad cualquier día, horas de luz y cuándo empiezan a alargarse los días.", "Amanecer"))
S['aff']["hora-amanecer-anochecer"] = amz("lampara despertador luz amanecer", "Despertadores con luz de amanecer") + amz("lampara luz dia invierno 10000 lux", "Lámparas de luz de día") + amz("linterna frontal led recargable", "Linternas frontales")
P.append(("hora-amanecer-anochecer", "¿A qué hora anochece hoy? Hora de amanecer y anochecer en tu ciudad | CalculadoraDías",
"Hora de salida y puesta del sol hoy o cualquier día en 56 ciudades de España (con Canarias y el cambio de hora), horas de luz, el día más corto y cuándo empieza a anochecer más tarde.",
"""<p class="lead">Elige tu ciudad y una fecha: calculamos a qué hora sale y se pone el sol (hora oficial, con el cambio de hora ya aplicado), cuántas horas de luz hay y cuánto cambian respecto a la víspera.</p>
<div class="card"><div class="row"><div><label for="c">Ciudad</label><select id="c">""" + _copt + """</select></div>
<div><label for="a">Fecha</label><input id="a" type="date" data-today></div></div>
<button onclick="calc()">Ver amanecer y anochecer</button><div class="res" id="r" aria-live="polite"></div></div>
<div id="tb"></div>
<p class="note">Cálculo astronómico con el algoritmo de la NOAA (Administración Nacional Oceánica y Atmosférica de EE. UU.) para el centro de cada ciudad, a nivel del mar y con la refracción atmosférica estándar. La diferencia con los datos oficiales del <a href="https://astronomia.ign.es/" rel="noopener" target="_blank">Observatorio Astronómico Nacional (IGN)</a> suele ser de uno o dos minutos; las montañas del horizonte pueden adelantar el ocaso real.</p>
<h2>Por qué anochece tan pronto en diciembre</h2><p>El día más corto del año es el del <b>solsticio de invierno, el 21 de diciembre</b>: en Madrid hay unas 9 horas y 17 minutos de luz, frente a más de 15 horas en junio. Pero el sol <b>no se pone más pronto el día 21</b>: por la ecuación del tiempo (la órbita de la Tierra es una elipse y su eje está inclinado), las puestas de sol más tempranas llegan hacia el 10 de diciembre y los amaneceres más tardíos, hacia el 4 de enero. Por eso, a mediados de diciembre ya empieza a anochecer unos segundos más tarde cada día, aunque las mañanas sigan oscureciéndose hasta Reyes. La tabla de arriba lo calcula para tu ciudad.</p>
<h2>Cómo influye el huso horario</h2><p>Toda la península, Baleares, Ceuta y Melilla usan la hora de Europa central (UTC+1 en invierno y UTC+2 en verano), aunque casi todo el territorio está al oeste del meridiano de Greenwich. Por eso en España amanece y anochece más tarde que en países a la misma latitud: en Galicia el sol se pone en diciembre unos 35 minutos después que en Cataluña. Canarias tiene una hora menos (UTC+0 en invierno), y su cercanía al ecuador hace que la duración del día cambie mucho menos a lo largo del año.</p>
<table><tr><th>21 de diciembre de 2026</th><th>Amanecer</th><th>Anochecer</th><th>Horas de luz</th></tr>
<tr><td>A Coruña</td><td>9:03</td><td>18:00</td><td>8 h 58 min</td></tr><tr><td>Madrid</td><td>8:34</td><td>17:51</td><td>9 h 17 min</td></tr><tr><td>Barcelona</td><td>8:14</td><td>17:25</td><td>9 h 11 min</td></tr><tr><td>Sevilla</td><td>8:34</td><td>18:09</td><td>9 h 35 min</td></tr><tr><td>Las Palmas (hora canaria)</td><td>7:49</td><td>18:10</td><td>10 h 21 min</td></tr></table>
<p>¿Planeas un viaje en coche para las fiestas? Con estas horas sabrás cuánta luz te queda; calcula también los <a href="cuantos-dias-faltan.html">días que faltan para Navidad</a>, los <a href="puentes-2027.html">puentes de 2027</a> o la <a href="semana-del-ano.html">semana del año</a> en la que estamos.</p>""",
[("¿Cuál es el día más corto del año en España?", "El del solsticio de invierno, el 21 de diciembre en 2026. En Madrid tiene unas 9 horas y 17 minutos de luz, casi 6 horas menos que el 21 de junio."),
 ("¿Cuándo empieza a anochecer más tarde?", "Antes que el solsticio: la puesta de sol más temprana del año llega hacia el 10 de diciembre en la península (entre el 9 y el 11 según la ciudad). Desde entonces anochece un poco más tarde cada día, aunque los amaneceres siguen retrasándose hasta el 3-5 de enero."),
 ("¿A qué hora anochece en Navidad?", "En Madrid, hacia las 17:53 el 25 de diciembre; en Barcelona, hacia las 17:27; en Sevilla, hacia las 18:11; y en A Coruña, hacia las 18:02. Elige tu ciudad y la fecha en la calculadora para verlo exacto."),
 ("¿Cuándo es el próximo cambio de hora?", "El último domingo de marzo, el 28 de marzo de 2027: a las 2:00 serán las 3:00 y anochecerá una hora más tarde. La calculadora aplica el cambio de hora automáticamente.")],
"¿A qué hora amanece y anochece?",
DATEJS + """function lsun(y,m){const d=new Date(Date.UTC(y,m,0));return d.getUTCDate()-d.getUTCDay();}
function off(y,m,d,can){const t=Date.UTC(y,m-1,d,12),a=Date.UTC(y,2,lsun(y,3),1),b=Date.UTC(y,9,lsun(y,10),1);return (can?0:60)+((t>=a&&t<b)?60:0);}
function sun(lat,lon,y,m,d){const n=Math.round((Date.UTC(y,m-1,d)-Date.UTC(y,0,1))/864e5)+1,g=2*Math.PI/365*(n-1),
eq=229.18*(0.000075+0.001868*Math.cos(g)-0.032077*Math.sin(g)-0.014615*Math.cos(2*g)-0.040849*Math.sin(2*g)),
de=0.006918-0.399912*Math.cos(g)+0.070257*Math.sin(g)-0.006758*Math.cos(2*g)+0.000907*Math.sin(2*g)-0.002697*Math.cos(3*g)+0.00148*Math.sin(3*g),
r=Math.PI/180,c=Math.cos(90.833*r)/(Math.cos(lat*r)*Math.cos(de))-Math.tan(lat*r)*Math.tan(de),ha=Math.acos(Math.max(-1,Math.min(1,c)))/r;
return [720-4*(lon+ha)-eq,720-4*lon-eq,720-4*(lon-ha)-eq];}
function hm(x){x=Math.round(x);return Math.floor(x/60)+':'+String(x%60).padStart(2,'0');}
function du(x){x=Math.round(x);return Math.floor(x/60)+' h '+String(x%60).padStart(2,'0')+' min';}
function loc(c,y,m,d){const o=off(y,m,d,c[2]),s=sun(c[0],c[1],y,m,d);return [s[0]+o,s[1]+o,s[2]+o,s[2]-s[0]];}
function fe(t){const d=new Date(t);return d.getUTCDate()+' de '+['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'][d.getUTCMonth()];}
function calc(){const a=pd('a');if(!a)return;const c=document.getElementById('c').value.split(',').map(Number),nm=document.getElementById('c').selectedOptions[0].text;
const y=a.getFullYear(),m=a.getMonth()+1,d=a.getDate(),L=loc(c,y,m,d),p=new Date(y,m-1,d-1),P=loc(c,p.getFullYear(),p.getMonth()+1,p.getDate()),dl=Math.round(L[3]-P[3]);
let h='En '+nm+' el '+fmt(a)+':<b class="big">Amanece '+hm(L[0])+' · Anochece '+hm(L[2])+'</b>Horas de luz: <b>'+du(L[3])+'</b> ('+(dl>0?dl+' min más':dl<0?(-dl)+' min menos':'casi igual')+' que el día anterior) · Mediodía solar: '+hm(L[1])+(c[2]?' (hora canaria)':'');
show('r',h);
const SO={2025:[5,20,11,21],2026:[5,21,11,21],2027:[5,21,11,22],2028:[5,20,11,21]};let mn=[1e9,0],mx=[0,0],ss=[1e9,0],sr=[0,0];for(let i=0;i<366;i++){const t=Date.UTC(y,0,1)+i*864e5,q=new Date(t);if(q.getUTCFullYear()!==y)break;const Q=loc(c,y,q.getUTCMonth()+1,q.getUTCDate());
if(Q[3]<mn[0])mn=[Q[3],t];if(Q[3]>mx[0])mx=[Q[3],t];const mo=q.getUTCMonth();if(mo>9&&Q[2]-off(y,mo+1,q.getUTCDate(),c[2])<ss[0])ss=[Q[2]-off(y,mo+1,q.getUTCDate(),c[2]),t];if(mo<2&&Q[0]>sr[0])sr=[Q[0],t];}
if(SO[y]){mx=[0,Date.UTC(y,SO[y][0],SO[y][1])];mn=[0,Date.UTC(y,SO[y][2],SO[y][3])];mx[0]=loc(c,y,SO[y][0]+1,SO[y][1])[3];mn[0]=loc(c,y,SO[y][2]+1,SO[y][3])[3];}
const S1=loc(c,y,(new Date(ss[1])).getUTCMonth()+1,(new Date(ss[1])).getUTCDate()),R1=loc(c,y,(new Date(sr[1])).getUTCMonth()+1,(new Date(sr[1])).getUTCDate());
document.getElementById('tb').innerHTML='<h2>'+nm+' en '+y+'</h2><table><tr><th>Dato</th><th>Fecha</th><th>Valor</th></tr>'+
'<tr><td>Día más corto (solsticio de invierno)</td><td>'+fe(mn[1])+'</td><td>'+du(mn[0])+' de luz</td></tr><tr><td>Día más largo (solsticio de verano)</td><td>'+fe(mx[1])+'</td><td>'+du(mx[0])+' de luz</td></tr>'+
'<tr><td>Puesta de sol más temprana (final de año)</td><td>'+fe(ss[1])+'</td><td>'+hm(S1[2])+'</td></tr><tr><td>Amanecer más tardío (principio de año)</td><td>'+fe(sr[1])+'</td><td>'+hm(R1[0])+'</td></tr></table>';}
document.querySelectorAll('.card input,.card select').forEach(x=>x.addEventListener('change',()=>calc()));"""))

# --- Mejoras de páginas existentes (27/11/2026) ---
def _set(slug, i, val):
    for k, t in enumerate(P):
        if t[0] == slug:
            t = list(t); t[i] = val(t[i]) if callable(val) else val; P[k] = tuple(t); return
    raise KeyError(slug)
def _add(slug, old, new):
    def f(b):
        assert old in b, (slug, old); return b.replace(old, new, 1)
    _set(slug, 3, f)

# Semana del año: calendario de semanas del año elegido, 2026 con 53 semanas, Excel y ejemplos
_set("semana-del-ano", 1, "Semana del año: ¿en qué semana estamos hoy? Calendario de semanas 2026 y 2027 | CalculadoraDías")
_set("semana-del-ano", 2, "Mira en qué número de semana estamos hoy (ISO 8601, la de los calendarios en España) y el calendario completo de semanas de 2026 y 2027 con el lunes y el domingo de cada una.")
_set("semana-del-ano", 5, "¿En qué semana del año estamos?")
_set("semana-del-ano", 3, """<p class="lead">Número de semana según la norma ISO 8601, la que usan los calendarios, las agendas y las empresas en España y en casi toda Europa. Elige cualquier fecha y verás su semana y el calendario de semanas de todo el año.</p>
<div class="card"><label for="a">Fecha</label><input id="a" type="date" data-today><button onclick="calc()">Ver semana</button><div class="res" id="r" aria-live="polite"></div></div>
<div id="tb"></div>
<h2>Cómo funciona la semana ISO</h2><p>Las semanas empiezan en <b>lunes</b> y la <b>semana 1</b> es la que contiene el primer jueves del año (o, lo que es lo mismo, la que contiene el 4 de enero). Por eso los primeros días de enero pueden pertenecer a la última semana del año anterior, y algunos años tienen <b>53 semanas</b>: los que empiezan en jueves y los bisiestos que empiezan en miércoles.</p>
<table><tr><th>Año</th><th>Semanas</th><th>Semana 1 empieza</th><th>Última semana termina</th></tr>
<tr><td>2026</td><td>53</td><td>lunes 29 de diciembre de 2025</td><td>domingo 3 de enero de 2027</td></tr>
<tr><td>2027</td><td>52</td><td>lunes 4 de enero de 2027</td><td>domingo 2 de enero de 2028</td></tr></table>
<p><b>Ejemplo:</b> el 1 de enero de 2027 es viernes. La semana que lo contiene tiene su jueves el 31 de diciembre de 2026, así que es la <b>semana 53 de 2026</b>. La semana 1 de 2027 empieza el lunes 4 de enero.</p>
<h2>Semana del año en Excel, Google Sheets y el móvil</h2><ul><li><b>Excel:</b> usa <code>=ISO.NUM.DE.SEMANA(A1)</code>. La función <code>NUM.DE.SEMANA</code> empieza por defecto en domingo y cuenta como semana 1 la del 1 de enero, así que puede dar un número distinto.</li><li><b>Google Sheets:</b> <code>=ISOWEEKNUM(A1)</code> (o <code>=ISO.NUM.DE.SEMANA(A1)</code> con la hoja en español).</li><li><b>Calendario del móvil:</b> en Google Calendar y en el de iPhone puedes activar «Mostrar número de semana» en los ajustes.</li></ul>
<p>Para planificar por semanas también te sirven los <a href="dias-habiles.html">días hábiles entre dos fechas</a>, el <a href="calendario-laboral-2027.html">calendario laboral 2027</a> con los festivos de tu comunidad o <a href="sumar-dias.html">sumar días a una fecha</a>. Y si quieres saber cuánta luz te queda por la tarde, mira <a href="hora-amanecer-anochecer.html">a qué hora anochece hoy</a>.</p>""")
_set("semana-del-ano", 4, [("¿En qué semana estamos hoy?", "La calculadora muestra arriba la semana de hoy en cuanto abres la página, con el lunes y el domingo en que empieza y termina. El 27 de noviembre de 2026, por ejemplo, es la semana 48."),
 ("¿Cuántas semanas tiene 2026?", "53 semanas ISO, porque 2026 empezó en jueves. La semana 53 va del lunes 28 de diciembre de 2026 al domingo 3 de enero de 2027."),
 ("¿Cuántas semanas tiene 2027?", "52. La semana 1 de 2027 empieza el lunes 4 de enero y la semana 52 termina el domingo 2 de enero de 2028."),
 ("¿Por qué Excel me da otro número?", "La función NUM.DE.SEMANA de Excel por defecto empieza en domingo y cuenta como semana 1 la que contiene el 1 de enero. Usa ISO.NUM.DE.SEMANA para obtener el mismo resultado que aquí.")])
_set("semana-del-ano", 6, lambda js: js.replace("show('r','Semana:<b class=\"big\">'+w+' de '+y+'</b>Del '+fmt(l)+' al '+fmt(s));}calc();",
 """show('r','Semana:<b class="big">'+w+' de '+y+'</b>Del '+fmt(l)+' al '+fmt(s));tabla(y,w);}
function tabla(y,cw){const j4=new Date(y,0,4),m=new Date(j4);m.setDate(j4.getDate()-((j4.getDay()||7)-1));const o={day:'numeric',month:'short'};let h='',n=0;
for(let d=new Date(m);;d.setDate(d.getDate()+7)){const [w,yy]=wk(d);if(yy!==y)break;n++;const e=new Date(d);e.setDate(d.getDate()+6);
h+='<tr'+(w===cw?' style="font-weight:700"':'')+'><td>'+w+'</td><td>'+d.toLocaleDateString('es-ES',o)+(d.getFullYear()!==y?' '+d.getFullYear():'')+'</td><td>'+e.toLocaleDateString('es-ES',o)+(e.getFullYear()!==y?' '+e.getFullYear():'')+'</td></tr>';}
document.getElementById('tb').innerHTML='<details><summary><b>Calendario de semanas de '+y+' ('+n+' semanas)</b></summary><table><tr><th>Semana</th><th>Lunes</th><th>Domingo</th></tr>'+h+'</table></details>';}
document.getElementById('a').addEventListener('change',()=>calc());calc();"""))

# Enlaces internos a la nueva herramienta de amanecer y anochecer
_add("cuantos-dias-faltan", "</p>", " ¿Y a qué hora se hará de noche ese día? Míralo en la calculadora de <a href=\"hora-amanecer-anochecer.html\">hora de amanecer y anochecer</a>.</p>")
_add("puentes-2027", "</p>", " Para aprovechar las tardes de tus escapadas, consulta <a href=\"hora-amanecer-anochecer.html\">a qué hora anochece</a> en tu destino.</p>")
S['home_intro'] = S['home_intro'].replace('<a href="paga-extra-navidad.html">Paga extra</a>', '<a href="hora-amanecer-anochecer.html">Hora de anochecer</a>')

# --- Nueva (27/11/2026, 13:23): cuánto cobro de baja: incapacidad temporal por enfermedad común o accidente, por tramos de días y por meses ---
S['tools'].insert(5, ("cuanto-cobro-de-baja", "¿Cuánto cobro de baja?", "Lo que cobras de baja médica por enfermedad o accidente: 60 % y 75 % por tramos de días, quién paga y cuánto en cada nómina.", "Baja médica"))
S['aff']["cuanto-cobro-de-baja"] = amz("estatuto de los trabajadores 2026", "Estatuto de los Trabajadores") + amz("agenda 2027 dia por pagina", "Agendas 2027")
P.append(("cuanto-cobro-de-baja", "¿Cuánto cobro de baja? Calculadora de la baja médica por días | CalculadoraDías",
"Calcula cuánto cobras de baja por enfermedad común o accidente: 60 % de la base reguladora del día 4 al 20 y 75 % desde el día 21, quién paga cada tramo y cuánto te llega en cada nómina.",
"""<p class="lead">Pon tu sueldo, el día en que empezó la baja y cuántos días dura (o la fecha de alta). Sabrás cuánto cobras en total, en cada tramo y en la nómina de cada mes, y quién te lo paga.</p>
<div class="card"><div class="row"><div><label for="ti">Tipo de baja</label><select id="ti"><option value="c">Enfermedad común o accidente no laboral</option><option value="l">Accidente de trabajo o enfermedad profesional</option></select></div>
<div><label for="sb">Sueldo bruto mensual (€)</label><input id="sb" inputmode="decimal" value="1800"></div>
<div><label for="np">Número de pagas</label><select id="np"><option value="14">14 (dos pagas extra)</option><option value="12">12 o pagas prorrateadas</option><option value="15">15</option></select></div>
<div><label for="bc">O base de cotización del mes anterior (€, opcional)</label><input id="bc" inputmode="decimal" value="" placeholder="Viene en tu nómina"></div>
<div><label for="fi">Primer día de baja</label><input id="fi" type="date" data-today></div>
<div><label for="nd">Días de baja</label><input id="nd" inputmode="numeric" value="30"></div>
<div><label for="fa">O fecha de alta (opcional)</label><input id="fa" type="date"></div>
<div><label for="cv">Complemento de tu convenio</label><select id="cv"><option value="0">Ninguno</option><option value="100">La empresa completa hasta el 100 % del sueldo</option></select></div></div>
<button onclick="calc()">Calcular lo que cobro</button><div class="res" id="r" aria-live="polite"></div></div>
<p class="note">Importes brutos: de la prestación se descuentan el IRPF y tus cotizaciones como en una nómina normal. Si pones la fecha de alta, contamos hasta el día anterior (el día del alta ya se trabaja).</p>
<h2>Cuánto se cobra de baja</h2><p>La prestación por incapacidad temporal no se calcula sobre el sueldo neto, sino sobre la <b>base reguladora</b>: la base de cotización del mes anterior a la baja dividida entre 30 (si cobras por meses). Esa base incluye la parte proporcional de las pagas extra, por eso con 14 pagas es mayor que tu sueldo mensual: 1.800 € × 14 ÷ 12 = 2.100 €.</p>
<table><tr><th>Días de baja</th><th>Enfermedad común o accidente no laboral</th><th>Accidente de trabajo o enfermedad profesional</th></tr>
<tr><td>Día 1 a 3</td><td>Nada (salvo mejora del convenio)</td><td>Día 1: sueldo íntegro (lo paga la empresa). Desde el día 2: 75 %</td></tr>
<tr><td>Día 4 a 15</td><td>60 % · lo paga la empresa</td><td>75 % · mutua o INSS</td></tr>
<tr><td>Día 16 a 20</td><td>60 % · INSS o mutua</td><td>75 %</td></tr>
<tr><td>Día 21 en adelante</td><td>75 % · INSS o mutua</td><td>75 %</td></tr></table>
<p>Aunque una parte la pague la Seguridad Social o la mutua, normalmente te llega todo en la <b>nómina</b>: la empresa lo adelanta (pago delegado) y luego lo descuenta de sus cotizaciones. La baja puede durar hasta <b>365 días</b>, prorrogables otros 180.</p>
<p><b>Ejemplo:</b> sueldo de 1.800 € en 14 pagas y 30 días de baja por enfermedad común. Base reguladora diaria: 2.100 ÷ 30 = 70 €. Los días 1 a 3 no se cobran; del 4 al 20 (17 días) cobras el 60 %, 42 € al día: 714 €; del 21 al 30 (10 días), el 75 %, 52,50 € al día: 525 €. En total, <b>1.239 € brutos</b> por esos 30 días, frente a los 2.100 € que habrías cotizado: unos 860 € menos. De ellos, la empresa paga los días 4 a 15 (504 €) y el INSS o la mutua el resto (735 €).</p>
<h2>Requisitos y detalles</h2><ul><li>Para la baja por <b>enfermedad común</b> necesitas haber cotizado al menos 180 días en los últimos 5 años. Para accidente (laboral o no) y enfermedad profesional no se pide cotización previa.</li><li>Muchos <b>convenios colectivos</b> mejoran la prestación: algunos pagan el 100 % desde el primer día y otros solo a partir de cierto día. Mira el tuyo.</li><li>Las <b>vacaciones</b> que coinciden con una baja no se pierden: se disfrutan después del alta. Calcula las que te corresponden con la <a href="calculadora-vacaciones.html">calculadora de vacaciones</a>.</li><li>Si la baja te pilla en el <b>paro</b>, cobras la prestación por desempleo; mira <a href="calcular-paro.html">cuánto paro te corresponde</a>. Y para contar los días exactos entre dos fechas, usa <a href="dias-entre-fechas.html">días entre fechas</a>.</li></ul>""",
[("¿Cuánto se cobra de baja por enfermedad común?", "Nada los tres primeros días (salvo que tu convenio lo mejore), el 60 % de la base reguladora del día 4 al 20 y el 75 % desde el día 21. La base reguladora diaria es la base de cotización del mes anterior dividida entre 30."),
 ("¿Quién paga la baja, la empresa o la Seguridad Social?", "En la baja por enfermedad común la empresa paga a su cargo del día 4 al 15, y desde el día 16 la Seguridad Social o la mutua. Aun así, lo normal es que la empresa te lo abone todo en la nómina y luego se lo descuente en sus cotizaciones."),
 ("¿Cuánto se cobra de baja por accidente laboral?", "El día del accidente se cobra el sueldo completo y, desde el día siguiente, el 75 % de la base reguladora, que en este caso incluye también la media de horas extra del año anterior. No hay días sin cobrar ni se exige cotización previa."),
 ("¿Se cobran las pagas extra estando de baja?", "La prestación ya incluye la parte proporcional de las pagas extra, porque la base de cotización las lleva prorrateadas. Si tu convenio no dice otra cosa, la empresa puede descontar de la paga extra el tiempo de baja; muchos convenios lo prohíben.")],
"¿Cuánto cobro de baja?",
DATEJS + """const fdm=d=>d.toLocaleDateString('es-ES',{month:'long',year:'numeric'});
function calc(){const lab=document.getElementById('ti').value==='l',np=+document.getElementById('np').value,sb=v('sb'),bc=v('bc')>0?v('bc'):sb*np/12,fi=pd('fi')||today,fa=pd('fa'),cv=+document.getElementById('cv').value;
let n=Math.round(v('nd'));if(fa){n=diff(fi,fa);if(n<1){show('r','La fecha de alta tiene que ser posterior al primer día de baja.');return;}}
if(bc<=0||n<1){show('r','Escribe tu sueldo y los días de baja.');return;}if(n>545)n=545;
const bd=bc/30;let tot=0,emp=0,tr=[0,0,0,0],dt=[0,0,0,0],mes={},orden=[];
for(let k=1;k<=n;k++){let p,t;if(lab){if(k===1){p=1;t=0;}else{p=0.75;t=3;}}else if(k<=3){p=0;t=0;}else if(k<=20){p=0.6;t=k<=15?1:2;}else{p=0.75;t=3;}
const a=bd*p;tot+=a;tr[t]+=a;dt[t]++;if(!lab&&k>=4&&k<=15)emp+=a;if(lab&&k===1)emp+=a;
const d=new Date(fi.getFullYear(),fi.getMonth(),fi.getDate()+k-1),key=d.getFullYear()*12+d.getMonth();if(!(key in mes)){mes[key]=[0,d];orden.push(key);}mes[key][0]+=a;}
const fin=new Date(fi.getFullYear(),fi.getMonth(),fi.getDate()+n-1),sueldo=bd*n;
let h='Cobras por '+n+' días de baja:<b class="big">'+eur(tot)+' brutos</b>Base reguladora: '+eur(bc)+' al mes ('+eur(bd)+' al día). Del '+fmt(fi)+' al '+fmt(fin)+'.';
if(lab)h+='<br>Día 1 (sueldo íntegro): <b>'+eur(tr[0])+'</b> · Desde el día 2 al 75 %: <b>'+eur(tr[3])+'</b> ('+dt[3]+' días a '+eur(bd*0.75)+').';
else{h+='<br>Días 1 a 3: <b>0 €</b>'+(n>3?' · Días 4 a '+Math.min(n,20)+' al 60 %: <b>'+eur(tr[1]+tr[2])+'</b> ('+(dt[1]+dt[2])+' días a '+eur(bd*0.6)+')':'')+(n>20?' · Desde el día 21 al 75 %: <b>'+eur(tr[3])+'</b> ('+dt[3]+' días a '+eur(bd*0.75)+')':'')+'.';
h+='<br>Paga la empresa: <b>'+eur(emp)+'</b> · Paga el INSS o la mutua: <b>'+eur(tot-emp)+'</b> (normalmente todo te llega en la nómina).';}
if(cv===100)h+='<br>Con el complemento de tu convenio hasta el 100 % cobrarías <b>'+eur(sueldo)+'</b>: la empresa añade '+eur(sueldo-tot)+'.';
else h+='<br>Frente a tu base de cotización de esos días ('+eur(sueldo)+'), dejas de cobrar unos <b>'+eur(sueldo-tot)+'</b>.';
if(orden.length>1)h+='<br>Por nóminas: '+orden.map(k=>fdm(mes[k][1])+' <b>'+eur(mes[k][0])+'</b>').join(' · ')+'.';
show('r',h);}
calc();"""))
for _k, _t in enumerate(P):
    if _t[0] in ("calcular-finiquito", "calcular-paro", "calculadora-vacaciones"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿Estás de baja médica? Calcula <a href="cuanto-cobro-de-baja.html">cuánto cobras de baja</a> por enfermedad o accidente, día a día y en cada nómina.</p>'
        P[_k] = tuple(_l)

# --- Mejora (27/11/2026, 13:23): título y descripción del finiquito con lo que más se busca ---
for _k, _t in enumerate(P):
    if _t[0] == "calcular-finiquito":
        _l = list(_t)
        _l[1] = "Calcular finiquito 2026: vacaciones no disfrutadas, pagas extra y días del mes | CalculadoraDías"
        _l[2] = "Calcula tu finiquito al irte de la empresa o si te despiden: días trabajados del último mes, vacaciones no disfrutadas, parte proporcional de las pagas extra y descuento por no avisar con 15 días. Con tus fechas exactas."
        P[_k] = tuple(_l)
S['home_intro'] = S['home_intro'].replace('<a href="permiso-nacimiento.html">Permiso por nacimiento</a>', '<a href="paga-extra-navidad.html">Paga extra de Navidad</a>', 1)

# --- Nueva (27/11/2026, 21:23): plazos procesales (judiciales) en días hábiles: sábados, domingos, festivos, agosto y 24 dic-6 ene inhábiles (arts. 182-183 LOPJ, 130.2, 133 y 135.5 LEC) ---
S['tools'].insert(3, ("plazos-procesales", "Calculadora de plazos procesales", "Vencimiento de un plazo judicial sin agosto ni la Navidad (24 dic-6 ene), con el día de gracia.", "Plazos judiciales"))
S['aff']["plazos-procesales"] = amz("ley de enjuiciamiento civil 2026", "Ley de Enjuiciamiento Civil") + amz("agenda abogados 2027", "Agendas jurídicas 2027")
P.append(("plazos-procesales", "Calculadora de plazos procesales: días hábiles judiciales con agosto y Navidad | CalculadoraDías",
"Calcula cuándo vence un plazo judicial en días hábiles: sin sábados, domingos, festivos, agosto ni del 24 de diciembre al 6 de enero. Con el día de gracia hasta las 15:00 y el detalle de cada día descontado.",
"""<p class="lead">Pon la fecha en que se tiene por hecha la notificación y los días del plazo. Verás el último día para presentar el escrito, el día de gracia y qué días se han descontado: fines de semana, festivos, agosto y el periodo de Navidad.</p>
<div class="card"><div class="row"><div><label for="a">Fecha de la notificación</label><input id="a" type="date" data-today></div>
<div><label for="n">Plazo (días hábiles)</label><input id="n" inputmode="numeric" value="20"></div></div>
<label for="j">Tipo de procedimiento</label><select id="j"><option value="g">Civil, contencioso-administrativo, penal o social ordinario</option><option value="u">Urgente: en lo social, despido, vacaciones, conflicto colectivo, derechos fundamentales y demás modalidades habilitadas</option></select>""" + FEST + """
<button onclick="calc()">Calcular vencimiento</button><div class="res" id="r" aria-live="polite"></div></div>
<p class="note">Orientativo. Comprueba siempre el cómputo con la ley procesal aplicable a tu caso y los festivos de tu partido judicial; si dudas, consulta con tu abogado o procurador.</p>
<h2>Qué días son inhábiles en los juzgados</h2><p>Según la Ley Orgánica del Poder Judicial (arts. 182 y 183) son inhábiles a efectos procesales:</p><ul><li>Los <b>sábados y domingos</b>.</li><li>Los <b>festivos nacionales</b> y los festivos laborales de la <b>comunidad autónoma o localidad</b> del juzgado (añádelos en la casilla de arriba).</li><li>Todo el mes de <b>agosto</b>.</li><li>Todos los días <b>del 24 de diciembre al 6 de enero</b>, ambos incluidos, desde la reforma de diciembre de 2022.</li></ul>
<p>Agosto y la Navidad son inhábiles salvo para las actuaciones que las leyes procesales declaran urgentes. En la jurisdicción social siguen siendo hábiles, entre otras, las modalidades de despido, extinción del contrato, movilidad geográfica, modificación sustancial, vacaciones, materia electoral, conflictos colectivos, impugnación de convenios y tutela de derechos fundamentales: para ellas elige «urgente». En penal, la instrucción de las causas se hace todos los días del año, pero eso no amplía los plazos de las partes para presentar escritos.</p>
<h2>Cómo se cuenta un plazo procesal</h2><ol><li>El plazo empieza a correr <b>el día siguiente</b> a la notificación (art. 133.1 LEC).</li><li>En los plazos por días <b>se saltan los inhábiles</b> (art. 133.2 LEC): solo se cuentan los días hábiles.</li><li>El último día del plazo termina a las 24:00, y además el escrito se puede presentar <b>hasta las 15:00 del día hábil siguiente</b> (día de gracia, art. 135.5 LEC).</li></ol>
<p><b>Ejemplo:</b> una sentencia notificada el viernes 27 de noviembre de 2026 con 20 días hábiles para recurrir. Se cuentan desde el lunes 30; se descuentan los fines de semana, el 8 de diciembre (Inmaculada Concepción) y todo el periodo del 24 de diciembre al 6 de enero. El plazo vence el <b>lunes 11 de enero de 2027</b> y el día de gracia llega hasta las 15:00 del martes 12 de enero. Sin la Navidad inhábil, habría vencido el 29 de diciembre.</p>
<p>Las notificaciones electrónicas (LexNET) se entienden hechas cuando accedes a su contenido; si pasan tres días sin acceder, se tienen por hechas igualmente (art. 162.2 LEC). En los plazos administrativos ante la Administración (Ley 39/2015) las reglas son distintas: agosto y la Navidad sí son hábiles. Para esos usa la <a href="dias-habiles.html">calculadora de días hábiles</a>, y para plazos en días naturales, <a href="sumar-dias.html">sumar días a una fecha</a>.</p>""",
[("¿Es inhábil la Navidad a efectos procesales?", "Sí. Desde diciembre de 2022, todos los días del 24 de diciembre al 6 de enero, ambos inclusive, son inhábiles para las actuaciones judiciales (art. 183 LOPJ y art. 130.2 LEC), salvo las urgentes. Los plazos se paran el 23 de diciembre y siguen corriendo el 7 de enero si es hábil."),
 ("¿Cuenta agosto para los plazos judiciales?", "No. Agosto es inhábil para todas las actuaciones judiciales salvo las que las leyes procesales declaran urgentes (por ejemplo, en lo social, el despido o las vacaciones). En cambio, en los plazos administrativos ante la Administración agosto sí cuenta."),
 ("¿Hasta qué hora puedo presentar un escrito el último día del plazo?", "El plazo vence a las 24:00 del último día, y además la ley permite presentarlo hasta las 15:00 del día hábil siguiente al vencimiento (día de gracia del art. 135.5 LEC)."),
 ("¿Cuántos días tengo para demandar por despido?", "20 días hábiles desde el día siguiente al despido, y es un plazo de caducidad: no se interrumpe. Los sábados, domingos y festivos no cuentan, pero agosto y la Navidad sí, porque el despido es un procedimiento urgente. Elige «urgente» en la calculadora.")],
"Calculadora de plazos procesales",
DATEJS + """function inh(d,u,h){const g=d.getDay();if(g==0||g==6)return 'fin de semana';if(h.has(iso(d)))return 'festivo';if(!u){const m=d.getMonth(),x=d.getDate();if(m==7)return 'agosto';if((m==11&&x>=24)||(m==0&&x<=6))return 'Navidad (24 dic-6 ene)';}return '';}
function calc(){const a=pd('a');if(!a){show('r','Elige la fecha de la notificación.');return;}const n=Math.round(v('n'));if(n<1||n>400){show('r','Escribe un plazo de 1 a 400 días hábiles.');return;}
const u=document.getElementById('j').value=='u',h=hol(),cnt={};let d=new Date(a),c=0,f=null;
while(c<n){d.setDate(d.getDate()+1);const r=inh(d,u,h);if(r){cnt[r]=(cnt[r]||0)+1;continue;}c++;if(!f)f=new Date(d);}
const g=new Date(d);do{g.setDate(g.getDate()+1);}while(inh(g,u,h));
const ex=Object.keys(cnt).map(k=>cnt[k]+' por '+k).join(', ');
let t='Último día del plazo:<b class="big">'+fmt(d)+'</b>Día de gracia: hasta las <b>15:00 del '+fmt(g)+'</b><br>Primer día del plazo: '+fmt(f)+' · '+diff(a,d)+' días naturales desde la notificación'+(ex?'<br>Días descontados: '+ex:'');
if(inh(a,u,h))t+='<br>La notificación cae en día inhábil: el plazo empieza a contar el primer día hábil siguiente.';
if(d.getFullYear()>2027)t+='<br>El plazo llega a 2028: añade los festivos de ese año en la casilla de festivos.';
show('r',t);}
calc();"""))
for _k, _t in enumerate(P):
    if _t[0] in ("dias-habiles", "sumar-dias", "indemnizacion-despido"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿Es un plazo judicial? En los juzgados agosto y del 24 de diciembre al 6 de enero son inhábiles: calcula el vencimiento con la <a href="plazos-procesales.html">calculadora de plazos procesales</a>, con el día de gracia incluido.</p>'
        P[_k] = tuple(_l)

# --- Mejora (27/11/2026, 21:23): sumar días a una fecha con resultado al cargar, tabla rápida de plazos, ejemplo, más FAQ y título con la búsqueda principal ---
for _k, _t in enumerate(P):
    if _t[0] == "sumar-dias":
        _l = list(_t)
        _l[1] = "Sumar días a una fecha: qué día será dentro de 30, 60 o 90 días | CalculadoraDías"
        _l[2] = "Suma o resta días a una fecha y te mostramos qué día será (o fue) con el día de la semana: dentro de 15, 30, 60 o 90 días naturales o hábiles, sin festivos. Para plazos, devoluciones, contratos y recetas."
        _l[3] = _l[3].replace('<p class="lead">Calcula la fecha de vencimiento de un plazo sumando o restando días naturales o hábiles.</p>',
            '<p class="lead">Pon una fecha y cuántos días quieres sumar o restar. Calculamos qué día será con el día de la semana, en días naturales o en días hábiles (sin fines de semana ni festivos), y una tabla con los plazos más usados.</p>', 1)
        _l[3] = _l[3] + """<h2>Días naturales o hábiles</h2><p>Los <b>días naturales</b> son todos los del calendario, incluidos fines de semana y festivos: así se cuentan, por ejemplo, los 14 días para devolver una compra online o los plazos de muchos contratos. Los <b>días hábiles</b> son de lunes a viernes sin festivos: así se cuentan los plazos administrativos (Ley 39/2015) y los judiciales, en los que además agosto y del 24 de diciembre al 6 de enero no cuentan.</p>
<p><b>Ejemplo:</b> desde el viernes 27 de noviembre de 2026, 30 días naturales llevan al <b>domingo 27 de diciembre de 2026</b>. Los mismos 30 días contados como hábiles, sin fines de semana ni festivos nacionales (8 y 25 de diciembre y 1 y 6 de enero), llevan al <b>jueves 14 de enero de 2027</b>.</p>
<h2>Plazos más habituales</h2><table><tr><th>Plazo</th><th>Cómo se cuenta</th></tr><tr><td>Devolver una compra a distancia</td><td>14 días naturales desde que recibes el producto</td></tr><tr><td>Recurso de alzada o reposición</td><td>1 mes, de fecha a fecha</td></tr><tr><td>Alegaciones en un procedimiento administrativo</td><td>10 o 15 días hábiles</td></tr><tr><td>Demanda por despido</td><td>20 días hábiles</td></tr><tr><td>Garantía de un producto nuevo</td><td>3 años desde la entrega (mira el <a href="plazo-devolucion-garantia.html">plazo de devolución y garantía</a>)</td></tr></table>"""
        _l[4] = list(_l[4]) + [("¿Qué día será dentro de 90 días?", "Depende de la fecha de inicio: pon la fecha, 90 días y «sumar». Como referencia, 90 días naturales son unos 3 meses menos 1 o 2 días; contando solo días hábiles, son más de 4 meses."),
                               ("¿Se cuenta el primer día al sumar días?", "No. Al sumar días, la fecha de inicio es el día 0 y el primer día que cuenta es el siguiente. En los plazos legales, el cómputo empieza el día siguiente a la notificación o publicación."),
                               ("¿Qué pasa si el plazo termina en sábado o festivo?", "En los plazos administrativos y judiciales se pasa al siguiente día hábil. En un plazo de días naturales de un contrato privado depende de lo que diga el contrato.")]
        _l[6] = _l[6] + """
function tab(){const a=pd('a');if(!a)return;let h='<table><tr><th>Desde '+a.toLocaleDateString('es-ES')+'</th><th>Naturales</th><th>Hábiles</th></tr>';const hs=hol();
[7,15,30,60,90,180].forEach(n=>{const x=new Date(a);x.setDate(x.getDate()+n);const y=new Date(a);let c=0;while(c<n){y.setDate(y.getDate()+1);const g=y.getDay();if(g==0||g==6||hs.has(iso(y)))continue;c++;}
h+='<tr><td>+'+n+' días</td><td>'+x.toLocaleDateString('es-ES',{weekday:'short',day:'numeric',month:'short',year:'numeric'})+'</td><td>'+y.toLocaleDateString('es-ES',{weekday:'short',day:'numeric',month:'short',year:'numeric'})+'</td></tr>';});
document.getElementById('r').insertAdjacentHTML('beforeend',h+'</table>');}
const _c0=calc;calc=function(){_c0();tab();};calc();"""
        P[_k] = tuple(_l)

# --- Nueva (28/11/2026, 6:23): antigüedad en la empresa en años, meses y días, trienios/quinquenios/sexenios cumplidos, fecha del próximo e importe del plus (art. 25 ET) ---
S['tools'].insert(6, ("calcular-antiguedad-laboral", "Calcular antigüedad en la empresa y trienios", "Años, meses y días que llevas en la empresa, trienios o quinquenios cumplidos, cuándo cobras el siguiente y cuánto suma.", "Antigüedad y trienios"))
S['aff']["calcular-antiguedad-laboral"] = amz("estatuto de los trabajadores 2026", "Estatuto de los Trabajadores") + amz("archivador documentos", "Archivadores para nóminas y contratos")
P.append(("calcular-antiguedad-laboral", "Calcular antigüedad en la empresa y trienios: años, meses y días | CalculadoraDías",
"Calcula tu antigüedad laboral en años, meses y días desde la fecha de alta, cuántos trienios, quinquenios o sexenios llevas, cuándo cumples el siguiente y cuánto cobras de plus de antigüedad al mes y al año.",
"""<p class="lead">Pon la fecha en que entraste en la empresa. Sabrás cuánto tiempo llevas en años, meses y días, cuántos trienios (o quinquenios, o sexenios) tienes cumplidos, en qué fecha llega el siguiente y, si sabes lo que paga tu convenio por cada uno, cuánto suma al mes y al año.</p>
<div class="card"><div class="row"><div><label for="a">Fecha de alta en la empresa</label><input id="a" type="date" value="2017-03-15"></div>
<div><label for="b">Calcular a fecha de</label><input id="b" type="date" data-today></div>
<div><label for="pe">Tu convenio paga por</label><select id="pe"><option value="3">Trienios (cada 3 años)</option><option value="5">Quinquenios (cada 5 años)</option><option value="6">Sexenios (cada 6 años)</option><option value="2">Bienios (cada 2 años)</option><option value="4">Cuatrienios (cada 4 años)</option></select></div>
<div><label for="im">Importe de cada uno al mes (€, opcional)</label><input id="im" inputmode="decimal" value="30"></div>
<div><label for="pg">Pagas al año que lo incluyen</label><input id="pg" inputmode="numeric" value="14"></div>
<div><label for="mx">Máximo de periodos del convenio (0 = sin tope)</label><input id="mx" inputmode="numeric" value="0"></div>
<div><label for="ex">Días que no cuentan (excedencia voluntaria, huecos entre contratos)</label><input id="ex" inputmode="numeric" value="0"></div></div>
<button onclick="calc()">Calcular antigüedad</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>Cómo se calcula la antigüedad</h2><p>La antigüedad se cuenta <b>desde el día de alta en la empresa</b> hasta hoy (o hasta la fecha que elijas), de fecha a fecha: del 15 de marzo de 2017 al 15 de marzo de 2026 son 9 años exactos. Se cuenta también el periodo de prueba y, si cambias de empresa por una subrogación o una venta del negocio, la nueva empresa respeta tu antigüedad (artículo 44 del Estatuto de los Trabajadores).</p>
<p>El <b>plus de antigüedad</b> no es obligatorio por ley: el artículo 25 del Estatuto de los Trabajadores dice que la promoción económica es la que fije el <b>convenio colectivo o tu contrato</b>. Por eso unos convenios pagan trienios, otros quinquenios o sexenios, unos fijan una cantidad por cada uno y otros un porcentaje del salario base, y algunos lo congelaron hace años. El importe aparece en tu nómina como «antigüedad» y se cobra desde el mes en que cumples el periodo, salvo que el convenio diga otra cosa (algunos lo pagan desde el mes siguiente o desde el 1 de enero).</p>
<p><b>Ejemplo:</b> si entraste el 15 de marzo de 2017, el 28 de noviembre de 2026 llevas <b>9 años, 8 meses y 13 días</b>. Tienes 3 trienios (cumplidos el 15 de marzo de 2020, 2023 y 2026) y el cuarto llega el <b>15 de marzo de 2029</b>. Si tu convenio paga 30 € por trienio, cobras 90 € al mes de antigüedad: 1.260 € al año en 14 pagas.</p>
<h2>Qué periodos cuentan y cuáles no</h2><table><tr><th>Situación</th><th>¿Cuenta para la antigüedad?</th></tr>
<tr><td>Periodo de prueba</td><td>Sí</td></tr><tr><td>Baja por enfermedad o accidente, permiso por nacimiento, vacaciones</td><td>Sí</td></tr>
<tr><td>Excedencia por cuidado de hijos o familiares</td><td>Sí (art. 46.3 ET)</td></tr><tr><td>Excedencia forzosa (cargo público o sindical)</td><td>Sí</td></tr>
<tr><td>Excedencia voluntaria</td><td>No</td></tr><tr><td>Contratos temporales seguidos en la misma empresa</td><td>Normalmente sí, si los huecos entre contratos son cortos (los tribunales hablan de «unidad esencial del vínculo»)</td></tr>
<tr><td>Cambio de empresa por subrogación o traspaso</td><td>Sí (art. 44 ET)</td></tr></table>
<p class="note">Si tienes periodos que no cuentan, escribe el total de días en la casilla «días que no cuentan» y la calculadora retrasa la fecha de cada trienio. Revisa lo que dice tu convenio: es el que manda.</p>
<p>La antigüedad también sirve para calcular la <a href="indemnizacion-despido.html">indemnización por despido</a> y entra en el <a href="calcular-finiquito.html">finiquito</a>. Si solo quieres saber el tiempo exacto entre dos fechas, usa <a href="dias-entre-fechas.html">días entre dos fechas</a>.</p>""",
[("¿Cómo se calcula la antigüedad en una empresa?", "Se cuenta de fecha a fecha desde el día de alta hasta hoy. Incluye el periodo de prueba, las bajas, los permisos y las excedencias por cuidado de familiares; no cuenta la excedencia voluntaria. Si encadenaste contratos temporales con huecos cortos, normalmente cuenta desde el primero."),
 ("¿Cuánto se cobra por trienio?", "Depende del convenio colectivo: no hay un importe fijado por ley. Unos convenios pagan una cantidad fija por trienio (a menudo entre 15 y 60 € al mes) y otros un porcentaje del salario base, normalmente en 14 pagas. Mira la tabla salarial de tu convenio o la línea «antigüedad» de tu nómina."),
 ("¿Desde cuándo se cobra un trienio nuevo?", "Por lo general, desde el mes en que se cumple. Algunos convenios lo pagan desde el mes siguiente o desde el 1 de enero del año siguiente: revisa el artículo de antigüedad de tu convenio."),
 ("¿Es obligatorio pagar la antigüedad?", "Solo si lo dice tu convenio colectivo o tu contrato (artículo 25 del Estatuto de los Trabajadores). Si tu convenio no lo recoge, la empresa no está obligada a pagar un plus de antigüedad, aunque la antigüedad sigue contando para la indemnización por despido.")],
"Calcular antigüedad en la empresa y trienios",
DATEJS + """function addY(d,n){const x=new Date(d.getFullYear()+n,d.getMonth(),1),dm=new Date(x.getFullYear(),x.getMonth()+1,0).getDate();x.setDate(Math.min(d.getDate(),dm));return x;}
function ymd(a,b){let y=b.getFullYear()-a.getFullYear(),m=b.getMonth()-a.getMonth(),d=b.getDate()-a.getDate();if(d<0){m--;d+=new Date(b.getFullYear(),b.getMonth(),0).getDate();}if(m<0){y--;m+=12;}return [y,m,d];}
const pl=(n,s,p)=>n+' '+(n==1?s:p);
function calc(){const a0=pd('a'),b=pd('b');if(!a0||!b){show('r','Pon la fecha de alta.');return;}if(b<a0){show('r','La fecha de alta es posterior a la fecha de cálculo.');return;}
const ex=Math.max(0,Math.round(v('ex'))),a=new Date(a0);a.setDate(a.getDate()+ex);const pe=+document.getElementById('pe').value,im=v('im'),pg=v('pg')||14,mx=Math.max(0,Math.round(v('mx')));
const nm={2:['bienio','bienios'],3:['trienio','trienios'],4:['cuatrienio','cuatrienios'],5:['quinquenio','quinquenios'],6:['sexenio','sexenios']}[pe];
if(b<a){show('r','Con '+ex+' días que no cuentan, todavía no tienes antigüedad computable.');return;}
const [y,m,d]=ymd(a,b);let n=Math.floor(y/pe);const tope=mx>0&&n>=mx;if(mx>0)n=Math.min(n,mx);
let h='Antigüedad:<b class="big">'+pl(y,'año','años')+', '+pl(m,'mes','meses')+' y '+pl(d,'día','días')+'</b>'+nf(diff(a,b),0)+' días en total'+(ex?' (descontados '+ex+' días que no cuentan)':'')+' · '+nf(diff(a,b)/365,2).replace('.',',')+' años con decimales';
h+='<br>'+nm[1].charAt(0).toUpperCase()+nm[1].slice(1)+' cumplidos: <b>'+n+'</b>';
const nx=addY(a,(Math.floor(y/pe)+1)*pe);if(!tope)h+=' · El siguiente '+nm[0]+' llega el <b>'+fmt(nx)+'</b> (faltan '+nf(diff(b,nx),0)+' días)';else h+=' · Has llegado al máximo de tu convenio';
if(im>0)h+='<br>Plus de antigüedad: <b>'+eur(n*im)+' al mes</b> · '+eur(n*im*pg)+' al año en '+pg+' pagas'+(!tope?' · Con el siguiente: '+eur((n+1)*im)+' al mes':'');
const L=Math.min(n+2,(mx>0?mx:99));if(L>0){h+='<table><tr><th>'+nm[0].charAt(0).toUpperCase()+nm[0].slice(1)+'</th><th>Fecha</th><th>Estado</th></tr>';for(let i=1;i<=L;i++){const f=addY(a,i*pe);h+='<tr><td>'+i+'.º</td><td>'+f.toLocaleDateString('es-ES')+'</td><td>'+(f<=b?'Cumplido':'Pendiente')+'</td></tr>';}h+='</table>';}
show('r',h);}
calc();"""))
for _k, _t in enumerate(P):
    if _t[0] in ("indemnizacion-despido", "calcular-finiquito", "dias-entre-fechas"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿Cuánto tiempo llevas exactamente en la empresa? Calcula tu antigüedad en años, meses y días y los trienios que tienes con la calculadora de <a href="calcular-antiguedad-laboral.html">antigüedad en la empresa y trienios</a>.</p>'
        P[_k] = tuple(_l)

# --- Mejora (28/11/2026, 6:23): días hábiles con resultado al cargar, título con la búsqueda principal, tabla de días hábiles de cada mes de 2027 y más FAQ ---
for _k, _t in enumerate(P):
    if _t[0] == "dias-habiles":
        _l = list(_t)
        _l[1] = "Calcular días hábiles entre dos fechas: días laborables sin festivos | CalculadoraDías"
        _l[2] = "Cuenta los días hábiles y laborables entre dos fechas sin sábados, domingos ni festivos nacionales de 2026 y 2027, y añade los de tu comunidad. Con los días hábiles de cada mes de 2027 y cómo se cuentan los plazos administrativos."
        _l[3] = _l[3].replace('<p class="lead">Calcula los días laborables entre dos fechas, ambas incluidas, quitando fines de semana y festivos.</p>',
            '<p class="lead">Pon dos fechas y verás cuántos días hábiles (laborables) hay entre ellas, ambas incluidas, sin sábados, domingos ni festivos nacionales. Añade los festivos de tu comunidad o tu municipio para afinar el resultado.</p>', 1)
        _l[3] = _l[3].replace('<div class="res" id="r"></div></div>', '<div class="res" id="r" aria-live="polite"></div></div>', 1)
        _l[3] = _l[3] + """<h2>Días hábiles de cada mes de 2027</h2><p>Días de lunes a viernes de cada mes de 2027 y los que quedan quitando los festivos nacionales que caen entre semana. Si en tu comunidad hay otros festivos (Jueves Santo, el día de la comunidad, los locales), réstalos o añádelos en la calculadora.</p>
<table><tr><th>Mes de 2027</th><th>Lunes a viernes</th><th>Días hábiles</th><th>Festivos nacionales entre semana</th></tr>
<tr><td>Enero</td><td>21</td><td><b>19</b></td><td>1 y 6</td></tr><tr><td>Febrero</td><td>20</td><td><b>20</b></td><td>—</td></tr><tr><td>Marzo</td><td>23</td><td><b>22</b></td><td>26 (Viernes Santo)</td></tr><tr><td>Abril</td><td>22</td><td><b>22</b></td><td>—</td></tr><tr><td>Mayo</td><td>21</td><td><b>21</b></td><td>— (el 1 cae en sábado)</td></tr><tr><td>Junio</td><td>22</td><td><b>22</b></td><td>—</td></tr><tr><td>Julio</td><td>22</td><td><b>22</b></td><td>—</td></tr><tr><td>Agosto</td><td>22</td><td><b>22</b></td><td>— (el 15 cae en domingo)</td></tr><tr><td>Septiembre</td><td>22</td><td><b>22</b></td><td>—</td></tr><tr><td>Octubre</td><td>21</td><td><b>20</b></td><td>12</td></tr><tr><td>Noviembre</td><td>22</td><td><b>21</b></td><td>1</td></tr><tr><td>Diciembre</td><td>23</td><td><b>21</b></td><td>6 y 8 (el 25 cae en sábado)</td></tr>
<tr><td><b>Todo 2027</b></td><td>261</td><td><b>254</b></td><td>7</td></tr></table>
<p class="note">Festivos nacionales comunes a toda España en 2027. El Jueves Santo (25 de marzo) es festivo en la mayoría de comunidades, pero no en todas; los de tu comunidad están en el <a href="calendario-laboral-2027.html">calendario laboral 2027</a>.</p>
<h2>Días hábiles, laborables y naturales</h2><p>Los <b>días naturales</b> son todos los del calendario. Los <b>días hábiles</b>, en los plazos de la Administración, son de lunes a viernes que no sean festivos: el sábado es inhábil desde la Ley 39/2015. Los <b>días laborables</b> son los que se trabaja según tu convenio: en comercio u hostelería, por ejemplo, el sábado suele serlo. Para tus vacaciones, mira qué días cuenta tu convenio con la <a href="calculadora-vacaciones.html">calculadora de vacaciones</a>.</p>"""
        _l[4] = list(_l[4]) + [("¿Cuántos días laborables tiene 2027?", "2027 tiene 261 días de lunes a viernes. Quitando los 7 festivos nacionales que caen entre semana (1 y 6 de enero, Viernes Santo, 12 de octubre, 1 de noviembre y 6 y 8 de diciembre), quedan 254 días hábiles, menos los festivos autonómicos y locales de cada zona."),
                               ("¿Se cuentan el primer y el último día?", "En esta calculadora sí: cuenta los días hábiles entre las dos fechas, ambas incluidas. En un plazo administrativo, en cambio, el primer día que cuenta es el siguiente a la notificación: para eso usa la calculadora de sumar días hábiles.")]
        _l[6] = _l[6] + "\ncalc();"
        P[_k] = tuple(_l)

# --- Horas de trabajo en 2027: días laborables y jornada anual por comunidad (usa FEST27 del BOE-A-2026-21254) ---
S['tools'].insert(2, ("horas-trabajo-2027", "Horas de trabajo en 2027", "Días laborables y horas que trabajas en 2027 según tu comunidad, tu jornada y tus vacaciones.", "Horas 2027"))
S['aff']["horas-trabajo-2027"] = amz("calendario pared 2027", "Calendarios 2027") + amz("agenda 2027 semana vista", "Agendas 2027 semana vista")
_opts3 = "".join(f'<option value="{c}"{" selected" if c=="MD" else ""}>{n}</option>' for c, n in CCAA)
_lab27 = []
for _c, _n in CCAA:
    _ds = set(d for d, _x, cs in FEST27 if _c in cs.split())
    _wd = sum(1 for d in _ds if datetime.date.fromisoformat(d).weekday() < 5)
    _lab27.append((_n, 261 - _wd))
_tab27 = "".join(f"<tr><td>{n}</td><td>{l}</td><td>{l-2}</td><td>{(l-2-22)*8:,}".replace(",", ".") + " h</td></tr>" for n, l in _lab27)
P.append(("horas-trabajo-2027", "¿Cuántas horas se trabajan en 2027? Días laborables por comunidad | CalculadoraDías",
"Calcula cuántos días laborables tiene 2027 en tu comunidad y cuántas horas trabajarás en el año y en cada mes según tu jornada semanal, tus festivos locales y tus vacaciones. Festivos oficiales del BOE.",
"""<p class="lead">Elige tu comunidad, tu jornada semanal y los días de vacaciones. Te mostramos cuántos días laborables tiene 2027 para ti, cuántas horas trabajarás en todo el año y en cada mes, y lo comparamos con el máximo legal de 40 horas semanales.</p>
<div class="card"><div class="row"><div><label for="cc">Comunidad autónoma</label><select id="cc">""" + _opts3 + """</select></div>
<div><label for="hs">Horas a la semana</label><input id="hs" inputmode="decimal" value="40"></div>
<div><label for="ds">Días que trabajas a la semana</label><select id="ds"><option value="5">5 días (lunes a viernes)</option><option value="6">6 días (lunes a sábado)</option></select></div>
<div><label for="fl">Festivos locales entre semana</label><input id="fl" inputmode="numeric" value="2"></div>
<div><label for="va">Días laborables de vacaciones</label><input id="va" inputmode="numeric" value="22"></div>
<div><label for="cv">Jornada anual de tu convenio (horas, opcional)</label><input id="cv" inputmode="numeric" placeholder="p. ej. 1752"></div></div>
<button onclick="calc()">Calcular horas de 2027</button><div class="res" id="r" aria-live="polite"></div></div>
<p class="note">Los festivos nacionales y autonómicos son los de la relación oficial publicada en el BOE (Resolución de 8 de octubre de 2026). Cada municipio fija además 2 festivos locales: búscalos en el boletín de tu provincia o en tu ayuntamiento. En Canarias hay que sumar el festivo de tu isla.</p>
<h2>Cómo se calcula</h2><p><b>Días laborables</b> = días de lunes a viernes de 2027 (261, o 312 si trabajas también los sábados) − festivos nacionales y de tu comunidad que caen en esos días − festivos locales. <b>Horas al año</b> = (días laborables − vacaciones) × horas por día, donde las horas por día son tu jornada semanal dividida entre los días que trabajas. Con 40 horas de lunes a viernes, 8 horas al día.</p>
<p><b>Ejemplo:</b> en la Comunidad de Madrid, 2027 tiene 261 días de lunes a viernes y 10 festivos que caen entre semana (2 de los 12 festivos de la comunidad caen en sábado: el 1 de mayo y el 25 de diciembre). Quedan 251 días; con 2 festivos locales, 249. Restando 22 días laborables de vacaciones (el equivalente a los 30 días naturales del Estatuto de los Trabajadores), trabajarás <b>227 días: 1.816 horas</b> con una jornada de 40 horas.</p>
<h2>Días laborables de 2027 por comunidad</h2><p>De lunes a viernes, según los festivos oficiales del BOE. La última columna supone 2 festivos locales entre semana, 22 días de vacaciones y 8 horas al día.</p>
<div style="overflow-x:auto"><table style="font-size:.9rem"><tr><th>Comunidad</th><th>Laborables sin locales</th><th>Con 2 locales</th><th>Horas (40 h/sem.)</th></tr>""" + _tab27 + """</table></div>
<p class="note">Canarias: además de estos festivos tiene el de cada isla (el 2 de febrero en Tenerife, el 8 de septiembre en Gran Canaria…), que cuenta como uno de los locales. Cataluña y la Comunitat Valenciana tienen un día laborable más porque tres de sus festivos caen en sábado.</p>
<h2>Lo que dice la ley sobre la jornada</h2><ul><li><b>Máximo de 40 horas semanales</b> de trabajo efectivo de promedio en cómputo anual (artículo 34 del Estatuto de los Trabajadores). El convenio puede fijar menos y repartir la jornada de forma irregular a lo largo del año.</li><li><b>Máximo de 9 horas ordinarias al día</b>, salvo que el convenio o un acuerdo de empresa digan otra cosa, y al menos <b>12 horas de descanso</b> entre el final de una jornada y el comienzo de la siguiente.</li><li><b>Vacaciones:</b> al menos 30 días naturales al año (artículo 38), que equivalen a unos 22 días laborables.</li><li><b>Festivos:</b> hasta 14 al año retribuidos y no recuperables, de los que 2 son locales (artículo 37).</li></ul>
<p>Si tu convenio fija una jornada anual (por ejemplo, 1.752 o 1.780 horas), escríbela arriba y te diremos cuántas horas te sobran o te faltan con tu calendario. Las horas de más que trabajes son horas extra: calcula las tuyas con la <a href="calculadora-horas.html">calculadora de horas trabajadas</a>.</p>
<p>Consulta todos los festivos de tu comunidad en el <a href="calendario-laboral-2027.html">calendario laboral 2027</a>, encuentra qué días pedir en los <a href="puentes-2027.html">puentes de 2027</a> y cuenta los <a href="dias-habiles.html">días hábiles entre dos fechas</a>.</p>""",
[("¿Cuántos días laborables tiene 2027?", "2027 tiene 261 días de lunes a viernes. Quitando los festivos nacionales y autonómicos que caen entre semana, quedan 251 días en la mayoría de comunidades y 252 en Canarias, Cataluña y la Comunitat Valenciana. Con los 2 festivos locales, 249 o 250 días."),
 ("¿Cuántas horas se trabajan al año con 40 horas semanales?", "En 2027, en una comunidad con 251 días laborables, 2 festivos locales y 22 días de vacaciones, trabajas 227 días de 8 horas: 1.816 horas al año. Cada día de vacaciones o festivo más que tengas son 8 horas menos."),
 ("¿Cuántas horas al año marca el Estatuto de los Trabajadores?", "El Estatuto no fija una cifra anual: establece un máximo de 40 horas semanales de promedio en cómputo anual. Las cifras de jornada anual (1.752, 1.780 o 1.800 horas, por ejemplo) las fijan los convenios colectivos."),
 ("¿Cuántos días de vacaciones son 30 días naturales?", "Unos 22 días laborables si trabajas de lunes a viernes, porque 30 días naturales incluyen 4 fines de semana. Si las vacaciones se cuentan en días laborables, el convenio suele fijar 22 o 23.")],
"¿Cuántas horas se trabajan en 2027?",
"""const F=""" + _fj + """;
const MES=['Enero','Febrero','Marzo','Abril','Mayo','Junio','Julio','Agosto','Septiembre','Octubre','Noviembre','Diciembre'];
function calc(){const cc=document.getElementById('cc').value,hs=v('hs'),ds=+document.getElementById('ds').value,fl=Math.max(0,Math.round(v('fl'))),va=Math.max(0,Math.round(v('va'))),cv=v('cv');
if(hs<=0||hs>60){show('r','Escribe tu jornada semanal en horas (por ejemplo, 40 o 37,5).');return;}
const fs=new Set(F.filter(x=>x[2].includes(cc)).map(x=>x[0])),hd=hs/ds;let tot=0,fe=0,fsab=0;const pm=[];
for(let m=0;m<12;m++){let n=0,f=0;const dm=new Date(2027,m+1,0).getDate();for(let d=1;d<=dm;d++){const x=new Date(2027,m,d),w=x.getDay();if(w==0||(w==6&&ds==5))continue;const k='2027-'+String(m+1).padStart(2,'0')+'-'+String(d).padStart(2,'0');if(fs.has(k)){f++;continue;}n++;}
pm.push([n,f]);tot+=n;fe+=f;}
F.filter(x=>x[2].includes(cc)).forEach(x=>{const w=new Date(x[0]).getUTCDay();if(w==6&&ds==5)fsab++;});
const lab=tot-fl,tr=Math.max(0,lab-va),h=tr*hd;
let t='Días laborables en 2027:<b class="big">'+lab+' días</b>Trabajarás <b>'+tr+' días</b> después de '+va+' de vacaciones: <b>'+nf(h,1)+' horas</b> en el año ('+nf(hd,2)+' h al día).<br>Festivos de tu comunidad que caen en tus días de trabajo: '+fe+(fsab?' · '+fsab+' caen en sábado y no te quitan ningún día':'')+(fl?' · festivos locales: '+fl:'');
if(cv>0){const df=h-cv;t+='<br>Frente a las '+nf(cv,0)+' horas de tu convenio: <b>'+(Math.abs(df)<1?'te salen justas':df>0?'te sobran '+nf(df,1)+' horas':'te faltan '+nf(-df,1)+' horas')+'</b>'+(df>0?' (unos '+nf(df/hd,1)+' días de ajuste o de libranza)':'')+'.';}
t+='<div style="overflow-x:auto"><table style="font-size:.9rem"><tr><th>Mes</th><th>Laborables</th><th>Festivos</th><th>Horas</th></tr>'+pm.map((x,i)=>'<tr><td>'+MES[i]+'</td><td>'+x[0]+'</td><td>'+x[1]+'</td><td>'+nf(x[0]*hd,1)+'</td></tr>').join('')+'<tr><td><b>Total</b></td><td><b>'+tot+'</b></td><td><b>'+fe+'</b></td><td><b>'+nf(tot*hd,1)+'</b></td></tr></table></div><p class="note">La tabla por meses no descuenta los festivos locales ni las vacaciones, porque dependen de tu municipio y de cuándo las cojas.</p>';
show('r',t);}
document.querySelectorAll('.card input,.card select').forEach(x=>x.addEventListener(x.tagName=='SELECT'?'change':'input',()=>calc()));
calc();"""))
for _k, _t in enumerate(P):
    if _t[0] in ("calendario-laboral-2027", "puentes-2027", "calculadora-horas"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿Cuántas horas trabajarás el año que viene? Calcula los días laborables y la jornada anual de tu comunidad en <a href="horas-trabajo-2027.html">horas de trabajo en 2027</a>.</p>'
        P[_k] = tuple(_l)

# --- Mejora (28/11/2026, 13:23): calendario laboral 2027 con la búsqueda principal al principio del título, tabla de festivos que caen en fin de semana y más FAQ ---
for _k, _t in enumerate(P):
    if _t[0] == "calendario-laboral-2027":
        _l = list(_t)
        _l[1] = "Calendario laboral 2027 por comunidades: festivos, puentes y días laborables | CalculadoraDías"
        _l[2] = "Calendario laboral 2027 oficial del BOE: los 12 festivos de tu comunidad autónoma, los puentes del año, los días laborables de cada mes (251 en la mayoría de comunidades) y tus festivos locales."
        _l[3] = _l[3] + """<h2>Festivos de 2027 que caen en fin de semana</h2><p>En 2027, el <b>1 de mayo</b> (Fiesta del Trabajo) y el <b>25 de diciembre</b> (Navidad) caen en <b>sábado</b>. Como cada comunidad puede sustituir algunos festivos nacionales por fiestas propias hasta completar sus 12, el número de días laborables apenas cambia entre comunidades: 251 de lunes a viernes en casi todas y 252 en Canarias (más el festivo de cada isla), Cataluña y la Comunitat Valenciana. Si trabajas los sábados, esos dos festivos sí te dan un día libre.</p>
<table><tr><th>Festivo nacional</th><th>Día de la semana en 2027</th></tr><tr><td>1 de enero, Año Nuevo</td><td>Viernes</td></tr><tr><td>6 de enero, Reyes</td><td>Miércoles</td></tr><tr><td>26 de marzo, Viernes Santo</td><td>Viernes</td></tr><tr><td>1 de mayo, Fiesta del Trabajo</td><td>Sábado</td></tr><tr><td>15 de agosto, Asunción</td><td>Domingo (varias comunidades lo pasan al lunes 16)</td></tr><tr><td>12 de octubre, Fiesta Nacional</td><td>Martes</td></tr><tr><td>1 de noviembre, Todos los Santos</td><td>Lunes</td></tr><tr><td>6 de diciembre, Constitución</td><td>Lunes</td></tr><tr><td>8 de diciembre, Inmaculada</td><td>Miércoles</td></tr><tr><td>25 de diciembre, Navidad</td><td>Sábado</td></tr></table>"""
        _l[4] = list(_l[4]) + [("¿Cuántos días laborables tiene 2027?", "261 días de lunes a viernes, de los que hay que restar los festivos que caen entre semana: quedan 251 días laborables en la mayoría de comunidades y 252 en Canarias, Cataluña y la Comunitat Valenciana, antes de descontar los 2 festivos locales."),
                               ("¿Qué festivos caen en sábado en 2027?", "El 1 de mayo (Fiesta del Trabajo) y el 25 de diciembre (Navidad). En Cataluña y la Comunitat Valenciana también cae en sábado algún festivo propio, por eso tienen un día laborable más.")]
        P[_k] = tuple(_l)
S['home_intro'] = S['home_intro'].replace('<a href="hora-amanecer-anochecer.html">Hora de anochecer</a>', '<a href="horas-trabajo-2027.html">Horas de trabajo 2027</a>', 1)

# --- Fecha de Semana Santa de cualquier año (28/11/2026, 21:23): cómputo gregoriano (algoritmo anónimo de Meeus/Butcher); festivos de 2027 por comunidad sacados de FEST27 (BOE) ---
_cc = dict(CCAA)
_js = next(x[2] for x in FEST27 if x[1] == "Jueves Santo").split()
_lp = next(x[2] for x in FEST27 if x[1] == "Lunes de Pascua").split()
_rows = "".join(f'<tr><td>{n}</td><td>{"Sí" if c in _js else "No"}</td><td>Sí</td><td>{"Sí" if c in _lp else "No"}</td></tr>' for c, n in CCAA)
S['tools'].insert(9, ("semana-santa", "¿Cuándo es Semana Santa?", "Jueves y Viernes Santo, Pascua, Carnaval y Corpus de cualquier año.", ""))
S['aff']["semana-santa"] = amz("guia viaje espana escapadas", "Guías de escapadas") + amz("agenda 2027", "Agendas 2027")
P.append(("semana-santa", "¿Cuándo es Semana Santa 2027? Fechas de Semana Santa de cualquier año | CalculadoraDías",
"Semana Santa 2027 es del 21 al 28 de marzo: Jueves Santo el 25 y Viernes Santo el 26. Calcula la Semana Santa, el Carnaval, la Pascua y el Corpus de cualquier año y qué días son festivos en tu comunidad.",
"""<p class="lead">Escribe un año y te damos todas las fechas que dependen de la Pascua: Carnaval, Miércoles de Ceniza, Domingo de Ramos, Jueves y Viernes Santo, Lunes de Pascua, Pentecostés y Corpus Christi.</p>
<div class="card"><label for="y">Año</label><input id="y" inputmode="numeric" value="2027">
<button onclick="calc()">Ver fechas</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>Semana Santa 2027</h2><p>En 2027 la Semana Santa va del <b>Domingo de Ramos, 21 de marzo</b>, al <b>Domingo de Resurrección, 28 de marzo</b>. El <b>Jueves Santo (25 de marzo)</b> es festivo en casi todas las comunidades, el <b>Viernes Santo (26 de marzo)</b> es festivo nacional y el <b>Lunes de Pascua (29 de marzo)</b> lo es en seis comunidades. Es una Semana Santa temprana: la anterior tan pronto fue la de 2016.</p>
<table><tr><th>Comunidad</th><th>Jueves Santo (25/3)</th><th>Viernes Santo (26/3)</th><th>Lunes de Pascua (29/3)</th></tr>""" + _rows + """</table>
<p class="note">Fuente: calendario de fiestas laborales de 2027 publicado en el BOE (Resolución de 8 de octubre de 2026). Algunos municipios tienen además fiestas locales esos días. Organiza tus vacaciones con el <a href="calendario-laboral-2027.html">calendario laboral 2027</a> y los <a href="puentes-2027.html">puentes de 2027</a>.</p>
<h2>Cómo se calcula la fecha de Semana Santa</h2><p>El <b>Domingo de Resurrección</b> es el primer domingo después de la primera luna llena que cae el 21 de marzo o después (la luna llena «eclesiástica», calculada con tablas fijas, no la astronómica). Por eso siempre cae entre el <b>22 de marzo y el 25 de abril</b>. El resto de fechas se cuentan desde ese domingo:</p>
<ul><li><b>Martes de Carnaval:</b> 47 días antes. <b>Miércoles de Ceniza:</b> 46 días antes, empieza la Cuaresma.</li><li><b>Domingo de Ramos:</b> 7 días antes. <b>Jueves Santo:</b> 3 días antes. <b>Viernes Santo:</b> 2 días antes.</li><li><b>Lunes de Pascua:</b> el día siguiente. <b>Pentecostés:</b> 49 días después. <b>Corpus Christi:</b> el jueves 60 días después (en muchos sitios se celebra el domingo siguiente).</li></ul>
<p>La calculadora usa el método de cálculo del calendario gregoriano (el algoritmo de Meeus, Jones y Butcher), válido para cualquier año desde 1583. Las fechas son las de la Iglesia católica; las iglesias ortodoxas usan el calendario juliano y su Pascua suele caer más tarde.</p>
<h2>Semana Santa en los próximos años</h2><div id="tb"></div>
<p>¿Cuánto falta? Míralo en la <a href="cuantos-dias-faltan.html">cuenta atrás para Semana Santa</a>, y si quieres saber cuántos días de vacaciones necesitas para enlazarla, usa la calculadora de <a href="dias-habiles.html">días hábiles</a>.</p>""",
[("¿Cuándo es Semana Santa en 2027?", "Del 21 al 28 de marzo de 2027. El Jueves Santo es el 25 de marzo, el Viernes Santo el 26, el Domingo de Resurrección el 28 y el Lunes de Pascua el 29."),
 ("¿Qué días son festivos en Semana Santa 2027?", "El Viernes Santo (26 de marzo) es festivo en toda España. El Jueves Santo (25 de marzo) lo es en todas las comunidades salvo Cataluña y la Comunitat Valenciana, y el Lunes de Pascua (29 de marzo) en Illes Balears, Cataluña, Navarra, País Vasco, La Rioja y la Comunitat Valenciana."),
 ("¿Cuándo es Semana Santa en 2028?", "En 2028 el Domingo de Resurrección es el 16 de abril: el Jueves Santo cae el 13 de abril y el Viernes Santo el 14. Escribe cualquier año en la calculadora para ver el resto de fechas."),
 ("¿Por qué Semana Santa cambia de fecha cada año?", "Porque depende de la luna: el Domingo de Resurrección es el primer domingo después de la primera luna llena a partir del 21 de marzo. Por eso cae siempre entre el 22 de marzo y el 25 de abril.")],
"¿Cuándo es Semana Santa?",
"""function pas(y){const a=y%19,b=Math.floor(y/100),c=y%100,d=Math.floor(b/4),e=b%4,f=Math.floor((b+8)/25),g=Math.floor((b-f+1)/3),h=(19*a+b-d-g+15)%30,i=Math.floor(c/4),k=c%4,l=(32+2*e+2*i-h-k)%7,m=Math.floor((a+11*h+22*l)/451),mo=Math.floor((h+l-7*m+114)/31),da=(h+l-7*m+114)%31+1;return new Date(y,mo-1,da);}
const MS=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'],DS=['domingo','lunes','martes','miércoles','jueves','viernes','sábado'];
const ad=(d,n)=>{const x=new Date(d);x.setDate(x.getDate()+n);return x;},fd=d=>DS[d.getDay()]+' '+d.getDate()+' de '+MS[d.getMonth()],fc=d=>d.getDate()+' '+MS[d.getMonth()].slice(0,3);
const L=[['Martes de Carnaval',-47],['Miércoles de Ceniza',-46],['Domingo de Ramos',-7],['Jueves Santo',-3],['Viernes Santo',-2],['Domingo de Resurrección',0],['Lunes de Pascua',1],['Pentecostés',49],['Corpus Christi',60]];
function calc(){const y=Math.round(v('y'));if(y<1583||y>4099){show('r','Escribe un año entre 1583 y 4099.');return;}
const p=pas(y),h=new Date();h.setHours(0,0,0,0);const j=ad(p,-3),q=Math.round((j-h)/864e5);
show('r','Semana Santa '+y+':<b class="big">del '+ad(p,-7).getDate()+' de '+MS[ad(p,-7).getMonth()]+' al '+p.getDate()+' de '+MS[p.getMonth()]+'</b>'+(q>0?'Faltan <b>'+q+' días</b> para el Jueves Santo.<br>':'')+'<table>'+L.map(x=>'<tr><td>'+x[0]+'</td><td><b>'+fd(ad(p,x[1]))+'</b></td></tr>').join('')+'</table>');}
(function(){const y0=new Date().getFullYear();let t='<div style="overflow-x:auto"><table><tr><th>Año</th><th>Jueves Santo</th><th>Viernes Santo</th><th>Domingo de Resurrección</th></tr>';for(let y=y0;y<y0+10;y++){const p=pas(y);t+='<tr><td>'+y+'</td><td>'+fc(ad(p,-3))+'</td><td>'+fc(ad(p,-2))+'</td><td>'+fc(p)+'</td></tr>';}document.getElementById('tb').innerHTML=t+'</table></div>';})();
document.getElementById('y').addEventListener('input',()=>calc());
calc();"""))
for _s in ("puentes-2027", "calendario-laboral-2027", "cuantos-dias-faltan"):
    _set(_s, 3, lambda b: b + '<p>¿Qué días caen la Semana Santa, el Carnaval o el Corpus de 2027 o de cualquier otro año? Míralos en <a href="semana-santa.html">¿cuándo es Semana Santa?</a></p>')

# --- Mejora (28/11/2026, 21:23): cuenta atrás con las fechas clave de estas fiestas y su día de la semana, y FAQ de temporada ---
_set("cuantos-dias-faltan", 3, lambda b: b + """<h2>Fechas clave de diciembre de 2026 y enero de 2027</h2><table><tr><th>Fecha</th><th>Día</th><th>Qué se celebra</th></tr>
<tr><td>6 de diciembre de 2026</td><td>Domingo</td><td>Día de la Constitución (festivo nacional)</td></tr>
<tr><td>8 de diciembre de 2026</td><td>Martes</td><td>Inmaculada Concepción (festivo nacional)</td></tr>
<tr><td>22 de diciembre de 2026</td><td>Martes</td><td>Sorteo de la Lotería de Navidad</td></tr>
<tr><td>24 de diciembre de 2026</td><td>Jueves</td><td>Nochebuena</td></tr>
<tr><td>25 de diciembre de 2026</td><td>Viernes</td><td>Navidad (festivo nacional)</td></tr>
<tr><td>31 de diciembre de 2026</td><td>Jueves</td><td>Nochevieja</td></tr>
<tr><td>1 de enero de 2027</td><td>Viernes</td><td>Año Nuevo (festivo nacional)</td></tr>
<tr><td>6 de enero de 2027</td><td>Miércoles</td><td>Reyes y sorteo de la Lotería del Niño</td></tr></table>
<p>Con Navidad y Año Nuevo en viernes, este año hay dos fines de semana largos seguidos. Si te toca algún premio en el sorteo del 22, calcula lo que te queda limpio en la <a href="premio-loteria-navidad.html">calculadora de la Lotería de Navidad y del Niño</a>, y si quieres saber cuánto cobrarás de paga extra, usa la de la <a href="paga-extra-navidad.html">paga de Navidad</a>.</p>""")
_set("cuantos-dias-faltan", 4, lambda f: list(f) + [("¿Qué día de la semana cae Navidad en 2026?", "El 25 de diciembre de 2026 es viernes, y Nochebuena (24 de diciembre) jueves. Nochevieja también cae en jueves y Año Nuevo en viernes, así que hay dos fines de semana de tres días seguidos."),
                                                    ("¿Cuántos días faltan para Reyes?", "Elige «Reyes (6 de enero)» en la calculadora y verás los días, horas y minutos que faltan. En 2027 el día de Reyes cae en miércoles y ese mismo día se celebra el sorteo de la Lotería del Niño.")])

# --- Nueva (29/11/2026, 6:23): fases de la luna con hora exacta en España (algoritmo de Meeus, cap. 49, comprobado con PyEphem: error < 15 s en 2027); calendario lunar 2026-2028 ---
S['tools'].insert(9, ("fases-luna", "Fases de la luna y calendario lunar", "Luna llena, nueva y cuartos de cualquier mes con hora exacta en España, y cómo está la luna hoy.", "Fases de la luna"))
S['aff']["fases-luna"] = amz("calendario lunar 2027", "Calendarios lunares 2027") + amz("prismaticos astronomia", "Prismáticos para ver la luna") + amz("gafas eclipse solar homologadas", "Gafas homologadas para el eclipse de 2027")
_LUNAJS = open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'luna_core.js')).read() if False else None

P.append(("fases-luna", "Fases de la luna 2026 y 2027: calendario lunar con hora exacta en España | CalculadoraDías",
"Cuándo es la próxima luna llena: fases de la luna de cualquier mes con día y hora exacta en España (península y Canarias), cómo está la luna hoy y calendario lunar de 2027 con lunas llenas y nuevas.",
"""<p class="lead">Mira cómo está la luna hoy, cuándo es la próxima luna llena y las fases de cualquier mes con su <b>hora exacta en España</b>. Elige el mes y el año: calculamos la luna nueva, el cuarto creciente, la luna llena y el cuarto menguante al minuto.</p>
<div class="card"><div class="row"><div><label for="me">Mes</label><select id="me"><option value="-1">Todo el año</option></select></div>
<div><label for="an">Año</label><select id="an"></select></div>
<div><label for="zo">Hora de</label><select id="zo"><option value="Europe/Madrid">Península, Baleares, Ceuta y Melilla</option><option value="Atlantic/Canary">Canarias</option></select></div>
<div><label for="fd">¿Cómo estará la luna el día…?</label><input id="fd" type="date"></div></div>
<button onclick="calc()">Ver fases de la luna</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>Las cuatro fases de la luna</h2><p>La luna tarda <b>29,53 días</b> de media en dar una vuelta completa de fases, lo que se llama mes sinódico o lunación. En ese tiempo pasa por cuatro momentos exactos: la <b>luna nueva</b> (no se ve, está entre la Tierra y el Sol), el <b>cuarto creciente</b> (se ve la mitad derecha iluminada desde España, por la tarde), la <b>luna llena</b> (iluminada entera, sale al anochecer) y el <b>cuarto menguante</b> (la mitad izquierda, de madrugada y por la mañana). Entre ellos pasan unos 7,4 días, aunque varía de 6,5 a 8 días porque la órbita de la luna no es circular.</p>
<p>Las fases ocurren en el <b>mismo instante en todo el mundo</b>: lo que cambia es la hora del reloj. En Canarias es una hora menos que en la península, y una luna llena de las 00:23 en Madrid es el día anterior a las 23:23 en Las Palmas. Por eso, si buscas el día exacto, elige tu zona arriba.</p>
<h2>Lunas llenas y nuevas de 2027 (hora peninsular)</h2>
<div style="overflow-x:auto"><table><tr><th>Mes</th><th>Luna llena</th><th>Luna nueva</th></tr>
<tr><td>Enero</td><td>Viernes 22, 13:17</td><td>Jueves 7, 21:24</td></tr>
<tr><td>Febrero</td><td>Domingo 21, 00:23</td><td>Sábado 6, 16:56</td></tr>
<tr><td>Marzo</td><td>Lunes 22, 11:43</td><td>Lunes 8, 10:29</td></tr>
<tr><td>Abril</td><td>Miércoles 21, 00:27</td><td>Miércoles 7, 01:51</td></tr>
<tr><td>Mayo</td><td>Jueves 20, 12:58</td><td>Jueves 6, 12:58</td></tr>
<tr><td>Junio</td><td>Sábado 19, 02:44</td><td>Viernes 4, 21:40</td></tr>
<tr><td>Julio</td><td>Domingo 18, 17:44</td><td>Domingo 4, 05:01</td></tr>
<tr><td>Agosto</td><td>Martes 17, 09:28</td><td>Lunes 2, 12:05<br>Martes 31, 19:41</td></tr>
<tr><td>Septiembre</td><td>Jueves 16, 01:03</td><td>Jueves 30, 04:35</td></tr>
<tr><td>Octubre</td><td>Viernes 15, 15:46</td><td>Viernes 29, 15:36</td></tr>
<tr><td>Noviembre</td><td>Domingo 14, 04:25</td><td>Domingo 28, 04:24</td></tr>
<tr><td>Diciembre</td><td>Lunes 13, 17:08</td><td>Lunes 27, 21:12</td></tr>
</table></div>
<p class="note">La última luna llena de 2026 es el jueves 24 de diciembre a las 02:28, la madrugada de Nochebuena, y la luna nueva, el miércoles 9 de diciembre a las 01:51. En agosto de 2027 hay dos lunas nuevas (el 2 y el 31). La del <b>2 de agosto de 2027</b> trae un eclipse total de sol que se verá en el sur de España: nunca lo mires sin gafas homologadas.</p>
<h2>Cómo lo calculamos</h2><p>Usamos el método astronómico de Jean Meeus (<i>Astronomical Algorithms</i>, capítulo 49), que calcula cada fase a partir de la posición del Sol y de la Luna con más de 40 correcciones periódicas. Lo hemos comprobado con efemérides astronómicas: en 2027 la diferencia es de menos de 15 segundos. El porcentaje de luna iluminada de cada día es aproximado. Para saber a qué hora sale y se pone el sol en tu ciudad, usa la calculadora de <a href="hora-amanecer-anochecer.html">hora de amanecer y anochecer</a>.</p>
<p>¿Organizas una escapada para ver las estrellas o una noche de luna llena? Mira los <a href="puentes-2027.html">puentes de 2027</a>, cuenta los <a href="cuantos-dias-faltan.html">días que faltan</a> para cualquier fecha o averigua <a href="que-dia-de-la-semana.html">qué día de la semana</a> cae.</p>""",
[("¿Cuándo es la próxima luna llena?", "La calculadora te la muestra arriba con la cuenta atrás. La última luna llena de 2026 es el jueves 24 de diciembre a las 02:28 (hora peninsular) y la primera de 2027, el viernes 22 de enero a las 13:17."),
 ("¿Cuántas lunas llenas hay en 2027?", "Doce: la primera el 22 de enero y la última el 13 de diciembre. En 2027 no hay «luna azul» (dos lunas llenas en el mismo mes), pero sí dos lunas nuevas en agosto, el 2 y el 31."),
 ("¿Cuánto dura cada fase de la luna?", "Las fases principales son instantes concretos, no días. Entre una y otra pasan unos 7,4 días, y de una luna llena a la siguiente, 29,53 días de media. Durante un par de días antes y después de la luna llena, la luna se ve casi entera."),
 ("¿Es la misma hora de la luna llena en Canarias?", "Es el mismo instante, pero el reloj marca una hora menos en Canarias que en la península. Si la luna llena es a las 00:23 en Madrid, en Canarias es a las 23:23 del día anterior.")],
"Fases de la luna y calendario lunar",
"""function fase(k,q){k=k+q;const T=k/1236.85,R=Math.PI/180,T2=T*T,T3=T2*T,T4=T3*T;
let J=2451550.09766+29.530588861*k+0.00015437*T2-0.00000015*T3+0.00000000073*T4;
const E=1-0.002516*T-0.0000074*T2,M=(2.5534+29.1053567*k-0.0000014*T2-0.00000011*T3)*R,
Mp=(201.5643+385.81693528*k+0.0107582*T2+0.00001238*T3-0.000000058*T4)*R,
F=(160.7108+390.67050284*k-0.0016118*T2-0.00000227*T3+0.000000011*T4)*R,
O=(124.7746-1.56375588*k+0.0020672*T2+0.00000215*T3)*R,s=Math.sin;let c;
if(q==0||q==0.5){const a=q==0?[-0.4072,0.17241,0.01608,0.01039,0.00739,-0.00514,0.00208]:[-0.40614,0.17302,0.01614,0.01043,0.00734,-0.00515,0.00209];
c=a[0]*s(Mp)+a[1]*E*s(M)+a[2]*s(2*Mp)+a[3]*s(2*F)+a[4]*E*s(Mp-M)+a[5]*E*s(Mp+M)+a[6]*E*E*s(2*M)-0.00111*s(Mp-2*F)-0.00057*s(Mp+2*F)+0.00056*E*s(2*Mp+M)-0.00042*s(3*Mp)+0.00042*E*s(M+2*F)+0.00038*E*s(M-2*F)-0.00024*E*s(2*Mp-M)-0.00017*s(O)-0.00007*s(Mp+2*M)+0.00004*s(2*Mp-2*F)+0.00004*s(3*M)+0.00003*s(Mp+M-2*F)+0.00003*s(2*Mp+2*F)-0.00003*s(Mp+M+2*F)+0.00003*s(Mp-M+2*F)-0.00002*s(Mp-M-2*F)-0.00002*s(3*Mp+M)+0.00002*s(4*Mp);}
else{c=-0.62801*s(Mp)+0.17172*E*s(M)-0.01183*E*s(Mp+M)+0.00862*s(2*Mp)+0.00804*s(2*F)+0.00454*E*s(Mp-M)+0.00204*E*E*s(2*M)-0.0018*s(Mp-2*F)-0.0007*s(Mp+2*F)-0.0004*s(3*Mp)-0.00034*E*s(2*Mp-M)+0.00032*E*s(M+2*F)+0.00032*E*s(M-2*F)-0.00028*E*E*s(Mp+2*M)+0.00027*E*s(2*Mp+M)-0.00017*s(O)-0.00005*s(Mp-M-2*F)+0.00004*s(2*Mp+2*F)-0.00004*s(Mp+M+2*F)+0.00004*s(Mp-2*M)+0.00003*s(Mp+M-2*F)+0.00003*s(3*M)+0.00002*s(2*Mp-2*F)+0.00002*s(Mp-M+2*F)-0.00002*s(3*Mp+M);
const W=0.00306-0.00038*E*Math.cos(M)+0.00026*Math.cos(Mp)-0.00002*Math.cos(Mp-M)+0.00002*Math.cos(Mp+M)+0.00002*Math.cos(2*F);c+=q==0.25?W:-W;}
const A=[299.77+0.107408*k-0.009173*T2,251.88+0.016321*k,251.83+26.651886*k,349.42+36.412478*k,84.66+18.206239*k,141.74+53.303771*k,207.14+2.453732*k,154.84+7.30686*k,34.52+27.261239*k,207.19+0.121824*k,291.34+1.844379*k,161.72+24.198154*k,239.56+25.513099*k,331.55+3.592518*k],C=[325,165,164,126,110,62,60,56,47,42,40,37,35,23];
let pl=0;for(let i=0;i<14;i++)pl+=C[i]*1e-6*s(A[i]*R);
return new Date((J+c+pl-2440587.5)*864e5-69e3);}
function fasesAnio(y){const out=[];let k=Math.floor((y-2000)*12.3685)-2;for(let i=0;i<20;i++,k++)for(const q of [0,0.25,0.5,0.75]){const d=fase(k,q);if(d.getUTCFullYear()==y)out.push([q,d]);}return out.sort((a,b)=>a[1]-b[1]);}
const NF=['Luna nueva','Cuarto creciente','Luna llena','Cuarto menguante'],EM=['🌑','🌓','🌕','🌗'];
const an=document.getElementById('an'),me=document.getElementById('me'),zo=document.getElementById('zo'),fd=document.getElementById('fd'),hoy=new Date();
for(let y=hoy.getFullYear()-1;y<=hoy.getFullYear()+3;y++)an.add(new Option(y,y));an.value=hoy.getFullYear();
['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'].forEach((m,i)=>me.add(new Option(m.charAt(0).toUpperCase()+m.slice(1),i)));me.value=hoy.getMonth();
fd.value=hoy.getFullYear()+'-'+String(hoy.getMonth()+1).padStart(2,'0')+'-'+String(hoy.getDate()).padStart(2,'0');
const ff=(d,z)=>d.toLocaleString('es-ES',{timeZone:z,weekday:'long',day:'numeric',month:'long',hour:'2-digit',minute:'2-digit'});
const parts=(d,z)=>{const o={};new Intl.DateTimeFormat('en-GB',{timeZone:z,year:'numeric',month:'numeric',day:'numeric'}).formatToParts(d).forEach(p=>o[p.type]=+p.value);return o;};
function lista(a,b){const o=[];let k=Math.floor((a.getUTCFullYear()+a.getUTCMonth()/12-2000)*12.3685)-1;for(;;k++){for(let q=0;q<4;q++){const d=fase(k,q/4);if(d>=a&&d<b)o.push([q,d]);}if(fase(k,0)>b)break;}return o;}
function estado(t){let k=Math.floor((t.getUTCFullYear()+t.getUTCMonth()/12-2000)*12.3685)-1;while(fase(k+1,0)<=t)k++;while(fase(k,0)>t)k--;const a=fase(k,0),b=fase(k+1,0),p=(t-a)/(b-a),il=(1-Math.cos(2*Math.PI*p))/2*100;
const n=p<0.02||p>0.98?'Luna nueva':p<0.23?'Luna creciente':p<0.27?'Cuarto creciente':p<0.48?'Creciente gibosa':p<0.52?'Luna llena':p<0.73?'Menguante gibosa':p<0.77?'Cuarto menguante':'Luna menguante';return [n,il,(t-a)/864e5];}
function calc(){const z=zo.value,y=+an.value,m=+me.value,now=new Date();
const pr=lista(new Date(now.getTime()-864e5),new Date(now.getTime()+40*864e5)).filter(x=>x[1]>now),nl=pr.find(x=>x[0]==2),dd=x=>Math.ceil((x[1]-now)/864e5);
const [n,il,ed]=estado(now);
let h='Hoy la luna está en <b>'+n.toLowerCase()+'</b> ('+nf(il,0)+' % iluminada, '+nf(ed,1)+' días desde la luna nueva)<b class="big">'+EM[2]+' Próxima luna llena: '+ff(nl[1],z)+'</b>Faltan '+dd(nl)+' días · Próximas fases: '+pr.slice(0,4).map(x=>EM[x[0]]+' '+NF[x[0]].toLowerCase()+' el '+ff(x[1],z)).join(' · ');
if(fd.value){const [a,b,c]=fd.value.split('-').map(Number),t=new Date(Date.UTC(a,b-1,c,20,0)),e=estado(t);h+='<br>El '+new Date(a,b-1,c).toLocaleDateString('es-ES',{weekday:'long',day:'numeric',month:'long',year:'numeric'})+' por la noche: <b>'+e[0].toLowerCase()+'</b>, '+nf(e[1],0)+' % iluminada.';}
const A=m<0?new Date(Date.UTC(y,0,1)-2*36e5):new Date(Date.UTC(y,m,1)-2*36e5),B=m<0?new Date(Date.UTC(y+1,0,1)+2*36e5):new Date(Date.UTC(y,m+1,1)+2*36e5);
const L=lista(A,B).filter(x=>{const p=parts(x[1],z);return p.year==y&&(m<0||p.month==m+1);});
h+='<div style="overflow-x:auto"><table style="font-size:.92rem"><tr><th>Fase</th><th>Día y hora</th></tr>'+L.map(x=>'<tr><td>'+EM[x[0]]+' '+NF[x[0]]+'</td><td>'+ff(x[1],z)+'</td></tr>').join('')+'</table></div>';
show('r',h);}
[an,me,zo,fd].forEach(x=>x.addEventListener('change',()=>calc()));
calc();"""))
for _k, _t in enumerate(P):
    if _t[0] in ("hora-amanecer-anochecer", "semana-del-ano", "que-dia-de-la-semana"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿Cuándo hay luna llena este mes? Consulta las <a href="fases-luna.html">fases de la luna con hora exacta en España</a> y el calendario lunar de 2027.</p>'
        P[_k] = tuple(_l)

# --- Mejora (29/11/2026, 6:23), por Search Console («días calendario», posición 63): días entre fechas con días calendario (naturales) y hábiles en el título, el resultado y una sección que explica la diferencia ---
_DCAL = """<h2>Días calendario, días naturales y días hábiles: la diferencia</h2><p><b>Días calendario</b> y <b>días naturales</b> son lo mismo: todos los días del calendario seguidos, incluidos sábados, domingos y festivos. Así se cuentan, por ejemplo, las vacaciones de 30 días naturales, el permiso por matrimonio o el plazo para devolver una compra online. Los <b>días hábiles</b> son solo los que se puede trabajar o hacer trámites: en los plazos administrativos de España (Ley 39/2015) no cuentan los sábados, los domingos ni los festivos. Por eso, antes de calcular un plazo, mira si la norma o el documento dice «días naturales» o «días hábiles».</p>
<table><tr><th>Del 1 al 31 de diciembre de 2026, ambos incluidos</th><th>Días</th></tr><tr><td>Días calendario o naturales</td><td>31</td></tr><tr><td>De lunes a viernes</td><td>23</td></tr><tr><td>Días hábiles (sin el 8 ni el 25, festivos nacionales)</td><td>21</td></tr></table>
<h2>¿Necesitas contar solo días laborables?</h2>"""
for _k, _t in enumerate(P):
    if _t[0] == "dias-entre-fechas":
        _l = list(_t)
        _l[1] = "Días entre dos fechas: calculadora de días calendario (naturales) y hábiles | CalculadoraDías"
        _l[2] = "Calcula cuántos días hay entre dos fechas: días calendario o naturales, días hábiles sin fines de semana ni festivos nacionales, semanas, meses y años exactos. Con opción de incluir el último día."
        _l[3] = _l[3].replace('<p class="lead">Elige dos fechas y calculamos cuántos días naturales hay entre ellas, cuánto es en años, meses y días, y cuántos caen entre semana y en fin de semana.</p>',
            '<p class="lead">Elige dos fechas y sabrás cuántos <b>días calendario</b> (días naturales) hay entre ellas, cuántos son <b>días hábiles</b> sin fines de semana ni festivos nacionales, y cuánto es en años, meses y días.</p>', 1)
        _l[3] = _l[3].replace('<h2>¿Necesitas contar solo días laborables?</h2>', _DCAL, 1)
        _l[4] = [("¿Qué son los días calendario?", "Son los días naturales: todos los días seguidos del calendario, incluidos fines de semana y festivos. Del 1 al 31 de diciembre hay 31 días calendario contando los dos extremos, pero solo 21 días hábiles en 2026.")] + list(_l[4])
        _l[6] = _l[6].replace("""show('r','Entre las dos fechas hay:<b class="big">'+nf(n,0)+' días</b>'""", """let hb=0;for(let i=0;i<n;i++){const x=new Date(a.getFullYear(),a.getMonth(),a.getDate()+i),w=x.getDay();if(w>0&&w<6&&!NAT.includes(iso(x)))hb++;}const fy=a.getFullYear()>=2026&&e.getFullYear()<=2027;
show('r','Entre las dos fechas hay:<b class="big">'+nf(n,0)+' días calendario</b>'""", 1)
        _l[6] = _l[6].replace("nf(n*24,0)+' horas');}", "nf(n*24,0)+' horas'+(fy?'<br>Días hábiles (de lunes a viernes sin festivos nacionales): <b>'+hb+'</b>. Para quitar también los de tu comunidad, usa la <a href=\"dias-habiles.html\">calculadora de días hábiles</a>.':''));}", 1)
        P[_k] = tuple(_l)

# --- Nueva (29/11/2026, 13:23): calendario de turnos 2027 (4x4, 5x2, 6x3, 2x2, 24x48, rotativos de mañana, tarde y noche o personalizado), con los festivos de FEST27 (BOE-A-2026-21254) y nacionales de 2026 ---
S['tools'].insert(3, ("calendario-turnos", "Calendario de turnos 2027", "Tu cuadrante de 4x4, 5x2, 6x3 o mañana, tarde y noche para todo el año, con festivos y horas.", "Turnos"))
S['aff']["calendario-turnos"] = amz("calendario pared 2027", "Calendarios 2027") + amz("agenda 2027 semana vista", "Agendas 2027 semana vista") + amz("pastillero semanal", "Organizadores semanales")
_opts_t = "".join(f'<option value="{c}"{" selected" if c=="MD" else ""}>{n}</option>' for c, n in CCAA)
_PAT = [("D D D D L L L L", "4x4: 4 días de trabajo y 4 libres", 12), ("D D D D D L L", "5x2: 5 días de trabajo y 2 libres", 8),
        ("D D D D D D L L L", "6x3: 6 días de trabajo y 3 libres", 8), ("D D D D L L", "4x2: 4 días de trabajo y 2 libres", 8),
        ("D D L L", "2x2: 2 días de trabajo y 2 libres", 12), ("D D D L L L", "3x3: 3 días de trabajo y 3 libres", 12),
        ("M M T T N N L L L L", "Rotativo 2-2-2: 2 mañanas, 2 tardes, 2 noches y 4 libres", 8),
        ("M M M M M L L T T T T T L L N N N N N L L", "Rotativo semanal: mañana, tarde y noche de lunes a viernes", 8),
        ("M M T T N N L L", "Rotativo corto: 2 mañanas, 2 tardes, 2 noches y 2 libres", 8),
        ("D L L", "24x48: 24 horas de trabajo y 48 de descanso", 24),
        ("N N N N N N N L L L L L L L", "Noches: 7 noches y 7 libres", 10), ("", "Personalizado (escribe tu secuencia)", 8)]
_po = "".join(f'<option value="{s}|{h}"{" selected" if i==0 else ""}>{n}</option>' for i, (s, n, h) in enumerate(_PAT))
P.append(("calendario-turnos", "Calendario de turnos 2027: cuadrante 4x4, 5x2, 6x3 o rotativo | CalculadoraDías",
"Crea gratis tu calendario de turnos de 2027: 4x4, 5x2, 6x3, 2x2, 24x48 o rotativo de mañana, tarde y noche. Ve qué días trabajas, festivos y fines de semana que te tocan y las horas del año.",
"""<p class="lead">Elige tu turno y el primer día del ciclo (un día en el que empiezas a trabajar después de librar). Te hacemos el cuadrante de todo el año, verás qué días trabajas en Navidad, Nochevieja y Reyes, cuántos festivos y fines de semana te tocan y cuántas horas haces.</p>
<div class="card"><label for="pt">Tipo de turno</label><select id="pt">""" + _po + """</select>
<label for="sq">Secuencia del ciclo (M = mañana, T = tarde, N = noche, D = día de trabajo, L = libre)</label><input id="sq" value="D D D D L L L L" autocomplete="off">
<div class="row"><div><label for="fi">Primer día del ciclo</label><input id="fi" type="date" value="2026-12-01"></div>
<div><label for="an">Año del calendario</label><select id="an"><option value="2027" selected>2027</option><option value="2026">2026</option></select></div>
<div><label for="hh">Horas por turno</label><input id="hh" inputmode="decimal" value="12"></div>
<div><label for="cc">Comunidad (festivos de 2027)</label><select id="cc">""" + _opts_t + """</select></div></div>
<div class="row"><div><label for="dq">¿Trabajo este día?</label><input id="dq" type="date" value="2026-12-25"></div></div>
<button onclick="calc()">Hacer mi calendario</button> <button type="button" onclick="window.print()" style="background:#4a5165">Imprimir</button>
<div class="res" id="r" aria-live="polite"></div></div>
<div id="cal" class="tg"></div>
<p class="note">Leyenda: <span class="tq tM">M</span> mañana · <span class="tq tT">T</span> tarde · <span class="tq tN">N</span> noche · <span class="tq tD">D</span> trabajo · <span class="tq">L</span> libre · <span class="tq tF">25</span> festivo (borde rojo). Los festivos de 2027 son los de tu comunidad según el <a href="https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-21254" rel="noopener" target="_blank">BOE</a>; en 2026 solo marcamos los nacionales. Añade los dos locales de tu municipio en el <a href="calendario-laboral-2027.html">calendario laboral 2027</a>.</p>
<h2>Cómo se calcula un cuadrante de turnos</h2><p>Un turno rotativo es una secuencia que se repite sin fin: en un <b>4x4</b>, 4 días de trabajo y 4 de descanso (ciclo de 8 días); en un <b>6x3</b>, 6 y 3 (ciclo de 9). Para saber qué toca un día cualquiera basta con contar los días que han pasado desde el inicio del ciclo y quedarse con el resto de dividir entre la longitud del ciclo: <b>posición = (días desde el inicio) mod (días del ciclo)</b>. Por eso el ciclo no tiene en cuenta semanas, meses ni festivos: los días libres «van rodando» y cada año caen en fechas distintas.</p>
<p><b>Ejemplo:</b> en un 4x4 que empieza a trabajar el 1 de diciembre de 2026, el 25 de diciembre está 24 días después; 24 mod 8 = 0, el primer día del ciclo, así que se trabaja en Navidad. El 1 de enero de 2027 (31 días después, 31 mod 8 = 7) es el cuarto día libre.</p>
<table><tr><th>Turno</th><th>Ciclo</th><th>Días de trabajo al año</th><th>Horas al año*</th></tr>
<tr><td>4x4 de 12 horas</td><td>8 días</td><td>181-184</td><td>unas 2.190 h</td></tr>
<tr><td>5x2 de 8 horas</td><td>7 días</td><td>260-261</td><td>unas 2.086 h</td></tr>
<tr><td>6x3 de 8 horas</td><td>9 días</td><td>242-245</td><td>unas 1.945 h</td></tr>
<tr><td>2x2 de 12 horas</td><td>4 días</td><td>182-183</td><td>unas 2.190 h</td></tr>
<tr><td>24x48 (bomberos)</td><td>3 días</td><td>121-122</td><td>unas 2.920 h</td></tr></table>
<p class="note">*Antes de descontar vacaciones y compensaciones. El convenio fija la jornada anual máxima (con la jornada de 40 horas semanales, unas 1.760-1.800 horas de trabajo efectivo): si el cuadrante da más, la diferencia se compensa con días libres o se paga como horas extra.</p>
<h2>Descansos que marca la ley</h2><p>El Estatuto de los Trabajadores exige <b>12 horas</b> entre el final de un turno y el comienzo del siguiente y un descanso semanal de <b>día y medio</b> ininterrumpido, que se puede acumular en periodos de hasta 14 días. En el trabajo a turnos nadie puede estar en el turno de noche más de dos semanas seguidas salvo que lo elija. Las jornadas de 12 o 24 horas y los cambios de noche a mañana dependen de lo que permita el convenio de cada sector (sanidad, seguridad, industria, bomberos).</p>
<p>Si quieres saber cuántos días laborables tiene 2027 con jornada normal, mira las <a href="horas-trabajo-2027.html">horas de trabajo en 2027</a>; para organizar tus días libres, los <a href="puentes-2027.html">puentes de 2027</a>.</p>""",
[("¿Cómo funciona el turno 4x4?", "Trabajas 4 días seguidos (normalmente de 12 horas) y descansas los 4 siguientes. El ciclo dura 8 días, así que los días de trabajo se desplazan cada semana. Al año salen unos 182 días de trabajo y 183 libres, unas 2.190 horas antes de vacaciones."),
 ("¿Cuántas horas al año se trabajan en un 6x3?", "Con turnos de 8 horas, entre 242 y 245 días y unas 1.945 horas al año antes de vacaciones. Según el convenio, el exceso sobre la jornada anual se compensa con días libres."),
 ("¿Me toca trabajar en Navidad con mi turno?", "Pon el primer día de tu ciclo y la fecha en «¿Trabajo este día?»: la calculadora te dice el turno de ese día y, en el resumen, qué te toca el 24, 25 y 31 de diciembre y el 1 y 6 de enero."),
 ("¿Qué es un turno 24x48?", "Una guardia de 24 horas seguidas seguida de 48 horas de descanso. Es habitual en bomberos y algunos servicios de emergencia: el ciclo dura 3 días y se trabaja un día de cada tres.")],
"Calendario de turnos 2027",
"""const F=""" + _fj + """,N26=['2026-01-01','2026-01-06','2026-04-03','2026-05-01','2026-08-15','2026-10-12','2026-12-08','2026-12-25'];
const MES=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'],TN={M:'mañana',T:'tarde',N:'noche',D:'trabajo',L:'libre'};
const g=id=>document.getElementById(id),pd=s=>{const m=String(s).match(/^(\\d{4})-(\\d{2})-(\\d{2})$/);return m?new Date(+m[1],m[2]-1,+m[3]):null;},iso=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
const dd=(a,b)=>Math.round((Date.UTC(b.getFullYear(),b.getMonth(),b.getDate())-Date.UTC(a.getFullYear(),a.getMonth(),a.getDate()))/864e5);
function seq(){return String(g('sq').value).toUpperCase().split(/[^MTNDL]+|(?=[MTNDL])/).filter(x=>/^[MTNDL]$/.test(x));}
function tur(S,i0,d){const k=((dd(i0,d)%S.length)+S.length)%S.length;return S[k];}
function fes(y){const m={};if(y==2027){const c=g('cc').value;F.forEach(x=>{if(x[2].includes(c))m[x[0]]=x[1];});}else N26.forEach(x=>m[x]='Festivo nacional');return m;}
g('pt').addEventListener('change',()=>{const t=g('pt').value.split('|');if(t[0])g('sq').value=t[0];g('hh').value=t[1];calc();});
function calc(){const S=seq(),i0=pd(g('fi').value),y=+g('an').value,hh=v('hh');
if(!S.length||!i0){show('r','Escribe la secuencia del ciclo (por ejemplo «D D D D L L L L») y el primer día.');g('cal').innerHTML='';return;}
if(!S.some(x=>x!='L')){show('r','La secuencia necesita al menos un día de trabajo.');return;}
const FE=fes(y);let w=0,n=0,fs=0,fw=[],h='';const c={M:0,T:0,N:0,D:0};
for(let m=0;m<12;m++){let t='<div class="tm"><b>'+MES[m]+' '+y+'</b><div class="tw"><i>L</i><i>M</i><i>X</i><i>J</i><i>V</i><i>S</i><i>D</i>';const p=new Date(y,m,1),off=(p.getDay()+6)%7;for(let k=0;k<off;k++)t+='<span></span>';
for(let d=1;d<=new Date(y,m+1,0).getDate();d++){const x=new Date(y,m,d),s=tur(S,i0,x),f=FE[iso(x)];if(s!='L'){w++;c[s]++;if(x.getDay()==0||x.getDay()==6)fs++;if(f)fw.push(d+' '+MES[m].slice(0,3)+' ('+f+')');}
t+='<span class="tq t'+s+(f?' tF':'')+'" title="'+d+' de '+MES[m]+': '+TN[s]+(f?' · '+f:'')+'">'+d+'</span>';}
h+=t+'</div></div>';}
g('cal').innerHTML=h;
const yb=Math.max(y,2027),kd=[[yb-1,11,24,'Nochebuena'],[yb-1,11,25,'Navidad'],[yb-1,11,31,'Nochevieja'],[yb,0,1,'Año Nuevo'],[yb,0,6,'Reyes']].map(z=>{const x=new Date(z[0],z[1],z[2]);return z[3]+' '+z[2]+'/'+(z[1]+1)+': <b>'+TN[tur(S,i0,x)]+'</b>';}).join(' · ');
const q=pd(g('dq').value);const qt=q?'<br>El '+q.toLocaleDateString('es-ES',{weekday:'long',day:'numeric',month:'long',year:'numeric'})+' te toca: <b>'+TN[tur(S,i0,q)]+'</b>':'';
const tot=w,lib=(y%4==0?366:365)-w,det=['M','T','N'].filter(k=>c[k]).map(k=>c[k]+' de '+TN[k]).join(', ');
show('r','En '+y+' trabajas:<b class="big">'+tot+' días · '+nf(tot*hh,0)+' horas</b>'+lib+' días libres · ciclo de '+S.length+' días'+(det?' ('+det+')':'')+'<br>Fines de semana trabajados: '+fs+' días · Festivos trabajados: <b>'+fw.length+'</b>'+(fw.length?' ('+fw.join(', ')+')':'')+'<br>Fiestas de Navidad: '+kd+qt);}
document.querySelectorAll('.card input,.card select').forEach(x=>{if(x.id!='pt')x.addEventListener(x.tagName=='SELECT'||x.type=='date'?'change':'input',()=>calc());});
calc();"""))
for _k, _t in enumerate(P):
    if _t[0] in ("calendario-laboral-2027", "horas-trabajo-2027", "puentes-2027"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿Trabajas a turnos? Haz tu <a href="calendario-turnos.html">calendario de turnos 2027</a> (4x4, 5x2, 6x3 o mañana, tarde y noche) y mira qué festivos y fines de semana te tocan.</p>'
        P[_k] = tuple(_l)
S['home_intro'] = S['home_intro'].replace('<a href="permiso-nacimiento.html">Permiso por nacimiento</a>', '<a href="calendario-turnos.html">Turnos 2027</a>', 1)

# --- Mejora (29/11/2026, 13:23): qué día de la semana (página más corta de la web y con visitas): resultado con día del año, semana, festivo nacional y días desde hoy; método para calcularlo de cabeza; tabla de festivos nacionales de 2027 con su día (FEST27, BOE) y más FAQ ---
_DS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
_MS = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
_nat27 = [(d, n) for d, n, c in FEST27 if c == _ALL]
_tn27 = "".join(f"<tr><td>{n}</td><td>{int(d[8:])} de {_MS[int(d[5:7])-1]}</td><td>{_DS[datetime.date.fromisoformat(d).weekday()]}</td></tr>" for d, n in _nat27)
_QD = """<h2>Cómo saber de cabeza qué día de la semana cae una fecha</h2><p>Hay un método sencillo que funciona para cualquier fecha del calendario gregoriano. Si el mes es enero o febrero, resta 1 al año. Después suma: <b>año + año÷4 − año÷100 + año÷400</b> (quedándote solo con la parte entera de cada división) + el <b>código del mes</b> + el <b>día</b>. Divide el total entre 7: el resto te da el día, donde 0 es domingo, 1 lunes, 2 martes… y 6 sábado.</p>
<table><tr><th>Mes</th><th>Código</th><th>Mes</th><th>Código</th></tr><tr><td>Enero</td><td>0</td><td>Julio</td><td>5</td></tr><tr><td>Febrero</td><td>3</td><td>Agosto</td><td>1</td></tr><tr><td>Marzo</td><td>2</td><td>Septiembre</td><td>4</td></tr><tr><td>Abril</td><td>5</td><td>Octubre</td><td>6</td></tr><tr><td>Mayo</td><td>0</td><td>Noviembre</td><td>2</td></tr><tr><td>Junio</td><td>3</td><td>Diciembre</td><td>4</td></tr></table>
<p><b>Ejemplo:</b> 25 de diciembre de 2027. 2027 + 506 − 20 + 5 = 2.518; más el código de diciembre (4) y el día (25) da 2.547. 2.547 ÷ 7 = 363 y sobran 6: <b>sábado</b>. Otro: 6 de enero de 2027. Como es enero, usamos 2026: 2026 + 506 − 20 + 5 = 2.517; + 0 + 6 = 2.523; 2.523 ÷ 7 = 360 y sobran 3: <b>miércoles</b>.</p>
<h2>Festivos nacionales de 2027 y su día de la semana</h2><table><tr><th>Festivo</th><th>Fecha</th><th>Día</th></tr>""" + _tn27 + """</table>
<p class="note">Festivos comunes a todo el país según la resolución publicada en el <a href="https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-21254" rel="noopener" target="_blank">BOE</a>. Los de tu comunidad y los locales están en el <a href="calendario-laboral-2027.html">calendario laboral 2027</a>; si trabajas a turnos, haz tu <a href="calendario-turnos.html">calendario de turnos</a> y mira qué festivos te tocan.</p>"""
for _k, _t in enumerate(P):
    if _t[0] == "que-dia-de-la-semana":
        _l = list(_t)
        _l[1] = "¿Qué día de la semana cae? Calculadora para cualquier fecha, Navidad y 2027 | CalculadoraDías"
        _l[2] = "Calcula qué día de la semana cae o cayó cualquier fecha: Nochebuena 2026 es jueves y Reyes 2027 miércoles. Con día del año, semana, festivos de 2027 y el truco para saberlo de cabeza."
        _l[3] = _l[3].replace('<h2>Qué día cae cada fiesta', _QD + '<h2>Qué día cae cada fiesta', 1)
        _l[4] = list(_l[4]) + [("¿Qué día de la semana empieza 2027?", "El 1 de enero de 2027 es viernes. Como 2027 no es bisiesto, también termina en viernes: el 31 de diciembre de 2027."),
                               ("¿Cómo se calcula qué día de la semana es una fecha?", "Suma el año, la parte entera de año÷4, resta año÷100, suma año÷400, el código del mes y el día (en enero y febrero, usa el año anterior). El resto de dividir entre 7 da el día: 0 domingo, 1 lunes… 6 sábado.")]
        _l[6] = _l[6].replace("""show('r','Es:<b class="big">'+a.toLocaleDateString('es-ES',{weekday:'long'})+'</b>'+fmt(a)+h+'</table>');}""",
            """const NF=['2026-01-01','2026-01-06','2026-04-03','2026-05-01','2026-08-15','2026-10-12','2026-12-08','2026-12-25','2027-01-01','2027-01-06','2027-03-26','2027-05-01','2027-10-12','2027-11-01','2027-12-06','2027-12-08','2027-12-25'];
const y0=a.getFullYear(),dy=Math.round((Date.UTC(y0,a.getMonth(),a.getDate())-Date.UTC(y0,0,1))/864e5)+1,t=new Date(),dh=Math.round((Date.UTC(y0,a.getMonth(),a.getDate())-Date.UTC(t.getFullYear(),t.getMonth(),t.getDate()))/864e5);
const th=new Date(Date.UTC(y0,a.getMonth(),a.getDate()));th.setUTCDate(th.getUTCDate()+4-(th.getUTCDay()||7));const wk=Math.ceil(((th-Date.UTC(th.getUTCFullYear(),0,1))/864e5+1)/7);
const is=y0+'-'+String(a.getMonth()+1).padStart(2,'0')+'-'+String(a.getDate()).padStart(2,'0');
show('r','Es:<b class="big">'+a.toLocaleDateString('es-ES',{weekday:'long'})+'</b>'+fmt(a)+'<br>Día '+dy+' del año · semana '+wk+(NF.includes(is)?' · <b>festivo nacional</b>':'')+' · '+(dh==0?'es hoy':dh>0?'faltan '+nf(dh,0)+' días':'hace '+nf(-dh,0)+' días')+h+'</table>');}""", 1)
        P[_k] = tuple(_l)

# --- Nueva (29/11/2026, 21:23): edad del perro y del gato en años humanos, por tamaño, con fecha de nacimiento y etapa de vida ---
S['tools'].insert(6, ("edad-perro-gato", "Edad de tu perro o gato en años humanos", "Su edad equivalente según tamaño, con la fecha de nacimiento, su etapa de vida y su próximo cumpleaños.", ""))
S['aff']["edad-perro-gato"] = amz("pienso perro senior", "Pienso para perros senior") + amz("rascador gato", "Rascadores para gatos") + amz("cama ortopedica perro", "Camas ortopédicas para perros")
P.append(("edad-perro-gato", "Edad de mi perro en años humanos (y de mi gato): calculadora | CalculadoraDías",
"Calcula la edad de tu perro o tu gato en años humanos según su tamaño, con su fecha de nacimiento: equivalencia por la tabla veterinaria y por la fórmula científica, etapa de vida y días hasta su cumpleaños.",
"""<p class="lead">Elige si es perro o gato, su tamaño y su fecha de nacimiento (o los años que tiene): te mostramos su edad equivalente en años humanos, en qué etapa de su vida está y cuánto falta para su cumpleaños.</p>
<div class="card"><div class="row"><div><label for="an">Animal</label><select id="an"><option value="p">Perro</option><option value="g">Gato</option></select></div>
<div><label for="tm">Tamaño adulto (perros)</label><select id="tm"><option value="4">Pequeño (menos de 10 kg)</option><option value="5" selected>Mediano (10-25 kg)</option><option value="6">Grande (25-45 kg)</option><option value="7">Gigante (más de 45 kg)</option></select></div>
<div><label for="fn">Fecha de nacimiento</label><input id="fn" type="date"></div>
<div><label for="ed">O bien, edad en años (si no sabes la fecha)</label><input id="ed" inputmode="decimal" placeholder="por ejemplo 7,5"></div></div>
<p class="note">Si es adoptado y no sabes cuándo nació, pon la edad aproximada que te dijo el veterinario y deja la fecha vacía.</p>
<button onclick="calc()">Calcular edad</button><div class="res" id="r" aria-live="polite"></div></div>
<h2>¿Por qué no se multiplica por 7?</h2><p>La regla de «un año de perro son siete humanos» es un mito cómodo, pero falla en los dos extremos: un perro de un año ya puede tener crías y ha terminado de crecer, como un adolescente de 15 años, y un perro pequeño de 14 años sigue activo, mientras que un gran danés de esa edad sería muy anciano. Los perros y los gatos maduran muy deprisa los dos primeros años y después envejecen más despacio, y en los perros el ritmo depende del tamaño: <b>los grandes envejecen antes</b>.</p>
<h2>Cómo se calcula</h2><p><b>Tabla veterinaria</b> (la más usada en clínicas): el primer año equivale a unos 15 años humanos y el segundo a 9 más (24 en total). A partir de ahí, cada año suma unos <b>4 años humanos en perros pequeños y en gatos</b>, 5 en medianos, 6 en grandes y 7 en gigantes. Los meses antes del año se reparten de forma proporcional.</p>
<p><b>Fórmula logarítmica</b>: un estudio publicado en 2020 en la revista científica <i>Cell Systems</i> comparó los cambios en el ADN con la edad de perros labradores y personas, y propuso: edad humana = 16 × ln(edad del perro) + 31. Da edades más altas en perros jóvenes (un perro de 1 año equivaldría a 31) y más bajas en perros mayores. Se basó en una sola raza, así que la mostramos como referencia, no como cifra exacta.</p>
<table><tr><th>Edad real</th><th>Gato y perro pequeño</th><th>Perro mediano</th><th>Perro grande</th><th>Perro gigante</th></tr>
<tr><td>1 año</td><td>15</td><td>15</td><td>15</td><td>15</td></tr><tr><td>2 años</td><td>24</td><td>24</td><td>24</td><td>24</td></tr>
<tr><td>5 años</td><td>36</td><td>39</td><td>42</td><td>45</td></tr><tr><td>8 años</td><td>48</td><td>54</td><td>60</td><td>66</td></tr>
<tr><td>10 años</td><td>56</td><td>64</td><td>72</td><td>80</td></tr><tr><td>14 años</td><td>72</td><td>84</td><td>96</td><td>—</td></tr></table>
<p><b>Ejemplo:</b> un perro mediano nacido hace 7 años y 6 meses tiene, según la tabla, 24 + 5 × 5,5 = <b>51,5 años humanos</b>; con la fórmula logarítmica, 16 × ln(7,5) + 31 ≈ 63. Está en la etapa adulta madura y, si es de una raza mediana, entrará en la etapa senior hacia los 9 años.</p>
<h2>Etapas de la vida</h2><p>En perros, se considera <b>senior</b> el último cuarto de su esperanza de vida, que va de unos 14 años en razas pequeñas a 8-10 en gigantes. En gatos, las guías veterinarias hablan de cría hasta el año, adulto joven de 1 a 6, adulto maduro de 7 a 10 y senior a partir de 10. A partir de la etapa senior conviene hacer una revisión veterinaria al menos una vez al año. Para fechas concretas, calcula cuántos días faltan para su cumpleaños o para la próxima vacuna con <a href="sumar-dias.html">sumar días a una fecha</a>, o tu propia edad exacta con la <a href="calcular-edad.html">calculadora de edad</a>.</p>""",
[("¿Cuántos años humanos tiene un perro de 1 año?", "Unos 15 según la tabla veterinaria: al año un perro ya es adulto sexualmente y ha terminado o casi terminado de crecer, como un adolescente. Con la fórmula logarítmica del estudio de 2020, unos 31."),
 ("¿Cuántos años humanos tiene un gato de 10 años?", "Unos 56. Los gatos equivalen a 15 años humanos al año de vida, a 24 a los dos años, y después suman unos 4 años humanos por cada año."),
 ("¿Es verdad que un año de perro son 7 años humanos?", "No. Es una simplificación: los perros maduran mucho más deprisa al principio (un año equivale a unos 15) y después envejecen más despacio, y el ritmo depende del tamaño: los perros grandes envejecen antes que los pequeños."),
 ("¿A qué edad un perro es mayor?", "Depende del tamaño: un perro pequeño entra en la etapa senior hacia los 10-11 años, uno mediano hacia los 9, uno grande hacia los 8 y uno gigante hacia los 6-7. En gatos, a partir de los 10 años.")],
"Edad de tu perro o gato en años humanos",
"""const fn=document.getElementById('fn');(function(){const d=new Date();d.setFullYear(d.getFullYear()-7);d.setMonth(d.getMonth()-6);fn.value=d.toISOString().slice(0,10);})();
document.getElementById('ed').addEventListener('input',()=>{if(document.getElementById('ed').value)fn.value='';calc();});
fn.addEventListener('input',()=>{if(fn.value)document.getElementById('ed').value='';calc();});
document.querySelectorAll('#an,#tm').forEach(x=>x.addEventListener('change',()=>calc()));
function calc(){const g=document.getElementById('an').value=='g',k=g?4:+document.getElementById('tm').value,hoy=new Date();hoy.setHours(0,0,0,0);
let a=0,nac=null;if(fn.value){nac=new Date(fn.value+'T00:00:00');a=(hoy-nac)/864e5/365.2425;}else a=v('ed');
if(!(a>0)){show('r','Pon su fecha de nacimiento o su edad en años.');return;}
const h=a<1?15*a:a<2?15+9*(a-1):24+k*(a-2),lg=16*Math.log(a)+31;
const ve={4:14,5:12,6:11,7:9}[k],cr=(!g&&k==7)?1.5:1,sen=g?10:Math.round(ve*0.75);
let et=a<cr?(g?'cría (gatito)':'cachorro'):g?(a<7?'adulto joven':a<10?'adulto maduro':'senior'):(a<3?'adulto joven':a<sen?'adulto maduro':'senior');
const y=Math.floor(a),m=Math.floor((a-y)*12);
let x='Equivale a unos:<b class="big">'+nf(h,0)+' años humanos</b>Edad real: '+y+(y==1?' año':' años')+(m?' y '+m+(m==1?' mes':' meses'):'')+' · Etapa: <b>'+et+'</b>';
if(!g&&a>=1)x+='<br>Con la fórmula logarítmica (estudio de 2020 en labradores): unos '+nf(lg,0)+' años humanos.';
if(!g&&et!='senior')x+='<br>Para su tamaño se considera senior hacia los '+sen+' años.';
if(nac){const c=new Date(hoy.getFullYear(),nac.getMonth(),nac.getDate());if(c<hoy)c.setFullYear(c.getFullYear()+1);const dd=Math.round((c-hoy)/864e5);x+='<br>'+(dd==0?'<b>¡Hoy es su cumpleaños!</b>':'Faltan <b>'+dd+' días</b> para su cumpleaños ('+c.toLocaleDateString('es-ES',{weekday:'long',day:'numeric',month:'long'})+'), cuando cumplirá '+(c.getFullYear()-nac.getFullYear())+' años.')+' Ha vivido '+Math.round((hoy-nac)/864e5).toLocaleString('es-ES')+' días.';}
show('r',x);}
calc();"""))
for _k, _t in enumerate(P):
    if _t[0] == "calcular-edad":
        _l = list(_t)
        _l[1] = "Calcular edad exacta: ¿cuántos años tengo? Años, meses y días vividos | CalculadoraDías"
        _l[2] = "¿Cuántos años tengo? Calcula tu edad exacta en años, meses y días, los días, semanas y horas que has vivido, tu próximo cumpleaños y qué edad tienen en 2026 y 2027 los nacidos cada año."
        _tb = "".join(f"<tr><td>{y}</td><td>{2026-y-1} o {2026-y}</td><td>{2027-y-1} o {2027-y}</td></tr>" for y in range(1950, 2026, 5))
        _l[3] = _l[3] + """<h2>¿Cuántos años tengo si nací en…?</h2><p>Para saber tu edad solo con el año de nacimiento, resta ese año al actual: si ya has cumplido años este año, esa es tu edad; si tu cumpleaños aún no ha llegado, réstale uno. Por ejemplo, alguien nacido en 1990 tiene 36 años en 2026 si ya ha pasado su cumpleaños, y 35 si todavía no.</p>
<table><tr><th>Año de nacimiento</th><th>Edad en 2026</th><th>Edad en 2027</th></tr>""" + _tb + """</table>
<p class="note">El primer número es la edad antes del cumpleaños de ese año y el segundo, después. Para el día exacto, usa la calculadora de arriba.</p>
<p>¿Y tu mascota? Calcula la <a href="edad-perro-gato.html">edad de tu perro o tu gato en años humanos</a> según su tamaño.</p>"""
        _l[4] = list(_l[4]) + [("Si nací en 1990, ¿cuántos años tengo?", "En 2026, 36 años si ya ha pasado tu cumpleaños y 35 si aún no. En 2027 cumplirás 37. Pon tu fecha de nacimiento arriba para la edad exacta en años, meses y días."),
                               ("¿Cómo se calcula la edad con el año de nacimiento?", "Resta el año de nacimiento al año actual y, si todavía no has celebrado el cumpleaños este año, quita uno más. La calculadora lo hace con la fecha exacta y te da también meses y días.")]
        P[_k] = tuple(_l)

# --- Nueva (30/11/2026, 6:23): calcular días cotizados con varios contratos: total sin contar dos veces el pluriempleo, años-meses-días como la vida laboral, días en los últimos 6 años (paro) y en los últimos 15 (jubilación). Tiempo parcial = días completos desde el 1/10/2023 (RDL 2/2023) ---
S['tools'].insert(4, ("calcular-dias-cotizados", "Calcular días cotizados", "Suma tus contratos y calculamos los días, años y meses cotizados, sin contar dos veces el pluriempleo, y lo que te da para el paro y la jubilación.", "Días cotizados"))
S['aff']["calcular-dias-cotizados"] = amz("libro jubilacion pension", "Libros sobre jubilación y pensiones") + amz("archivador documentos A4", "Archivadores para nóminas y contratos")
P.append(("calcular-dias-cotizados", "Calcular días cotizados: años, meses y días de tus contratos | CalculadoraDías",
"Calcula cuántos días has cotizado sumando tus contratos (sin contar dos veces los que se solapan), en años, meses y días como la vida laboral, y cuántos tienes en los últimos 6 años para el paro y para jubilarte.",
"""<p class="lead">Escribe la fecha de alta y de baja de cada trabajo. Sabrás cuántos días has cotizado en total, en años, meses y días, cuántos llevas en los últimos 6 años (lo que cuenta para el paro) y cuánto te falta para los mínimos de la jubilación.</p>
<div class="card"><div id="pers"></div>
<button type="button" id="add" style="background:#fff;color:inherit;border:1px solid #cfd3df;margin-top:10px">+ Añadir otro periodo</button>
<label for="fr">Fecha de referencia (hoy o el día en que te quedas en paro)</label><input id="fr" type="date" data-today>
<button onclick="calc()">Calcular días cotizados</button><div class="res" id="r" aria-live="polite"></div></div>
<p class="note">Las fechas de cada alta y baja vienen en tu <a href="https://portal.seg-social.gob.es/wps/portal/importass/importass/tramites/informeVidaLaboral" rel="noopener" target="_blank">informe de vida laboral</a> de la Seguridad Social. Cálculo orientativo: no incluye días añadidos por otras vías (como los beneficios por cuidado de hijos) ni periodos en otros países.</p>
<h2>Cómo se cuentan los días cotizados</h2><p>Cada periodo de alta cuenta todos sus días naturales, del día de alta al de baja, ambos incluidos, también los fines de semana y los festivos. Si trabajas en dos empresas a la vez (pluriempleo) o tienes un contrato y una alta como autónomo al mismo tiempo, <b>los días que coinciden se cuentan una sola vez</b> para alcanzar los periodos mínimos: la calculadora junta los periodos que se solapan para no sumarlos dos veces. Las vacaciones que te pagan en el finiquito sin disfrutarlas también cotizan, y aparecen en la vida laboral como unos días de alta más después de la baja.</p>
<p><b>Fórmula:</b> días cotizados = suma de (fecha de baja − fecha de alta + 1) de cada periodo, sin repetir los días comunes. Para pasarlo a años, meses y días se usan años de 365 días y meses de 30, como en el informe de vida laboral.</p>
<p><b>Ejemplo:</b> del 1 de septiembre de 2015 al 30 de junio de 2019 son 1.399 días; del 16 de septiembre de 2019 al 31 de marzo de 2023, 1.293 días; y del 2 de mayo de 2023 al 30 de noviembre de 2026, 1.309 días. En total, <b>4.001 días</b>: 10 años, 11 meses y 21 días cotizados.</p>
<h2>¿Cuentan igual los contratos a tiempo parcial?</h2><p>Para la jubilación y las demás pensiones, en las pensiones que se reconocen <b>desde el 1 de octubre de 2023 cada día en alta a tiempo parcial cuenta como un día completo</b>, incluidos los trabajados antes de esa fecha (Real Decreto-ley 2/2023). Lo que sí baja con la media jornada es la base de cotización y, por tanto, la cuantía de la pensión, no el tiempo cotizado. Para el paro, cada día trabajado cuenta como un día cotizado, sea cual sea la jornada.</p>
<h2>Cuántos días necesitas</h2><table><tr><th>Para</th><th>Días cotizados que se piden</th></tr>
<tr><td>Cobrar el paro (prestación contributiva)</td><td>360 días en los 6 años anteriores a quedarte en paro: 120 días de prestación, y 60 más por cada 180 días cotizados de más, hasta 720</td></tr>
<tr><td>Pensión de jubilación</td><td>15 años (5.475 días), 2 de ellos dentro de los últimos 15</td></tr>
<tr><td>Jubilarte a los 65 en 2027</td><td>38 años y 6 meses; si no, la edad ordinaria es 67</td></tr>
<tr><td>Jubilación anticipada voluntaria</td><td>35 años, hasta 2 años antes de tu edad ordinaria</td></tr></table>
<p>Con el resultado, calcula <a href="calcular-paro.html">cuánto paro te corresponde</a> y hasta qué fecha, o <a href="calculadora-jubilacion.html">cuándo te puedes jubilar</a>. Si te vas de la empresa, mira también el <a href="calcular-finiquito.html">finiquito</a> y la <a href="calcular-antiguedad-laboral.html">antigüedad</a> que llevas.</p>""",
[("¿Cómo sé cuántos días he cotizado?", "En el informe de vida laboral de la Seguridad Social, que se descarga gratis en su web o en la app con certificado digital, Cl@ve o un código por SMS. Al final aparece el total de días cotizados y, debajo, cada alta y baja; con esas fechas puedes comprobarlo aquí."),
 ("¿Cuántos días cotizados son un año?", "365. La Seguridad Social pasa los días a años con años de 365 días y meses de 30: 5.475 días son 15 años, y 14.050 días son 38 años y 6 meses."),
 ("¿Se suman los días si trabajo en dos empresas a la vez?", "Para el paro y para llegar a los años mínimos de jubilación, los días que coinciden cuentan una sola vez. Lo que sí se suma es lo cotizado en cada empleo, que mejora la base de cotización y la cuantía de la prestación."),
 ("¿Cuántos días cotizados necesito para cobrar el paro?", "Al menos 360 días en los últimos 6 años, que dan derecho a 120 días de prestación. Con 2.160 días o más en esos 6 años se llega al máximo de 720 días (dos años).")],
"Calcular días cotizados",
DATEJS + """let N=0;const PS=[['2015-09-01','2019-06-30'],['2019-09-16','2023-03-31'],['2023-05-02','']];
function fila(a,b){N++;const d=document.createElement('div');d.className='row';d.innerHTML='<div><label for="a'+N+'">Alta del periodo '+N+'</label><input type="date" id="a'+N+'" class="pa" value="'+(a||'')+'"></div><div><label for="b'+N+'">Baja del periodo '+N+' (vacío si sigues de alta)</label><input type="date" id="b'+N+'" class="pb" value="'+(b||'')+'"></div>';document.getElementById('pers').appendChild(d);}
PS.forEach(x=>fila(x[0],x[1]));document.getElementById('add').onclick=()=>{fila('','');document.getElementById('a'+N).focus();};
document.getElementById('pers').addEventListener('input',()=>calc());document.getElementById('pers').addEventListener('change',()=>calc());
const dn=s=>{if(!s)return null;const [y,m,d]=s.split('-').map(Number);return Date.UTC(y,m-1,d)/864e5;};
const amd=d=>{const y=Math.floor(d/365),m=Math.floor(d%365/30),r=d%365%30;return y+(y==1?' año, ':' años, ')+m+(m==1?' mes y ':' meses y ')+r+(r==1?' día':' días');};
function cuenta(I,a,b){let s=0;I.forEach(x=>{const i=Math.max(x[0],a),f=Math.min(x[1],b);if(f>=i)s+=f-i+1;});return s;}
function calc(){const fr=document.getElementById('fr').value,R=dn(fr)||Math.floor(Date.now()/864e5);let I=[],bad=0,tot=0;
document.querySelectorAll('#pers .row').forEach(r=>{const a=dn(r.querySelector('.pa').value);let b=dn(r.querySelector('.pb').value);if(a===null)return;if(b===null)b=R;b=Math.min(b,R);if(b<a){bad++;return;}I.push([a,b]);tot+=b-a+1;});
if(!I.length){show('r','Escribe al menos una fecha de alta'+(bad?' (revisa que la baja no sea anterior al alta o a la fecha de referencia)':'')+'.');return;}
I.sort((x,y)=>x[0]-y[0]);const M=[];I.forEach(x=>{const l=M[M.length-1];if(l&&x[0]<=l[1]+1)l[1]=Math.max(l[1],x[1]);else M.push([x[0],x[1]]);});
const d=cuenta(M,-1e9,R),rd=new Date(R*864e5),y6=Date.UTC(rd.getUTCFullYear()-6,rd.getUTCMonth(),rd.getUTCDate())/864e5+1,y15=Date.UTC(rd.getUTCFullYear()-15,rd.getUTCMonth(),rd.getUTCDate())/864e5+1,d6=cuenta(M,y6,R),d15=cuenta(M,y15,R);
let h='Días cotizados:<b class="big">'+d.toLocaleString('es-ES')+' días</b>'+amd(d)+(tot>d?' · Hay '+(tot-d).toLocaleString('es-ES')+' días en los que coinciden dos periodos: se cuentan una sola vez.':'')+(bad?'<br><b>Ojo:</b> hemos dejado fuera '+bad+' periodo(s) con la baja antes del alta.':'');
const pr=d6<360?0:Math.min(720,120+Math.floor((d6-360)/180)*60);
h+='<br><br><b>Paro:</b> en los últimos 6 años tienes <b>'+d6.toLocaleString('es-ES')+' días</b>. '+(pr?'Te corresponderían <b>'+pr+' días de prestación</b>'+(pr<720?'; con '+(360+(pr/60-1)*180-d6)+' días más cotizados pasarías a '+(pr+60)+'.':' (el máximo).'):'Necesitas 360 para cobrar la prestación contributiva: te faltan '+(360-d6)+'.')+' <a href="calcular-paro.html">Calcula hasta cuándo lo cobras</a>.';
h+='<br><b>Jubilación:</b> '+(d>=5475?'ya tienes los 15 años mínimos para la pensión'+(d15>=730?' y al menos 2 años dentro de los últimos 15.':', pero necesitas 2 años cotizados dentro de los últimos 15 (tienes '+d15+' días).'):'para la pensión mínima de 15 años (5.475 días) te faltan <b>'+(5475-d).toLocaleString('es-ES')+' días</b>.')+(d<14050?' Para jubilarte a los 65 en 2027 hacen falta 38 años y 6 meses: llevas un '+nf(d/14050*100,0)+' %.':' Ya tienes los 38 años y 6 meses para jubilarte a los 65.')+' <a href="calculadora-jubilacion.html">Calcula tu fecha de jubilación</a>.';
if(M.length>1){h+='<table><tr><th>Periodo (sin solapes)</th><th>Días</th></tr>'+M.map(x=>{const f=t=>new Date(t*864e5).toLocaleDateString('es-ES',{timeZone:'UTC'});return '<tr><td>'+f(x[0])+' – '+f(x[1])+'</td><td>'+(x[1]-x[0]+1).toLocaleString('es-ES')+'</td></tr>';}).join('')+'</table>';}
show('r',h);}
calc();"""))
for _k, _t in enumerate(P):
    if _t[0] in ("calcular-paro", "calculadora-jubilacion", "calcular-antiguedad-laboral"):
        _l = list(_t)
        _l[3] = _l[3] + '<p>¿No sabes cuántos días llevas cotizados? <a href="calcular-dias-cotizados.html">Calcula tus días cotizados</a> sumando tus contratos con las fechas de la vida laboral, sin contar dos veces los que se solapan.</p>'
        P[_k] = tuple(_l)

# --- Mejora (30/11/2026, 6:23), por Search Console (portada en posición 21 y la marca «calculadoradias» en la 7): título, H1 y entradilla con «calculadora de días», la búsqueda principal del nicho ---
S['home_title'] = "Calculadora de días: hábiles, naturales, entre fechas y plazos | CalculadoraDías"
S['home_desc'] = "Calculadora de días gratis: cuenta los días entre dos fechas (naturales o hábiles), suma días a una fecha, calcula plazos, días cotizados y cuántos días faltan. Con el calendario laboral 2027 del BOE."
S['home_h1'] = "Calculadora de días: hábiles, naturales y entre fechas"
S['home_intro'] = S['home_intro'].replace('<p class="lead">Cuenta días naturales y hábiles, calcula plazos, tu edad exacta o cuántos días faltan para cualquier fecha. Todo funciona en tu navegador, sin registros.</p>',
    '<p class="lead">Calculadora de días gratis: cuenta los <a href="dias-entre-fechas.html">días entre dos fechas</a>, los <a href="dias-habiles.html">días hábiles</a> sin fines de semana ni festivos, <a href="sumar-dias.html">suma días a una fecha</a> para un plazo o mira <a href="cuantos-dias-faltan.html">cuántos días faltan</a> para cualquier fecha. Todo funciona en tu navegador, sin registros.</p>', 1)

# --- Mejora (01/12/2026, 6:23): calculadora de vacaciones orientada a «¿cuántos días de vacaciones me quedan?» (búsqueda de diciembre): título, H1, días naturales y laborables que quedan hasta el 31/12 y si da tiempo a cogerlas, y cómo aprovecharlas en Navidad ---
_set("calculadora-vacaciones", 1, "¿Cuántos días de vacaciones me quedan? Calculadora de vacaciones 2026 y 2027 | CalculadoraDías")
_set("calculadora-vacaciones", 2, "Calcula cuántos días de vacaciones te quedan este año según lo trabajado (30 naturales o 22 laborables), si te da tiempo a cogerlos antes del 31 de diciembre y cuánto valen en el finiquito.")
_set("calculadora-vacaciones", 5, "¿Cuántos días de vacaciones me quedan? Calculadora 2026")
_set("calculadora-vacaciones", 6, lambda js: js.replace(
 "const fin=new Date(b.getFullYear(),11,31),rest=diff(today,fin);if(p>0&&rest>=0&&rest<62&&b.getFullYear()==today.getFullYear())h+='<br>Quedan <b>'+rest+' días</b> para el 31 de diciembre: revisa si tu convenio permite pasarlas al año que viene.';",
 "const fin=new Date(b.getFullYear(),11,31),rest=diff(today,fin);if(p>0&&rest>=0&&rest<62&&b.getFullYear()==today.getFullYear()){let lab=0;for(let i=0;i<=rest;i++){const x=new Date(today.getFullYear(),today.getMonth(),today.getDate()+i),w=x.getDay();if(w>0&&w<6&&!NAT.includes(iso(x)))lab++;}const nec=s=='30'?p*22/30:p;h+='<br>Hasta el 31 de diciembre quedan <b>'+(rest+1)+' días naturales</b> y <b>'+lab+' laborables</b> (de lunes a viernes, sin festivos nacionales). '+(nec<=lab?'Aún te da tiempo a cogerlas: acuerda las fechas con la empresa cuanto antes.':'No te da tiempo a cogerlas todas este año: pregunta si tu convenio o la empresa permiten pasar el resto a enero.');}",
) if "rest<62" in js else (_ for _ in ()).throw(AssertionError("vacaciones js")))
_add("calculadora-vacaciones", "<h2>¿Se pierden las vacaciones", """<h2>¿Cuántos días de vacaciones me quedan en diciembre de 2026?</h2><p>Pon en la calculadora el día en que empezaste a trabajar este año y los días que ya has cogido: te dice los días que te quedan y si caben antes del 31 de diciembre. Desde el martes 1 de diciembre de 2026 quedan <b>31 días naturales</b> y <b>21 laborables</b> (de lunes a viernes, sin el 8 y el 25, festivos nacionales). Si te quedan más, lo normal es que se pierdan salvo que tu convenio o la empresa permitan pasarlos a enero.</p>
<table><tr><th>Para aprovechar los días que te quedan</th><th>Pides</th><th>Tienes libre</th></tr>
<tr><td>Puente de la Inmaculada (martes 8)</td><td>Lunes 7 de diciembre, si en tu comunidad no es festivo</td><td>Del sábado 5 al martes 8: 4 días</td></tr>
<tr><td>Entre Navidad y Año Nuevo (los dos en viernes)</td><td>Del lunes 28 al jueves 31 de diciembre: 4 días</td><td>Del viernes 25 de diciembre al domingo 3 de enero: 10 días</td></tr>
<tr><td>Navidades completas</td><td>Del 21 al 24 y del 28 al 31 de diciembre: 8 días</td><td>Del sábado 19 de diciembre al domingo 3 de enero: 16 días</td></tr></table>
<p>Para el año que viene, mira los <a href="puentes-2027.html">puentes de 2027</a> y el <a href="calendario-laboral-2027.html">calendario laboral 2027</a> de tu comunidad.</p>
<h2>¿Se pierden las vacaciones""")
_set("calculadora-vacaciones", 4, lambda f: [("¿Cuántos días de vacaciones me quedan?", "Los generados (días trabajados ÷ 365 × días de vacaciones al año) menos los que ya has disfrutado. Si trabajas todo el año con 30 días naturales y has cogido 18, te quedan 12. La calculadora te dice además cuántos días laborables quedan hasta el 31 de diciembre para saber si te da tiempo a cogerlos.")] + list(f) + [("¿Cuántos días laborables quedan para acabar 2026?", "Desde el 1 de diciembre de 2026 quedan 21 días laborables de lunes a viernes, sin contar el 8 y el 25 de diciembre, festivos nacionales. Si en tu comunidad el 7 de diciembre es festivo, uno menos.")])

# --- Mejora (01/12/2026, segunda pasada por visitas): calculadora de jubilación (2 vistas): título con 2027 y anticipada, pasos antes de pedirla y FAQ por año de nacimiento ---
_set("calculadora-jubilacion", 1, "Calculadora de jubilación 2027: ¿cuándo me jubilo? Edad exacta y anticipada | CalculadoraDías")
_set("calculadora-jubilacion", 2, "¿Cuándo me jubilo? Calcula el día exacto de tu jubilación con tu fecha de nacimiento y tus años cotizados: 65 años con 38 años y 6 meses cotizados o 67 en 2027, y desde cuándo puedes pedir la anticipada.")
_add("calculadora-jubilacion", "<p>¿No sabes cuántos días llevas cotizados?", """<h2>Qué hacer antes de pedir la jubilación</h2><ol><li><b>Descarga tu informe de vida laboral</b> y comprueba que están todos tus contratos y periodos de paro. Si falta alguno, reclámalo cuanto antes: cada mes cuenta para llegar a los 38 años y 6 meses.</li><li><b>Calcula la fecha con esta calculadora</b> y, si te interesa adelantarla, mira desde cuándo podrías pedir la anticipada.</li><li><b>Simula la pensión</b> en Tu Seguridad Social: con tus bases de cotización reales te da la cuantía estimada con y sin adelanto.</li><li><b>Si dejas la empresa</b>, revisa lo que te deben: vacaciones pendientes y pagas extra en el <a href="calcular-finiquito.html">finiquito</a>.</li></ol>
<p>¿No sabes cuántos días llevas cotizados?""")
_set("calculadora-jubilacion", 4, lambda f: list(f) + [("Nací en 1962, ¿cuándo me jubilo?", "Cumples 65 en 2027, cuando ya rige la regla final: a los 65 si para entonces tienes 38 años y 6 meses cotizados y, si no, a los 67 (en 2029), o antes en cuanto completes ese periodo cotizado. Con 35 años cotizados podrías pedir la anticipada voluntaria hasta 2 años antes de tu edad ordinaria. Pon tu fecha exacta y tus años cotizados para ver el día."),
 ("¿Cuándo me jubilo si nací en 1960 o 1961?", "Depende del año en que cumplas la edad: en 2026 la edad ordinaria es 66 años y 10 meses (o 65 con 38 años y 3 meses cotizados), y desde 2027, 67 años (o 65 con 38 años y 6 meses). Por eso dos personas nacidas el mismo año pueden jubilarse con reglas distintas: la calculadora lo comprueba mes a mes con tu fecha de nacimiento.")])

# --- Mejora (02/12/2026, 6:23): Lotería de Navidad y del Niño (temporada: sorteos del 22/12 y 6/1). Título con «del Niño», tabla de premios del Niño por décimo con lo que se queda Hacienda (mismos importes que la calculadora) y FAQ del Niño ---
_set("premio-loteria-navidad", 1, "Lotería de Navidad y del Niño: premio neto tras Hacienda (calculadora) | CalculadoraDías")
_set("premio-loteria-navidad", 2, "Calcula cuánto cobras limpio de tu décimo o participación de la Lotería de Navidad (22/12/2026) o del Niño (6/1/2027): lo que se queda Hacienda (20 % desde 40.000 €), tabla de premios y hasta cuándo cobrar.")
_add("premio-loteria-navidad", "<h2>Plazos y dónde cobrar</h2>", """<h2>Premios de la Lotería del Niño por décimo</h2><p>El sorteo del Niño se celebra el <b>miércoles 6 de enero de 2027</b> y tributa igual que el de Navidad: 20 % sobre lo que pase de 40.000 € por décimo. Como sus premios son más pequeños, solo el primero y el segundo pagan a Hacienda.</p>
<table><tr><th>Premio del Niño (por décimo)</th><th>Bruto</th><th>Hacienda</th><th>Te queda</th></tr>
<tr><td>Primer premio</td><td>200.000 €</td><td>32.000 €</td><td><b>168.000 €</b></td></tr>
<tr><td>Segundo premio</td><td>75.000 €</td><td>7.000 €</td><td><b>68.000 €</b></td></tr>
<tr><td>Tercer premio</td><td>25.000 €</td><td>0 €</td><td><b>25.000 €</b></td></tr>
<tr><td>Terminación de 4 / 3 / 2 cifras</td><td>350 / 100 / 40 €</td><td>0 €</td><td>íntegro</td></tr>
<tr><td>Reintegro</td><td>20 €</td><td>0 €</td><td>20 €</td></tr></table>
<p><b>Ejemplo:</b> llevas una participación de 5 € del primer premio del Niño. Te corresponden 50.000 € (la cuarta parte de 200.000 €) con 10.000 € exentos: Hacienda retiene el 20 % de 40.000 €, es decir 8.000 €, y cobras <b>42.000 €</b>. Para cualquier otro caso, elige «Lotería del Niño» en la calculadora de arriba.</p>
<h2>Plazos y dónde cobrar</h2>""")
_set("premio-loteria-navidad", 4, lambda f: list(f) + [("¿Cuánto se queda Hacienda del primer premio del Niño?", "De un décimo de 20 € premiado con el primer premio del Niño (200.000 €), los primeros 40.000 € están exentos y el resto paga el 20 %: Hacienda retiene 32.000 € y cobras 168.000 €. El tercer premio (25.000 € por décimo) no paga nada."),
    ("¿Cuándo es el sorteo de la Lotería del Niño 2027?", "El miércoles 6 de enero de 2027, día de Reyes, por la mañana. Los premios se pueden cobrar hasta el 6 de abril de 2027.")])
S['home_intro'] = S['home_intro'].replace('<a href="premio-loteria-navidad.html">Lotería de Navidad</a>', '<a href="premio-loteria-navidad.html">Lotería de Navidad y del Niño</a>', 1)

# --- Mejoras (10/12/2026, 6:23; foco de Pedro en visitas y AdSense): las tres páginas de temporada con más visitas.
#     Lotería (6 vistas): probabilidad de premio y reparto con el dossier oficial de Navidad 2026 de Loterías y Apuestas del Estado (205 series, 15.304 premios por serie, 70 % a premios).
#     Paga extra (7 vistas): título con «cuánto cobro y cuándo se cobra», tabla de neto por IRPF, cuándo la cobran trabajadores, funcionarios, pensionistas y parados.
#     Puentes 2027 (7 vistas): tabla de todos los puentes nacionales con qué días pedir y días libres seguidos (fechas comprobadas con el calendario y FEST27). ---
_add("premio-loteria-navidad", "<h2>Plazos y dónde cobrar</h2>", """<h2>¿Qué probabilidad hay de que te toque la Lotería de Navidad?</h2>
<p>En el sorteo del 22 de diciembre de 2026 hay <b>100.000 números</b> y <b>205 series</b> de cada número. Según el dossier oficial de Loterías y Apuestas del Estado, cada serie reparte <b>15.304 premios</b>, así que la probabilidad de que un décimo tenga algún premio es del <b>15,3 %</b>. Pero 9.999 de esos premios son el reintegro (te devuelven los 20 €): sin contarlo, la probabilidad de ganar dinero es del <b>5,3 %</b>, y la de que te toque el Gordo, de 1 entre 100.000 (0,001 %).</p>
<table><tr><th>Lo que te puede tocar en un décimo</th><th>Números premiados</th><th>Probabilidad</th></tr>
<tr><td>El Gordo (400.000 €)</td><td>1</td><td>0,001 %</td></tr>
<tr><td>Segundo, tercero, cuartos y quintos premios</td><td>12</td><td>0,012 %</td></tr>
<tr><td>Pedrea, aproximaciones, centenas y dos últimas cifras (de 100 € a 2.000 €)</td><td>5.292</td><td>5,3 %</td></tr>
<tr><td>Reintegro (20 €)</td><td>9.999</td><td>10 %</td></tr>
<tr><td><b>Algún premio</b></td><td><b>15.304</b></td><td><b>15,3 %</b></td></tr></table>
<p>De lo que se recauda, el <b>70 %</b> se reparte en premios: de una emisión de 4.100 millones de euros, 2.870 millones van a premios. Dicho de otra forma, por cada décimo de 20 € se devuelven de media 14 € en premios, antes de la parte de Hacienda. El sorteo empieza a las 8:30 y dura unas cuatro horas.</p>
<p class="note">Fuente: <a href="https://www.loteriasyapuestas.es/f/loterias/documentos/Loter%C3%ADa%20Nacional/Dossier%20de%20prensa/DOSSIER-NAVIDAD-2026.pdf" rel="noopener" target="_blank">dossier del Sorteo Extraordinario de Navidad 2026</a>, Loterías y Apuestas del Estado.</p>
<h2>Plazos y dónde cobrar</h2>""")
_set("premio-loteria-navidad", 4, lambda f: list(f) + [
    ("¿Qué probabilidad hay de que me toque algo en la Lotería de Navidad?", "Un 15,3 %: hay 15.304 premios por cada 100.000 números de una serie, según el dossier oficial de 2026. Sin contar el reintegro, que solo te devuelve lo jugado, la probabilidad de ganar dinero es del 5,3 %, y la del Gordo, de 1 entre 100.000."),
    ("¿A qué hora empieza el sorteo de la Lotería de Navidad?", "El martes 22 de diciembre de 2026 a las 8:30, cuando se constituye la mesa del sorteo. Dura unas cuatro horas; el Gordo puede salir en cualquier momento.")])

_set("paga-extra-navidad", 1, "Paga extra de Navidad 2026: cuánto cobro y cuándo se cobra (calculadora por días trabajados) | CalculadoraDías")
_set("paga-extra-navidad", 2, "Calcula cuánto cobras de paga extra de Navidad 2026 en bruto y en neto: proporcional a los días trabajados si entraste este año, jornada parcial e IRPF. Y cuándo se cobra si eres trabajador, funcionario, pensionista o estás en el paro.")
_add("paga-extra-navidad", "<h2>Impuestos y cuándo se cobra</h2>", """<h2>¿Cuánto me queda limpio de la paga extra?</h2>
<p>Como la paga extra no lleva cotización a la Seguridad Social en el mes en que se cobra, el neto es la paga bruta menos la retención de IRPF de tu nómina. Por eso la extra suele «lucir» más que una nómina normal del mismo importe.</p>
<table><tr><th>Paga extra bruta</th><th>IRPF 10 %</th><th>IRPF 15 %</th><th>IRPF 20 %</th></tr>
<tr><td>1.200 €</td><td>1.080 €</td><td>1.020 €</td><td>960 €</td></tr>
<tr><td>1.500 €</td><td>1.350 €</td><td>1.275 €</td><td>1.200 €</td></tr>
<tr><td>2.000 €</td><td>1.800 €</td><td>1.700 €</td><td>1.600 €</td></tr>
<tr><td>2.500 €</td><td>2.250 €</td><td>2.125 €</td><td>2.000 €</td></tr></table>
<h2>¿Cuándo se cobra la paga extra de Navidad 2026?</h2>
<ul><li><b>Trabajadores por cuenta ajena:</b> cuando diga tu convenio; lo normal es antes de Navidad, en una nómina aparte o junto con la de diciembre.</li>
<li><b>Funcionarios y empleados públicos:</b> con la nómina de diciembre.</li>
<li><b>Pensionistas:</b> con la pensión de noviembre, que se cobra a finales de ese mes.</li>
<li><b>En el paro:</b> la prestación contributiva por desempleo no tiene pagas extra, porque su parte proporcional ya va incluida en la base con la que se calcula.</li>
<li><b>Con las pagas prorrateadas:</b> ya cobras una doceava parte cada mes, así que en diciembre no hay paga aparte.</li></ul>
<h2>Impuestos y cuándo se cobra</h2>""")
_set("paga-extra-navidad", 4, lambda f: list(f) + [
    ("¿Cobro paga extra si estoy en el paro?", "No. La prestación contributiva por desempleo se paga en 12 mensualidades sin pagas extra, porque la parte proporcional de las pagas ya está incluida en la base reguladora. Si te despidieron este año, la parte de la paga que generaste en la empresa te la deben pagar en el finiquito."),
    ("¿Cuánto es la paga extra si cobro 1.500 € brutos?", "Si tu convenio fija la paga extra igual que el salario mensual y has trabajado todo el año, 1.500 € brutos. Con una retención de IRPF del 15 %, te llegan 1.275 € netos, porque ese mes no se descuenta Seguridad Social.")])

_add("puentes-2027", "<h2>Los puentes de 2027 en toda España</h2>", """<h2>Todos los puentes de 2027 de un vistazo</h2>
<div style="overflow-x:auto"><table><tr><th>Puente</th><th>Festivo</th><th>Días que pedir</th><th>Días libres seguidos</th></tr>
<tr><td>Año Nuevo</td><td>Viernes 1 de enero</td><td>Ninguno</td><td>3 (del 1 al 3 de enero)</td></tr>
<tr><td>Reyes</td><td>Miércoles 6 de enero</td><td>Lunes 4 y martes 5</td><td>6 (del 1 al 6 de enero)</td></tr>
<tr><td>Semana Santa</td><td>Jueves 25 y Viernes 26 de marzo</td><td>Ninguno</td><td>4 (5 donde el Lunes de Pascua es festivo)</td></tr>
<tr><td>Fiesta Nacional</td><td>Martes 12 de octubre</td><td>Lunes 11</td><td>4 (del 9 al 12 de octubre)</td></tr>
<tr><td>Todos los Santos</td><td>Lunes 1 de noviembre</td><td>Ninguno</td><td>3 (del 30 de octubre al 1 de noviembre)</td></tr>
<tr><td>Constitución e Inmaculada</td><td>Lunes 6 y miércoles 8 de diciembre</td><td>Martes 7 (o 7, 9 y 10)</td><td>5 (del 4 al 8) o 9 (del 4 al 12 de diciembre)</td></tr>
<tr><td>1 de mayo, 15 de agosto y Navidad</td><td>Sábado, domingo y sábado</td><td>—</td><td>Sin puente salvo traslado en tu comunidad</td></tr></table></div>
<p>Con solo <b>4 días de vacaciones</b> (4 y 5 de enero, 11 de octubre y 7 de diciembre) encadenas 6 + 4 + 5 = <b>15 días libres</b>. Para saber cuántos días de vacaciones te quedan de este año, usa la <a href="calculadora-vacaciones.html">calculadora de vacaciones</a>, y para la cuenta atrás hasta el próximo festivo, <a href="cuantos-dias-faltan.html">¿cuántos días faltan?</a></p>
<h2>Los puentes de 2027 en toda España</h2>""")
_set("puentes-2027", 1, "Puentes 2027 en España: todos los puentes por comunidades y qué días pedir de vacaciones | CalculadoraDías")
_set("puentes-2027", 4, lambda f: list(f) + [
    ("¿Hay puente de Reyes en 2027?", "Sí: el 6 de enero de 2027 es miércoles. Pidiendo el lunes 4 y el martes 5 enlazas con Año Nuevo (viernes 1) y tienes 6 días libres seguidos, del 1 al 6 de enero. Si prefieres después, pide el jueves 7 y el viernes 8 y descansas del 6 al 10.")])

import re as _re_f
S['home_intro'] = _re_f.sub(r'<nav class="share" aria-label="Lo más buscado estos días">.*?</nav>',
    '<nav class="share" aria-label="Lo más buscado estos días"><span>Lo más buscado estos días:</span><a href="premio-loteria-navidad.html">Lotería del Niño</a><a href="cuantos-dias-faltan.html">Días para Nochevieja y Reyes</a><a href="calendario-laboral-2027.html">Calendario laboral 2027</a><a href="puentes-2027.html">Puentes 2027</a><a href="dias-entre-fechas.html">Días entre fechas</a><a href="semana-del-ano.html">Semana del año</a></nav>',
    S['home_intro'], count=1, flags=_re_f.S)

# --- Mejoras (10/12/2026, ejecución extra pedida por Pedro): las dos páginas de herramienta más cortas.
#     Semana del año: semanas de diciembre de 2026 y enero de 2027 (comprobadas con ISO 8601) y FAQ de Navidad.
#     Sumar días: tabla «desde hoy» que se calcula al abrir la página (7 a 365 días naturales) y ejemplos de plazos. ---
_add("semana-del-ano", "<h2>Semana del año en Excel", """<h2>Semanas de diciembre de 2026 y enero de 2027</h2>
<table><tr><th>Semana</th><th>Del lunes</th><th>Al domingo</th><th>Qué cae</th></tr>
<tr><td>49 de 2026</td><td>30 de noviembre</td><td>6 de diciembre</td><td>Día de la Constitución (domingo)</td></tr>
<tr><td>50 de 2026</td><td>7 de diciembre</td><td>13 de diciembre</td><td>Inmaculada (martes 8)</td></tr>
<tr><td>51 de 2026</td><td>14 de diciembre</td><td>20 de diciembre</td><td>Última semana completa antes de Navidad</td></tr>
<tr><td>52 de 2026</td><td>21 de diciembre</td><td>27 de diciembre</td><td>Lotería (martes 22), Nochebuena y Navidad (viernes 25)</td></tr>
<tr><td>53 de 2026</td><td>28 de diciembre</td><td>3 de enero de 2027</td><td>Nochevieja y Año Nuevo (viernes 1)</td></tr>
<tr><td>1 de 2027</td><td>4 de enero</td><td>10 de enero</td><td>Reyes (miércoles 6) y sorteo del Niño</td></tr>
<tr><td>2 de 2027</td><td>11 de enero</td><td>17 de enero</td><td>Primera semana sin festivos del año</td></tr></table>
<p>Fíjate en que el 1, el 2 y el 3 de enero de 2027 todavía pertenecen a la <b>semana 53 de 2026</b>. Si en tu empresa planificáis por número de semana, comprueba qué año pone el calendario antes de apuntar una entrega a principios de enero.</p>
<h2>Semana del año en Excel""")
_set("semana-del-ano", 4, lambda f: list(f) + [
    ("¿En qué semana cae la Navidad de 2026?", "En la semana 52 de 2026, que va del lunes 21 al domingo 27 de diciembre: incluye el sorteo de la Lotería (martes 22), Nochebuena (jueves 24) y Navidad (viernes 25). Nochevieja y Año Nuevo caen en la semana 53."),
    ("¿Cuántas semanas quedan para acabar el año?", "Mira arriba la semana de hoy: 2026 tiene 53 semanas ISO, así que resta tu semana de 53. A partir del lunes 4 de enero de 2027 empieza la semana 1 del año nuevo.")])

_add("sumar-dias", "<h2>Plazos más habituales</h2>", """<h2>¿Qué fecha será dentro de…? (desde hoy)</h2>
<p>Fechas contando días naturales desde hoy, sin incluir el día de hoy. Se calculan solas cada vez que abres la página.</p>
<div style="overflow-x:auto"><table id="dh"><tr><th>Dentro de</th><th>Fecha</th></tr><tr><td colspan="2">Calculando…</td></tr></table></div>
<script>(function(){var t=document.getElementById('dh');if(!t)return;var d0=new Date();d0.setHours(12,0,0,0);var N=[7,10,14,15,20,30,45,60,90,100,120,180,365],h='<tr><th>Dentro de</th><th>Fecha</th></tr>';
N.forEach(function(n){var d=new Date(d0.getTime());d.setDate(d.getDate()+n);h+='<tr><td>'+n+' días</td><td>'+d.toLocaleDateString('es-ES',{weekday:'long',day:'numeric',month:'long',year:'numeric'})+'</td></tr>';});t.innerHTML=h;})();</script>
<p>Para un plazo en días <b>hábiles</b>, elige «Hábiles» en la calculadora de arriba: salta los fines de semana y los festivos nacionales, y puedes añadir los de tu comunidad y tu municipio, que están en el <a href="calendario-laboral-2027.html">calendario laboral 2027</a>.</p>
<h2>Plazos más habituales</h2>""")
_set("sumar-dias", 4, lambda f: list(f) + [
    ("¿Qué día será dentro de 15 días?", "Mira la tabla «¿Qué fecha será dentro de…?», que se calcula desde hoy al abrir la página, o pon cualquier fecha y 15 días en la calculadora. Si los 15 días son hábiles, elige «Hábiles» y descontará fines de semana y festivos.")])

# --- Mejora (10/12/2026, «retoma» de Pedro): finiquito (5 vistas; fin de año, muchos contratos terminan el 31/12): fin de contrato temporal con sus 12 días por año, qué hacer antes de firmar y plazos para reclamar (ET arts. 49.1.c y 59) ---
_add("calcular-finiquito", "<h2>Finiquito e indemnización no son lo mismo</h2>", """<h2>Si se te acaba un contrato temporal</h2>
<p>Muchos contratos terminan el 31 de diciembre. Al terminar un contrato temporal, además del finiquito, tienes derecho a una <b>indemnización de 12 días de salario por año trabajado</b> (artículo 49.1.c del Estatuto de los Trabajadores), salvo en los contratos de interinidad o sustitución y los formativos. Ejemplo: con 1.800 € al mes más dos pagas (unos 69 € de salario diario) y 8 meses de contrato, son 12 × 8 ÷ 12 = 8 días: unos <b>550 €</b> además del finiquito. Si el contrato no cumplía los requisitos de temporalidad o encadenaste contratos, puede que en realidad fuese indefinido: consulta a un abogado laboralista o a tu sindicato.</p>
<h2>Antes de firmar el finiquito</h2><ul>
<li>Pide el documento con antelación y <b>revisa cada concepto</b> con esta calculadora: días del mes, vacaciones y pagas extra.</li>
<li>Si no estás de acuerdo, puedes firmar poniendo <b>«no conforme»</b> o «recibí»: así dejas constancia de que lo recibes pero no aceptas el importe.</li>
<li>Puedes pedir que esté presente un <b>representante de los trabajadores</b> en la firma (artículo 49.2 del Estatuto).</li>
<li>Para reclamar cantidades tienes <b>un año</b>; para impugnar un despido, solo <b>20 días hábiles</b>: cuéntalos con la calculadora de <a href="plazos-procesales.html">plazos procesales</a>.</li></ul>
<p>Si te despiden, calcula aparte la <a href="indemnizacion-despido.html">indemnización por despido</a> y lo que cobrarás de <a href="calcular-paro.html">paro</a>.</p>
<h2>Finiquito e indemnización no son lo mismo</h2>""")
_set("calcular-finiquito", 4, lambda f: list(f) + [
    ("¿Cuánto me corresponde al acabar un contrato temporal?", "El finiquito (días del último mes, vacaciones no disfrutadas y parte de las pagas extra) y, además, una indemnización de 12 días de salario por año trabajado, salvo en contratos de interinidad, sustitución o formativos. Con 8 meses de contrato son 8 días de salario."),
    ("¿Qué pasa si firmo el finiquito y no estoy de acuerdo?", "Si firmas poniendo «no conforme», dejas constancia de que no aceptas el importe y podrás reclamar la diferencia. Para reclamar cantidades tienes un año desde que termina el contrato; si es un despido, solo 20 días hábiles para impugnarlo.")])

# --- Mejoras (10/12/2026, Pedro: «AHORA»): calendario laboral 2027 (6 vistas): días laborables de cada mes con los festivos comunes a toda España (comprobado con el calendario: 254 sin festivos autonómicos ni locales);
#     días entre fechas (6 vistas): días de cada mes de 2026 y 2027 y días hábiles de diciembre y enero ---
_add("calendario-laboral-2027", "<h2>Festivos de 2027 que caen en fin de semana</h2>", """<h2>Días laborables de cada mes en 2027</h2>
<p>Días de lunes a viernes de cada mes, menos los <b>siete festivos comunes a toda España que caen entre semana</b> (1 y 6 de enero, Viernes Santo, 12 de octubre, 1 de noviembre, 6 y 8 de diciembre). A esta cifra réstale los festivos de tu comunidad y tus dos locales: la calculadora de arriba lo hace por ti.</p>
<div style="overflow-x:auto"><table><tr><th>Mes</th><th>Días</th><th>Lunes a viernes</th><th>Festivos comunes entre semana</th><th>Laborables</th></tr>
<tr><td>Enero</td><td>31</td><td>21</td><td>2</td><td>19</td></tr><tr><td>Febrero</td><td>28</td><td>20</td><td>0</td><td>20</td></tr>
<tr><td>Marzo</td><td>31</td><td>23</td><td>1</td><td>22</td></tr><tr><td>Abril</td><td>30</td><td>22</td><td>0</td><td>22</td></tr>
<tr><td>Mayo</td><td>31</td><td>21</td><td>0</td><td>21</td></tr><tr><td>Junio</td><td>30</td><td>22</td><td>0</td><td>22</td></tr>
<tr><td>Julio</td><td>31</td><td>22</td><td>0</td><td>22</td></tr><tr><td>Agosto</td><td>31</td><td>22</td><td>0</td><td>22</td></tr>
<tr><td>Septiembre</td><td>30</td><td>22</td><td>0</td><td>22</td></tr><tr><td>Octubre</td><td>31</td><td>21</td><td>1</td><td>20</td></tr>
<tr><td>Noviembre</td><td>30</td><td>22</td><td>1</td><td>21</td></tr><tr><td>Diciembre</td><td>31</td><td>23</td><td>2</td><td>21</td></tr>
<tr><td><b>Total</b></td><td><b>365</b></td><td><b>261</b></td><td><b>7</b></td><td><b>254</b></td></tr></table></div>
<p>Al restar los festivos de tu comunidad que caen entre semana (normalmente 3 o 4), en la mayoría de comunidades quedan <b>251 días laborables</b>, y unos 249 si además tienes dos fiestas locales entre semana. Para pasarlos a horas de trabajo usa <a href="horas-trabajo-2027.html">horas de trabajo en 2027</a>, y para contar los días hábiles de un plazo concreto, <a href="dias-habiles.html">días hábiles entre dos fechas</a>.</p>
<h2>Festivos de 2027 que caen en fin de semana</h2>""")
_set("calendario-laboral-2027", 4, lambda f: list(f) + [
    ("¿Cuántos días laborables tiene enero de 2027?", "19 días en toda España: enero tiene 21 días de lunes a viernes, y el 1 (viernes) y el 6 (miércoles) son festivos nacionales. Si tu municipio tiene alguna fiesta local en enero, réstala también.")])

_add("dias-entre-fechas", "<h2>Días calendario, días naturales y días hábiles: la diferencia</h2>", """<h2>¿Cuántos días tiene cada mes?</h2>
<table><tr><th>Días</th><th>Meses</th></tr><tr><td>31</td><td>Enero, marzo, mayo, julio, agosto, octubre y diciembre</td></tr>
<tr><td>30</td><td>Abril, junio, septiembre y noviembre</td></tr><tr><td>28 o 29</td><td>Febrero: 28 en 2026 y 2027, 29 en 2028 (bisiesto)</td></tr></table>
<p>Un truco para recordarlo: cierra el puño y cuenta los meses sobre los nudillos y los huecos entre ellos; los que caen en un nudillo tienen 31 días. Por eso, para plazos «de un mes» no sirve contar 30 días: se cuenta de fecha a fecha, y la calculadora de <a href="sumar-dias.html">sumar días a una fecha</a> te da el día exacto.</p>
<h2>Días calendario, días naturales y días hábiles: la diferencia</h2>""")
_set("dias-entre-fechas", 4, lambda f: list(f) + [
    ("¿Cuántos días hay entre el 15 de diciembre y el 7 de enero?", "23 días de diferencia, o 24 si cuentas también el último día. Es un cálculo típico para saber cuánto duran unas vacaciones de Navidad: pon las dos fechas arriba y marca «incluir el día final» si quieres contar ambos días.")])

# --- Diseño nuevo (01/12/2026, petición de Pedro): el mismo de CocheCuentas, con categorías, buscador, portada con panel «Hoy» y calculadora rápida de días ---
import re as _re
from gen import icon as _icon
S['logo_icon'] = "calendario"
S['cats'] = [
    ("fechas", "Contar días y fechas", "reloj", ["dias-entre-fechas", "dias-habiles", "sumar-dias", "cuantos-dias-faltan", "que-dia-de-la-semana", "semana-del-ano", "calcular-edad", "plazo-devolucion-garantia", "plazos-procesales"], "Contar días"),
    ("calendario", "Calendario y festivos 2027", "calendario", ["calendario-laboral-2027", "puentes-2027", "horas-trabajo-2027", "calendario-turnos", "semana-santa", "fases-luna", "hora-amanecer-anochecer"], "Calendario 2027"),
    ("trabajo", "Trabajo y nómina", "maletin", ["calculadora-vacaciones", "calculadora-horas", "paga-extra-navidad", "calcular-finiquito", "indemnizacion-despido", "calcular-antiguedad-laboral", "cuanto-cobro-de-baja"], "Trabajo y nómina"),
    ("prestaciones", "Paro, jubilación y Seguridad Social", "paraguas", ["calcular-paro", "calculadora-jubilacion", "calcular-dias-cotizados", "permiso-nacimiento"], "Paro y jubilación"),
    ("vida", "Familia y vida diaria", "corazon", ["calculadora-embarazo", "edad-perro-gato", "premio-loteria-navidad"], "Familia"),
]
_tl = {t[0] for t in S['tools']}; _cs = {x for c in S['cats'] for x in c[3]}
assert _tl == _cs, ("herramientas sin categoría o sobrantes", _tl ^ _cs)
S['popular'] = ["dias-entre-fechas", "dias-habiles", "calendario-laboral-2027", "puentes-2027", "calculadora-jubilacion", "cuantos-dias-faltan"]
S['cat_desc'] = {
    "fechas": "Días entre fechas, días hábiles, plazos, cuenta atrás, edad y qué día de la semana cae.",
    "calendario": "Festivos oficiales del BOE por comunidad, puentes, turnos, Semana Santa y luna.",
    "trabajo": "Vacaciones, horas, paga extra, finiquito, despido, antigüedad y baja médica.",
    "prestaciones": "Cuánto paro te queda, cuándo te jubilas, días cotizados y permiso por nacimiento.",
    "vida": "Embarazo, edad de tu mascota en años humanos y premio de la Lotería.",
}
S['foot_about'] = "Calculadoras de fechas, plazos y trabajo para España: días hábiles, festivos oficiales del BOE, vacaciones, finiquito o jubilación. Todo se calcula en tu navegador, gratis y sin registro."
S['foot_data'] = "Festivos: calendario oficial publicado en el BOE."
S['side_cta'] = '<div class="sbox cta"><b>¿Tienes un plazo que cumplir?</b><p>Cuenta los días hábiles sin fines de semana ni festivos nacionales.</p><a class="btn" href="dias-habiles.html">Contar días hábiles</a></div>'
S['home_eyebrow'] = "Festivos oficiales de 2026 y 2027 según el BOE"
_h = S['home_h1']
S['home_h1_html'] = (_h.split(':', 1)[0] + ': <em>' + _h.split(':', 1)[1].strip() + '</em>') if ':' in _h else _h
_lead = _re.search(r'<p class="lead">.*?</p>', S['home_intro'], _re.S).group(0)
S['home_intro'] = S['home_intro'].replace('aria-label="Lo más buscado estos días">', 'aria-label="Lo más buscado estos días"><a href="calendario-2027-imprimir.html">Calendario 2027 para imprimir</a> ', 1)
_chips = _re.findall(r'<a href="[^"]+">[^<]+</a>', _re.search(r'<nav class="share" aria-label="Lo más buscado estos días">.*?</nav>', S['home_intro'], _re.S).group(0))
S['home_hero'] = (_lead +
    '<div class="plate"><label>Cuenta los días entre dos fechas</label><div class="qgrid"><div><label for="qa" class="note">Desde</label><input type="date" id="qa"></div><div><label for="qb" class="note">Hasta</label><input type="date" id="qb"></div></div>'
    '<div class="qres" id="qr" aria-live="polite">Elige dos fechas.</div></div>'
    '<nav class="hchips" aria-label="Lo más buscado estos días"><span>Lo más buscado:</span>' + "".join(_chips) + '</nav>')
S['home_side'] = ('<div class="live"><h2>' + _icon("rayo", 18) + 'Hoy</h2><p class="sub" id="lvf">Calculado con la fecha de hoy</p>'
    '<a class="kpi" href="que-dia-de-la-semana.html"><span>Hoy es<small id="lv1s">—</small></span><b class="kv" id="lv1">—</b></a>'
    '<a class="kpi" href="semana-del-ano.html"><span>Semana del año<small>Numeración ISO</small></span><b class="kv" id="lv2">—</b></a>'
    '<a class="kpi" href="cuantos-dias-faltan.html"><span id="lv3t">Días para Navidad<small>Cuenta atrás</small></span><b class="kv" id="lv3">—</b></a>'
    '<a class="kpi" href="calendario-laboral-2027.html"><span>Próximo festivo nacional<small id="lv4s">—</small></span><b class="kv" id="lv4">—</b></a>'
    '<a class="kpi" href="dias-habiles.html"><span id="lv5t">Días laborables que quedan<small>De lunes a viernes, sin festivos nacionales</small></span><b class="kv" id="lv5">—</b></a></div>')
S['home_trust'] = ('<div class="trust"><div class="w tgrid">'
    '<div>' + _icon("calendario", 22) + 'Festivos oficiales del BOE de 2026 y 2027</div>'
    '<div>' + _icon("rayo", 22) + 'Resultado al instante, sin esperas</div>'
    '<div>' + _icon("check", 22) + 'Gratis, sin registro y sin descargas</div>'
    '<div>' + _icon("candado", 22) + 'Tus fechas no salen de tu navegador</div></div></div>')
_NAT = _re.search(r"const NAT=\[[^\]]*\];", DATEJS).group(0)
S['home_js'] = _NAT + """
(function(){const $=id=>document.getElementById(id),iso=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
const D=(a,b)=>Math.round((Date.UTC(b.getFullYear(),b.getMonth(),b.getDate())-Date.UTC(a.getFullYear(),a.getMonth(),a.getDate()))/864e5);
const hoy=new Date();hoy.setHours(0,0,0,0);const F=d=>d.toLocaleDateString('es-ES',{weekday:'long',day:'numeric',month:'long'});
$('lv1').textContent=hoy.toLocaleDateString('es-ES',{day:'numeric',month:'short'}).replace('.','');const wd=hoy.toLocaleDateString('es-ES',{weekday:'long'});$('lv1s').textContent=wd.charAt(0).toUpperCase()+wd.slice(1)+' · '+hoy.getFullYear();
const t=new Date(hoy);t.setDate(t.getDate()+3-((t.getDay()+6)%7));const w1=new Date(t.getFullYear(),0,4);$('lv2').textContent=1+Math.round((D(w1,t)-3+((w1.getDay()+6)%7))/7);
let nv=new Date(hoy.getFullYear(),11,25);if(D(hoy,nv)<0)nv=new Date(hoy.getFullYear()+1,11,25);const dn=D(hoy,nv);
if(dn===0){$('lv3t').innerHTML='¡Hoy es Navidad!<small>Feliz Navidad</small>';$('lv3').textContent='0';}else $('lv3').textContent=dn;
const nx=NAT.map(s=>{const [y,m,d]=s.split('-').map(Number);return new Date(y,m-1,d);}).find(d=>D(hoy,d)>=0);
if(nx){$('lv4').textContent=nx.toLocaleDateString('es-ES',{day:'numeric',month:'short'}).replace('.','');$('lv4s').textContent=F(nx)+(D(hoy,nx)?' · dentro de '+D(hoy,nx)+' días':' · hoy');}
let lab=0;for(let d=new Date(hoy);d.getFullYear()===hoy.getFullYear();d.setDate(d.getDate()+1)){const w=d.getDay();if(w>0&&w<6&&!NAT.includes(iso(d)))lab++;}
$('lv5').textContent=lab;$('lv5t').innerHTML='Días laborables que quedan en '+hoy.getFullYear()+'<small>Contando hoy, sin fines de semana ni festivos nacionales</small>';
const qa=$('qa'),qb=$('qb'),fin=new Date(hoy.getFullYear(),11,31);qa.value=iso(hoy);qb.value=iso(fin);
function q(){if(!qa.value||!qb.value){$('qr').textContent='Elige dos fechas.';return;}const p=s=>{const [y,m,d]=s.split('-').map(Number);return new Date(y,m-1,d);};let a=p(qa.value),b=p(qb.value);if(b<a){const x=a;a=b;b=x;}
const n=D(a,b);let h=0;for(let d=new Date(a);d<=b;d.setDate(d.getDate()+1)){const w=d.getDay();if(w>0&&w<6&&!NAT.includes(iso(d)))h++;}
$('qr').innerHTML='<b>'+n.toLocaleString('es-ES')+' días</b> naturales entre las dos fechas · <b style="font-size:1.1rem">'+h+'</b> días hábiles contando las dos (sin festivos nacionales). <a href="dias-entre-fechas.html">Más opciones →</a>';}
qa.addEventListener('input',q);qb.addEventListener('input',q);q();})();"""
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
_seo({'cuantos-dias-faltan': ('¿Cuántos días quedan para el 24 de diciembre? Cuenta atrás', 'Cuenta atrás en directo para Nochebuena, Navidad, las vacaciones, Nochevieja y Reyes: los días, horas y minutos que quedan. También para la fecha que tú elijas.'), 'que-dia-de-la-semana': ('¿Qué día cae? Día de la semana de cualquier fecha', 'Mira al momento qué día de la semana cae el sábado que viene, el 25 o el 31 de diciembre o cualquier fecha. Nochebuena 2026 es jueves y Reyes 2027, miércoles.'), 'fases-luna': ('¿Cuándo es la próxima luna llena? Fases de la luna 2027', 'Próxima luna llena y luna nueva con día y hora exacta en España, cómo está la luna hoy y el calendario lunar de 2026 y 2027 mes a mes.'), 'calcular-antiguedad-laboral': ('Calcular antigüedad laboral y trienios: años, meses y días', 'Pon tu fecha de alta y mira cuántos años, meses y días llevas en la empresa, cuántos trienios o quinquenios tienes y cuándo cumples el siguiente.'), 'premio-loteria-navidad': ('Lotería de Navidad 2026: cuánto cobras tras Hacienda', 'Calcula lo que te queda limpio de tu décimo: Hacienda retiene el 20 % de lo que pase de 40.000 €. Tabla de premios del 22 de diciembre y del Niño.')})
_seo({'dias-entre-fechas': ('Contador de días entre dos fechas: naturales y hábiles', 'Cuenta los días naturales (calendario) y hábiles entre dos fechas, sin fines de semana ni festivos nacionales, y las semanas y meses exactos.'), 'dias-habiles': ('Calculadora de días hábiles en España entre dos fechas', 'Cuenta los días hábiles entre dos fechas sin sábados, domingos ni festivos nacionales de 2026 y 2027, y añade los de tu comunidad. Con los de cada mes.')})


# --- Mejoras (15/12/2026), con los datos de Search Console del 14/12: páginas con más impresiones y 0 clics, y la lotería (sorteo el 22/12) ---
# Cuenta atrás (222 impresiones, posición 9,6): respuesta directa arriba, vacaciones escolares con calendarios oficiales y tabla día a día.
S['popular_sub'] = "Lo que más se consulta cada día: días entre fechas, días hábiles, festivos y la cuenta atrás."
_add("cuantos-dias-faltan", '<p class="lead">', """<p class="lead" id="ya"><b>Hoy, ¿cuántos días quedan?</b> Nochebuena es el jueves 24 de diciembre de 2026, Navidad el viernes 25, Nochevieja el jueves 31 y Reyes el miércoles 6 de enero de 2027.</p>
<script>(function(){var e=document.getElementById('ya'),h=new Date();h=Date.UTC(h.getFullYear(),h.getMonth(),h.getDate());var L=[['el 24 de diciembre (Nochebuena)',11,24],['Navidad',11,25],['Nochevieja',11,31],['Reyes',0,6]],o=[];
L.forEach(function(x){var y=new Date().getFullYear(),t=Date.UTC(y,x[1],x[2]);if(t<h)t=Date.UTC(y+1,x[1],x[2]);o.push([Math.round((t-h)/864e5),x[0]]);});o.sort(function(a,b){return a[0]-b[0];});
e.innerHTML=o.map(function(x,i){var d=x[0]===0?'hoy es '+x[1].replace(/^el /,''):(x[0]===1?'queda <b>1 día</b>':'quedan <b>'+x[0]+' días</b>')+' para '+x[1];return i?d:d.charAt(0).toUpperCase()+d.slice(1);}).join(' · ')+'.';})();</script>
<p>""")
_add("cuantos-dias-faltan", '<option value="12-31">', '<option value="12-23">Vacaciones escolares de Navidad (23 de diciembre)</option><option value="12-31">')
_add("cuantos-dias-faltan", "<h2>Cómo contamos los días</h2>", """<h2>¿Cuánto falta para las vacaciones de Navidad del colegio?</h2>
<p>En el curso 2026-2027 las vacaciones escolares empiezan entre el <b>22 y el 24 de diciembre</b> según la comunidad, y la vuelta al cole es entre el <b>jueves 7 y el lunes 11 de enero de 2027</b>. Estas son las fechas que hemos comprobado en los calendarios oficiales:</p>
<div style="overflow-x:auto"><table><tr><th>Comunidad</th><th>Último día de clase</th><th>Vuelta al cole</th><th>Calendario oficial</th></tr>
<tr><td>Comunidad de Madrid</td><td>Martes 22 de diciembre</td><td>Lunes 11 de enero (7 y 8, no lectivos)</td><td><a href="https://www.comunidad.madrid/docs/2026-06/bocm-131-04-06-2026_orden-2034-calendario-escolar-curso-2026-27.pdf" rel="noopener" target="_blank">BOCM</a></td></tr>
<tr><td>Castilla y León</td><td>Martes 22 de diciembre</td><td>Lunes 11 de enero</td><td><a href="https://www.educa.jcyl.es/en/calendario-escolar-e1c54.files/1893084-BOCYL-D-28052026-101-28.pdf" rel="noopener" target="_blank">BOCYL</a></td></tr>
<tr><td>Canarias</td><td>Martes 22 de diciembre</td><td>Lunes 11 de enero</td><td><a href="https://www.gobiernodecanarias.org/boc/2026/075/1240.html" rel="noopener" target="_blank">BOC</a></td></tr>
<tr><td>Aragón</td><td>Martes 22 de diciembre (por la mañana)</td><td>Jueves 7 de enero</td><td><a href="https://educa.aragon.es/documents/20126/2820569/Calendario+Escolar+2026-2027+-+Educaragon.pdf/50447fc8-06ec-56ce-0fb0-3906719f4b18?t=1786103855636" rel="noopener" target="_blank">Educaragón</a></td></tr>
<tr><td>Andalucía (Cádiz)</td><td>Martes 22 de diciembre</td><td>Lunes 11 de enero</td><td><a href="https://www.juntadeandalucia.es/educacion/portales/documents/1197071/0/Resoluci%C3%B3n%20calendario%20escolar%202026_2027.pdf/5c97e0d2-d79a-e80a-9433-d3f1e305f8fd" rel="noopener" target="_blank">Junta, Cádiz</a></td></tr>
<tr><td>Andalucía (Granada)</td><td>Martes 22 de diciembre</td><td>Jueves 7 de enero</td><td><a href="https://www.juntadeandalucia.es/educacion/portales/documents/1197087/4286700/Resoluci%C3%B3n%2027%20mayo%202026%20calendario%20escolar%20curso%202026-2027%20Granada%20-%20con%20anexos.pdf/f7a1efc3-e16c-b891-4179-8c29ab1288cf" rel="noopener" target="_blank">Junta, Granada</a></td></tr></table></div>
<p class="note">En Andalucía cada provincia fija su calendario. Tu centro o tu municipio puede tener además días no lectivos propios: confírmalo en la web del colegio o de tu consejería de Educación.</p>
<h2>Días que quedan para Nochebuena, Navidad y Reyes, día a día</h2>
<div style="overflow-x:auto"><table><tr><th>Si hoy es…</th><th>Nochebuena (24)</th><th>Navidad (25)</th><th>Nochevieja (31)</th><th>Reyes (6 ene)</th></tr>
""" + "".join(f"<tr><td>{['Mar.','Mié.','Jue.','Vie.','Sáb.','Dom.','Lun.'][(d-15)%7]} {d} dic.</td><td>{24-d or 'hoy'}</td><td>{25-d}</td><td>{31-d}</td><td>{37-d}</td></tr>" for d in range(15, 25)) + """</table></div>
<p>¿Quieres saber en qué día de la semana cae otra fecha? Míralo en <a href="que-dia-de-la-semana.html">¿qué día cae?</a> Y si vas a mirar al cielo, esta Nochebuena hay <a href="fases-luna.html">luna llena</a>.</p>
<h2>Cómo contamos los días</h2>""")
_set("cuantos-dias-faltan", 4, lambda f: [("¿Cuántos días quedan para el 24 de diciembre?", "Lo tienes en la primera línea de esta página, calculado con la fecha de hoy. Como referencia: el 15 de diciembre quedan 9 días para Nochebuena, el 20 de diciembre quedan 4 y el 23 queda 1. En 2026 el 24 de diciembre es jueves."),
    ("¿Cuándo empiezan las vacaciones de Navidad del colegio en 2026?", "Entre el 22 y el 24 de diciembre de 2026 según la comunidad. En Madrid, Castilla y León, Canarias y Aragón el último día de clase es el martes 22 de diciembre. Se vuelve a clase entre el 7 y el 11 de enero de 2027.")] + list(f))

# ¿Qué día cae? (131 impresiones, posición 8,4; «qué día cae el sábado que viene»): próximos siete días y todos los sábados y domingos hasta enero.
_add("que-dia-de-la-semana", "<h2>¿Por qué cada año cambia el día?</h2>", """<h2>¿Qué día cae el sábado que viene?</h2>
<p>Estas son las fechas de los próximos siete días y las de la semana siguiente. Se calculan solas al abrir la página.</p>
<div style="overflow-x:auto"><table id="pd"><tr><th>Día</th><th>El próximo</th><th>El siguiente</th></tr><tr><td>Sábado</td><td>19 de diciembre de 2026</td><td>26 de diciembre de 2026</td></tr><tr><td>Domingo</td><td>20 de diciembre de 2026</td><td>27 de diciembre de 2026</td></tr></table></div>
<script>(function(){var t=document.getElementById('pd'),h='<tr><th>Día</th><th>El próximo</th><th>El siguiente</th></tr>',b=new Date();b.setHours(12,0,0,0);
var f=function(n){var d=new Date(b.getTime());d.setDate(d.getDate()+n);return d;},o={day:'numeric',month:'long'};
for(var i=1;i<8;i++){var d=f(i),w=d.toLocaleDateString('es-ES',{weekday:'long'}),s=d.getDay()%6===0;w=w.charAt(0).toUpperCase()+w.slice(1);h+='<tr><td>'+(s?'<b>'+w+'</b>':w)+(i===1?' (mañana)':'')+'</td><td>'+(s?'<b>':'')+d.toLocaleDateString('es-ES',o)+(s?'</b>':'')+'</td><td>'+f(i+7).toLocaleDateString('es-ES',o)+'</td></tr>';}t.innerHTML=h;})();</script>
<p>En España decimos «el sábado que viene» para el próximo sábado del calendario. Si hoy ya es viernes o hay dudas, di la fecha: «el sábado 26» no se puede entender mal.</p>
<h2>Fines de semana de diciembre de 2026 y enero de 2027</h2>
<table><tr><th>Sábado</th><th>Domingo</th><th>Qué hay cerca</th></tr>
<tr><td>19 de diciembre</td><td>20 de diciembre</td><td>Último fin de semana antes de la Lotería (martes 22)</td></tr>
<tr><td>26 de diciembre</td><td>27 de diciembre</td><td>Con Navidad en viernes 25, tres días seguidos</td></tr>
<tr><td>2 de enero</td><td>3 de enero</td><td>Con Año Nuevo en viernes 1, tres días seguidos</td></tr>
<tr><td>9 de enero</td><td>10 de enero</td><td>Después de Reyes (miércoles 6)</td></tr>
<tr><td>16 de enero</td><td>17 de enero</td><td>San Antón (domingo 17)</td></tr>
<tr><td>23 de enero</td><td>24 de enero</td><td>Luna llena el viernes 22</td></tr>
<tr><td>30 de enero</td><td>31 de enero</td><td>Último fin de semana del mes</td></tr></table>
<h2>¿Por qué cada año cambia el día?</h2>""")
_set("que-dia-de-la-semana", 4, lambda f: list(f) + [
    ("¿Qué día cae el 25 y el 31 de diciembre de 2026?", "El 25 de diciembre de 2026, Navidad, cae en viernes. El 31 de diciembre de 2026, Nochevieja, cae en jueves, y el 1 de enero de 2027 en viernes."),
    ("¿Qué día de la semana es Reyes en 2027?", "Miércoles: el 6 de enero de 2027. La cabalgata y la noche de Reyes son el martes 5 de enero.")])

# Fases de la luna (119 impresiones, posición 20,8; «¿cuándo es luna llena?»): respuesta directa y luna llena de Nochebuena.
# Comprobado con efemérides (PyEphem): llena 24/12/2026 01:28 UTC a 356.738 km, la más cercana de 2026; 22/1/2027 a 357.644 km.
_add("fases-luna", "<h2>Las cuatro fases de la luna</h2>", """<h2>¿Cuándo es luna llena? Diciembre de 2026 y enero de 2027</h2>
<p>La próxima luna llena es la madrugada del <b>jueves 24 de diciembre de 2026, a las 02:28</b> en la península (01:28 en Canarias): la noche del 23 al 24. En Nochebuena la verás todavía casi entera, alta en el cielo toda la noche. Es además la <b>superluna</b> más cercana del año: la Luna estará a unos 356.700 km de la Tierra, frente a los más de 406.000 km de la luna llena más lejana de 2026, la del 31 de mayo. Por eso se ve algo más grande y más brillante.</p>
<table><tr><th>Fase</th><th>Fecha</th><th>Hora peninsular</th></tr>
<tr><td>Luna nueva</td><td>Miércoles 9 de diciembre</td><td>01:51</td></tr>
<tr><td>Cuarto creciente</td><td>Jueves 17 de diciembre</td><td>06:42</td></tr>
<tr><td><b>Luna llena</b></td><td><b>Jueves 24 de diciembre</b></td><td><b>02:28</b></td></tr>
<tr><td>Cuarto menguante</td><td>Miércoles 30 de diciembre</td><td>19:59</td></tr>
<tr><td>Luna nueva</td><td>Jueves 7 de enero</td><td>21:24</td></tr>
<tr><td>Cuarto creciente</td><td>Viernes 15 de enero</td><td>21:34</td></tr>
<tr><td><b>Luna llena</b></td><td><b>Viernes 22 de enero</b></td><td><b>13:17</b></td></tr></table>
<p>A la luna llena de diciembre se la llama <b>luna fría</b>, y a la de enero, <b>luna del lobo</b>: son nombres populares de los almanaques de Norteamérica, no astronómicos. La mejor hora para una foto es al anochecer, cuando sale por el este cerca del horizonte: mira <a href="hora-amanecer-anochecer.html">a qué hora anochece en tu ciudad</a>.</p>
<h2>Las cuatro fases de la luna</h2>""")
_set("fases-luna", 4, lambda f: list(f) + [
    ("¿Hay luna llena en Nochebuena de 2026?", "Sí, prácticamente: la luna llena exacta es el 24 de diciembre de 2026 a las 02:28 de la madrugada (hora peninsular), así que la noche del 24 se ve casi entera, con cerca del 99 % iluminado."),
    ("¿Cuándo es la próxima superluna?", "El 24 de diciembre de 2026, con la Luna a unos 356.700 km, la luna llena más cercana de 2026. La siguiente, el 22 de enero de 2027, queda casi igual de cerca, a unos 357.600 km.")])

# Lotería de Navidad (69 impresiones, posición 9; sorteo el 22/12): reparto por lo que juegas y qué hacer si toca.
_add("premio-loteria-navidad", "<h2>Premios de la Lotería del Niño por décimo</h2>", """<h2>Cuánto cobras según lo que juegas: participaciones y décimos compartidos</h2>
<p>Dinero que te queda <b>limpio, después de Hacienda</b>, según los euros que lleves de ese número. Sirve igual para una participación de la oficina o del bar que para tu parte de un décimo a medias.</p>
<div style="overflow-x:auto"><table><tr><th>Juegas</th><th>El Gordo</th><th>Segundo premio</th><th>Tercer premio</th><th>Pedrea</th></tr>
<tr><td>1 €</td><td>16.400 €</td><td>5.400 €</td><td>2.400 €</td><td>5 €</td></tr>
<tr><td>2 €</td><td>32.800 €</td><td>10.800 €</td><td>4.800 €</td><td>10 €</td></tr>
<tr><td>4 €</td><td>65.600 €</td><td>21.600 €</td><td>9.600 €</td><td>20 €</td></tr>
<tr><td>5 €</td><td>82.000 €</td><td>27.000 €</td><td>12.000 €</td><td>25 €</td></tr>
<tr><td>10 € (medio décimo)</td><td>164.000 €</td><td>54.000 €</td><td>24.000 €</td><td>50 €</td></tr>
<tr><td>20 € (un décimo)</td><td>328.000 €</td><td>108.000 €</td><td>48.000 €</td><td>100 €</td></tr></table></div>
<p>Ojo con las participaciones que llevan <b>donativo</b>: si pagas 5 € y 1 € es para la asociación, solo juegas 4 €, y el premio se calcula sobre esos 4 €. Lo que juegas tiene que estar escrito en la participación.</p>
<h2>Qué hacer si te toca el 22 de diciembre</h2>
<ol><li><b>Comprueba el número</b> en la lista oficial cuando termine el sorteo, no solo en la tele o en un mensaje.</li>
<li><b>Guarda el décimo</b>: es un documento al portador, y quien lo tiene lo cobra. Hazle una foto por las dos caras y no la publiques en redes.</li>
<li>Si el décimo es <b>compartido</b>, deja por escrito quién juega y cuánto, y al cobrarlo identificad a todos los ganadores: así cada uno cobra su parte con su retención y nadie parece que os está donando dinero.</li>
<li><b>No tengas prisa</b> ni aceptes que te lo compren: tienes tres meses para cobrarlo.</li></ol>
<h2>Premios de la Lotería del Niño por décimo</h2>""")
_set("premio-loteria-navidad", 4, lambda f: list(f) + [
    ("¿Cuánto me toca si llevo una participación de 5 € del Gordo?", "Te quedan 82.000 € limpios. Te corresponden 100.000 € (la cuarta parte de 400.000 €), con 10.000 € exentos; Hacienda retiene el 20 % de los 90.000 € restantes, es decir, 18.000 €. Si parte de los 5 € es donativo, calcula solo con lo que juegas."),
    ("¿Cuánto dinero es la pedrea por décimo?", "100 € por décimo (5 € por cada euro jugado), sin impuestos. Como el décimo cuesta 20 €, ganas 80 €.")])
_seo({'paga-extra-navidad': ('Paga extra de Navidad 2026: cuánto cobro y cuándo', 'Calcula tu paga extra de Navidad en bruto y en neto según los días trabajados, la jornada y el IRPF. Cuándo la cobran trabajadores, funcionarios y pensionistas.'),
 'puentes-2027': ('Puentes 2027 por comunidades y qué días pedir', 'Todos los puentes de 2027 en España: con 4 días de vacaciones encadenas 15 libres. Elige tu comunidad y mira qué días pedir.'),
 'calendario-laboral-2027': ('Calendario laboral 2027 por comunidades (BOE)', 'Festivos de 2027 de tu comunidad según el BOE, puentes y días laborables de cada mes: 251 en la mayoría de comunidades. Añade tus festivos locales.'),
 'calcular-finiquito': ('Calcular finiquito 2026: vacaciones, pagas y días', 'Calcula tu finiquito con tus fechas: días del último mes, vacaciones no disfrutadas, pagas extra y fin de contrato temporal. Y qué revisar antes de firmar.'),
 'calculadora-vacaciones': ('¿Cuántos días de vacaciones me quedan? 2026 y 2027', 'Calcula los días de vacaciones que te corresponden según lo trabajado, los que te quedan y si te da tiempo a cogerlos antes del 31 de diciembre.')})


# --- Mejoras (18/12/2026; foco de Pedro: visitas y AdSense): fuentes oficiales en cada herramienta (bloque «Fuentes y método» de gen.py) y
#     días hábiles (7 vistas): los días hábiles que quedan de aquí a Reyes, semana a semana, y si el 24 y el 31 de diciembre son hábiles ---
_FEST = ("BOE: fiestas laborales de 2027 (Resolución de 8 de octubre de 2026)", "https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-21254")
_ET = ("Estatuto de los Trabajadores (RDL 2/2015), BOE", "https://www.boe.es/buscar/act.php?id=BOE-A-2015-11430")
_L39 = ("Ley 39/2015 del Procedimiento Administrativo Común (art. 30, cómputo de plazos), BOE", "https://www.boe.es/buscar/act.php?id=BOE-A-2015-10565")
_SS = ("Seguridad Social", "https://www.seg-social.es/")
_VL = ("Informe de vida laboral: Importass de la Seguridad Social", "https://portal.seg-social.gob.es/wps/portal/importass/importass/tramites/informeVidaLaboral")
S['src_default'] = [_FEST]
S['src'] = {
    "dias-habiles": [_L39, _FEST], "sumar-dias": [_L39, _FEST], "plazos-procesales": [_L39, _FEST], "dias-entre-fechas": [_FEST],
    "calendario-laboral-2027": [_FEST], "puentes-2027": [_FEST], "horas-trabajo-2027": [_FEST, _ET], "calendario-turnos": [_FEST, _ET],
    "calcular-finiquito": [("Arts. 31, 38, 49 y 53 del Estatuto de los Trabajadores, BOE", "https://www.boe.es/buscar/act.php?id=BOE-A-2015-11430#a49"), _SS],
    "indemnizacion-despido": [("Arts. 53 y 56 del Estatuto de los Trabajadores, BOE", "https://www.boe.es/buscar/act.php?id=BOE-A-2015-11430"), _SS],
    "paga-extra-navidad": [("Art. 31 del Estatuto de los Trabajadores (gratificaciones extraordinarias), BOE", "https://www.boe.es/buscar/act.php?id=BOE-A-2015-11430#a31"), ("Agencia Tributaria", "https://sede.agenciatributaria.gob.es/")],
    "calculadora-vacaciones": [("Art. 38 del Estatuto de los Trabajadores (vacaciones), BOE", "https://www.boe.es/buscar/act.php?id=BOE-A-2015-11430#a38"), _FEST],
    "calcular-antiguedad-laboral": [_VL, _ET], "calcular-dias-cotizados": [_VL, _SS], "calcular-paro": [_SS, _VL], "cuanto-cobro-de-baja": [_SS, ("Sede electrónica de la Seguridad Social", "https://sede.seg-social.gob.es/")],
    "calculadora-jubilacion": [_SS, _VL], "permiso-nacimiento": [("La Moncloa: solicitud del permiso por nacimiento y cuidado del menor", "https://www.lamoncloa.gob.es/serviciosdeprensa/notasprensa/inclusion/Paginas/2025/solicitud-permiso-nacimiento-y-cuidado-menor.aspx"), _SS],
    "plazo-devolucion-garantia": [("Garantías: Centro Europeo del Consumidor (Ministerio de Consumo)", "https://portal-cec.consumo.gob.es/es/informacion-general/temas-de-consumo/garantias")],
    "premio-loteria-navidad": [("Loterías y Apuestas del Estado", "https://www.loteriasyapuestas.es/"), ("Dossier de prensa del Sorteo de Navidad 2026 (SELAE)", "https://www.loteriasyapuestas.es/f/loterias/documentos/Loter%C3%ADa%20Nacional/Dossier%20de%20prensa/DOSSIER-NAVIDAD-2026.pdf"), ("Agencia Tributaria", "https://sede.agenciatributaria.gob.es/")],
    "fases-luna": [("Observatorio Astronómico Nacional (IGN): efemérides", "https://astronomia.ign.es/")], "hora-amanecer-anochecer": [("Observatorio Astronómico Nacional (IGN)", "https://astronomia.ign.es/")],
    "semana-santa": [_FEST], "semana-del-ano": [], "que-dia-de-la-semana": [], "calcular-edad": [], "edad-perro-gato": [], "calculadora-horas": [], "calculadora-embarazo": [], "cuantos-dias-faltan": [_FEST],
}
_add("dias-habiles", "<h2>Días hábiles de cada mes de 2027</h2>", """<h2>Días hábiles que quedan hasta Reyes, semana a semana</h2>
<p>Navidad, Año Nuevo y Reyes caen entre semana esta vez, así que las tres semanas de fiestas tienen <b>4 días hábiles</b> cada una en toda España. El 24 y el 31 de diciembre son jueves y, para la Administración, son días hábiles normales salvo que tu comunidad o tu ayuntamiento los declaren festivos.</p>
<div style="overflow-x:auto"><table><tr><th>Semana</th><th>Lunes a viernes</th><th>Festivo nacional</th><th>Días hábiles</th></tr>
<tr><td>Del 21 al 27 de diciembre de 2026</td><td>5</td><td>Viernes 25 (Navidad)</td><td><b>4</b></td></tr>
<tr><td>Del 28 de diciembre al 3 de enero</td><td>5</td><td>Viernes 1 (Año Nuevo)</td><td><b>4</b></td></tr>
<tr><td>Del 4 al 10 de enero de 2027</td><td>5</td><td>Miércoles 6 (Reyes)</td><td><b>4</b></td></tr></table></div>
<p><b>Ejemplo:</b> te notifican una resolución el viernes 18 de diciembre de 2026 y tienes 10 días hábiles para responder. El plazo empieza a contar el lunes 21 y, sin festivos autonómicos ni locales, el décimo día hábil es el <b>martes 5 de enero de 2027</b>: cuentan el 21, 22, 23 y 24 de diciembre, el 28, 29, 30 y 31, y el 4 y el 5 de enero (el 25 y el 1 son festivos). Cuéntalo siempre con la calculadora de <a href="sumar-dias.html">sumar días hábiles</a>, que descuenta los festivos nacionales y te deja añadir los de tu zona. En los juzgados el cálculo es otro, porque del 24 de diciembre al 6 de enero son inhábiles: usa los <a href="plazos-procesales.html">plazos procesales</a>.</p>
<h2>Días hábiles de cada mes de 2027</h2>""")
_set("dias-habiles", 4, lambda f: list(f) + [("¿El 24 y el 31 de diciembre son días hábiles?", "En 2026 caen en jueves y, para los plazos de la Administración, son hábiles salvo que tu comunidad o tu municipio los declaren festivos. En los juzgados no: del 24 de diciembre al 6 de enero son días inhábiles para los plazos procesales."),
    ("¿Cuántos días hábiles quedan en 2026?", "Desde el lunes 21 de diciembre quedan 8 días hábiles en toda España: del 21 al 24 y del 28 al 31 de diciembre. El viernes 25, Navidad, es festivo nacional. Si en tu comunidad hay algún festivo más esos días, réstalo.")])
S['about_data'] = "<p>Los festivos nacionales y de cada comunidad salen de la resolución de fiestas laborales que publica cada año el <a href='https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-21254' rel='noopener' target='_blank'>BOE</a>; los cálculos laborales siguen el Estatuto de los Trabajadores y la normativa de la Seguridad Social, y los plazos administrativos, la Ley 39/2015. En cada calculadora enlazamos la norma que usa.</p>"


# --- Guía (20/12/2026, para AdSense: contenido original más allá de las calculadoras) ---
S['tools'].append(("guia-contar-plazos", "Guía: cómo contar plazos sin equivocarte", "Días hábiles y naturales, plazos en meses, devoluciones, garantías y trámites con ejemplos.", "Guía"))
for _c in S['cats']:
    if _c[0] == "fechas":
        _c[3].append("guia-contar-plazos")
S['src']["guia-contar-plazos"] = [("Ley 39/2015 del Procedimiento Administrativo Común (art. 30), BOE", "https://www.boe.es/buscar/act.php?id=BOE-A-2015-10565"), ("Ley General para la Defensa de los Consumidores y Usuarios (RDL 1/2007), BOE", "https://www.boe.es/buscar/act.php?id=BOE-A-2007-20555"), _FEST]
P.append(("guia-contar-plazos", "Cómo contar plazos: días hábiles, naturales y meses (con ejemplos)",
"Guía práctica para contar plazos sin equivocarte: cuándo empiezan, qué días no cuentan, plazos en meses, devoluciones, garantías y trámites, con ejemplos.",
"""<p class="lead">Un plazo mal contado puede costar una devolución rechazada, un recurso fuera de tiempo o una prestación perdida. Casi todos los errores vienen de tres dudas: desde qué día se empieza a contar, si los días son hábiles o naturales y qué pasa cuando el último día cae en fin de semana. Aquí están las reglas, con ejemplos.</p>
<h2>Regla 1: se empieza a contar al día siguiente</h2>
<p>El día en que te notifican algo, compras un producto o sucede el hecho no cuenta. Si te notifican un lunes, el primer día del plazo es el martes. Es la regla de la Ley 39/2015 para los trámites con la Administración y la que se aplica en la mayoría de plazos civiles y de consumo.</p>
<h2>Regla 2: hábiles o naturales cambia mucho</h2>
<p>Si la norma dice <b>días</b> sin más, en los trámites administrativos se entienden <b>hábiles</b>: no cuentan los sábados, los domingos ni los festivos. Si dice <b>días naturales</b>, cuentan todos. La diferencia es grande: 10 días hábiles son dos semanas de calendario, y más si hay festivos por medio. Para los festivos se tienen en cuenta los nacionales, los de tu comunidad y los locales: los de 2027 los tienes en el <a href="calendario-laboral-2027.html">calendario laboral 2027</a>.</p>
<h2>Regla 3: los plazos en meses van de fecha a fecha</h2>
<p>Un plazo de un mes notificado el 15 de marzo termina el 15 de abril. Si en el mes final no existe ese día (por ejemplo, un mes desde el 31 de enero), termina el último día de ese mes. Y si el último día es inhábil, el plazo se alarga al primer día hábil siguiente.</p>
<h2>Ejemplos de la vida diaria</h2>
<ul><li><b>Devolver una compra por internet:</b> tienes 14 días naturales desde que recibes el producto para desistir sin dar explicaciones. Si lo recibes el 20 de diciembre, el plazo acaba el 3 de enero. Muchas tiendas amplían el plazo en Navidad: mira sus condiciones.</li>
<li><b>Garantía de un producto nuevo:</b> 3 años desde la entrega para los comprados desde 2022 (2 años para los anteriores). Calcula hasta cuándo te cubre en el <a href="plazo-devolucion-garantia.html">plazo de devolución y garantía</a>.</li>
<li><b>Pedir el paro:</b> el SEPE da 15 días hábiles desde que te quedas en situación de desempleo; si te pasas, pierdes los días de retraso. Cuánto cobrarás lo ves en <a href="calcular-paro.html">calcular el paro</a>.</li>
<li><b>Recurrir una multa o una resolución:</b> el plazo y su tipo vienen siempre en la propia notificación. Cuéntalo con la calculadora de <a href="dias-habiles.html">días hábiles</a> o la de <a href="plazos-procesales.html">plazos procesales</a> si es un procedimiento judicial.</li></ul>
<h2>Errores típicos que hacen perder un plazo</h2>
<ol><li><b>Contar el día de la notificación.</b> Te deja un día menos del que tienes.</li>
<li><b>Olvidar los festivos autonómicos o locales.</b> Un festivo de tu ciudad puede alargar el plazo un día.</li>
<li><b>Confundir naturales y hábiles.</b> Lee bien la notificación o la norma.</li>
<li><b>Dejarlo para el último día.</b> Con registro electrónico se puede presentar hasta las 23:59, pero una caída de la sede o un certificado caducado te puede dejar fuera.</li></ol>
<h2>Herramientas para no equivocarte</h2>
<p>Para sumar días a una fecha, usa <a href="sumar-dias.html">sumar días</a>; para contar cuántos hay entre dos fechas, <a href="dias-entre-fechas.html">días entre fechas</a> (te da naturales y hábiles); y para un plazo en días hábiles con los festivos de tu comunidad, <a href="dias-habiles.html">días hábiles</a>.</p>""",
[("¿Los sábados son días hábiles?", "En los trámites con la Administración, no: desde la Ley 39/2015 los sábados, los domingos y los festivos son inhábiles."),
 ("¿Cuándo empieza a contar un plazo?", "Al día siguiente de la notificación, la compra o el hecho que lo inicia. El propio día no cuenta."),
 ("¿Qué pasa si el último día del plazo es festivo?", "Si es un plazo administrativo y el último día es inhábil, se alarga hasta el primer día hábil siguiente.")],
"Cómo contar plazos sin equivocarte: días hábiles, naturales y meses"))


# --- Guía 2 (20/12/2026): puentes y vacaciones 2027 ---
S['tools'].append(("guia-vacaciones-puentes-2027", "Guía: vacaciones 2027 con los puentes", "Cómo sacar más días libres en 2027 pidiendo pocos días de vacaciones, con los festivos nacionales.", "Guía"))
for _c in S['cats']:
    if _c[0] == "calendario":
        _c[3].append("guia-vacaciones-puentes-2027")
S['src']["guia-vacaciones-puentes-2027"] = [_FEST, _ET]
P.append(("guia-vacaciones-puentes-2027", "Vacaciones 2027: cómo sacar más días libres con los puentes",
"Guía para planificar tus vacaciones de 2027 con los festivos nacionales: los puentes que más rinden, cuántos días pedir y cuántos libres consigues.",
"""<p class="lead">Con los festivos de 2027 bien aprovechados, unos pocos días de vacaciones se convierten en escapadas largas. Esta guía repasa los festivos nacionales del año, los puentes que más rinden y cómo repartir tus 30 días naturales de vacaciones.</p>
<h2>Los festivos nacionales de 2027 y en qué día caen</h2>
<ul><li>1 de enero, Año Nuevo: <b>viernes</b>.</li><li>6 de enero, Epifanía: <b>miércoles</b>.</li><li>26 de marzo, Viernes Santo: <b>viernes</b> (el Jueves Santo, 25 de marzo, es festivo en casi todas las comunidades).</li><li>1 de mayo, Fiesta del Trabajo: <b>sábado</b>.</li><li>12 de octubre, Fiesta Nacional: <b>martes</b>.</li><li>1 de noviembre, Todos los Santos: <b>lunes</b>.</li><li>6 de diciembre, Constitución: <b>lunes</b>.</li><li>8 de diciembre, Inmaculada: <b>miércoles</b>.</li><li>25 de diciembre, Navidad: <b>sábado</b>.</li></ul>
<p>Los de tu comunidad y los locales cambian el resultado: míralos en el <a href="calendario-laboral-2027.html">calendario laboral 2027</a>.</p>
<h2>Los puentes que más rinden en 2027</h2>
<div style="overflow-x:auto"><table><tr><th>Puente</th><th>Días que pides</th><th>Días libres seguidos</th></tr>
<tr><td>Constitución e Inmaculada: del sábado 4 al miércoles 8 de diciembre</td><td>1 (martes 7)</td><td><b>5</b></td></tr>
<tr><td>Fiesta Nacional: del sábado 9 al martes 12 de octubre</td><td>1 (lunes 11)</td><td><b>4</b></td></tr>
<tr><td>Semana Santa: del sábado 20 al domingo 28 de marzo</td><td>3 (22, 23 y 24)</td><td><b>9</b></td></tr>
<tr><td>Reyes: del sábado 2 al miércoles 6 de enero</td><td>2 (lunes 4 y martes 5)</td><td><b>5</b></td></tr>
<tr><td>Año Nuevo: del viernes 1 al domingo 3 de enero</td><td>0</td><td>3</td></tr>
<tr><td>Todos los Santos: del sábado 30 de octubre al lunes 1 de noviembre</td><td>0</td><td>3</td></tr></table></div>
<p>La Semana Santa cuenta con el Jueves Santo festivo (lo es en casi todas las comunidades). El 1 de mayo y el 25 de diciembre caen en sábado, así que ese año no dan día libre entre semana, salvo que tu comunidad traslade alguno al lunes.</p>
<h2>Cómo repartir tus vacaciones</h2>
<p>El Estatuto de los Trabajadores garantiza al menos <b>30 días naturales</b> de vacaciones al año (muchos convenios los expresan como 22 días laborables). Con los puentes de la tabla, pidiendo 7 días laborables consigues 23 días libres repartidos en cuatro escapadas, y te queda la mayoría de las vacaciones para el verano. Calcula cuántos días te quedan en la <a href="calculadora-vacaciones.html">calculadora de vacaciones</a>.</p>
<h2>Consejos para que te los concedan</h2>
<ol><li><b>Pídelos pronto.</b> Los puentes de diciembre y Semana Santa son los más pedidos: quien los solicita primero suele tenerlos.</li>
<li><b>Mira tu convenio.</b> Puede fijar periodos de vacaciones, días de libre disposición o turnos que cambian la cuenta.</li>
<li><b>Ojo si trabajas por turnos:</b> tus días libres no coinciden con el calendario general. Organízalos en el <a href="calendario-turnos.html">calendario de turnos</a>.</li></ol>
<p>Si quieres saber cuántas horas trabajarás en 2027 según tu jornada, míralo en <a href="horas-trabajo-2027.html">horas de trabajo 2027</a>, y para contar los días que faltan hasta tus vacaciones, la <a href="cuantos-dias-faltan.html">cuenta atrás</a>.</p>""",
[("¿Cuál es el mejor puente de 2027?", "El de diciembre: pidiendo solo el martes 7 tienes libres del sábado 4 al miércoles 8, cinco días seguidos. En Semana Santa, con tres días de vacaciones consigues nueve libres."),
 ("¿Cuántos días de vacaciones me corresponden?", "Al menos 30 días naturales al año, según el artículo 38 del Estatuto de los Trabajadores. Tu convenio puede mejorarlo."),
 ("¿El 1 de mayo de 2027 es festivo?", "Sí, pero cae en sábado, así que no da un día libre entre semana salvo que tu comunidad lo traslade.")],
"Vacaciones 2027: cómo sacar más días libres con los puentes"))


# --- Guía 3 (20/12/2026): finiquito e indemnización ---
S['tools'].append(("guia-finiquito-indemnizacion", "Guía: finiquito e indemnización", "Qué te corresponde al dejar un trabajo según cómo termina el contrato, con ejemplos y plazos.", "Guía"))
for _c in S['cats']:
    if _c[0] == "trabajo":
        _c[3].append("guia-finiquito-indemnizacion")
S['src']["guia-finiquito-indemnizacion"] = [_ET, _SS]
P.append(("guia-finiquito-indemnizacion", "Finiquito e indemnización: qué te corresponde al dejar un trabajo",
"Guía para saber qué cobras al terminar un contrato: finiquito, indemnización por despido o fin de contrato, con ejemplos en euros y los plazos para reclamar.",
"""<p class="lead">Cuando termina una relación laboral se mezclan dos cosas distintas: el <b>finiquito</b>, que se cobra siempre, y la <b>indemnización</b>, que solo se cobra en algunos casos. Saber qué es cada una evita firmar algo que no te cuadra.</p>
<h2>El finiquito: lo que se cobra siempre</h2>
<p>Es la liquidación de lo que la empresa te debe a fecha de salida, da igual que te despidan, termine tu contrato o te vayas tú. Incluye:</p>
<ul><li>El <b>salario de los días trabajados</b> del último mes.</li>
<li>Las <b>vacaciones generadas y no disfrutadas</b>: se pagan, porque no se pueden perder al terminar el contrato.</li>
<li>La <b>parte proporcional de las pagas extra</b>, si no las tienes prorrateadas en la nómina.</li></ul>
<p>Calcula el tuyo en la <a href="calcular-finiquito.html">calculadora del finiquito</a>.</p>
<h2>La indemnización: depende de cómo termina</h2>
<div style="overflow-x:auto"><table><tr><th>Causa</th><th>Indemnización</th></tr>
<tr><td>Despido improcedente</td><td>33 días de salario por año trabajado, con un máximo de 24 mensualidades (para la antigüedad desde el 12 de febrero de 2012)</td></tr>
<tr><td>Despido objetivo (causas económicas, técnicas, organizativas o de producción)</td><td>20 días por año, con un máximo de 12 mensualidades</td></tr>
<tr><td>Fin de un contrato temporal</td><td>12 días por año trabajado</td></tr>
<tr><td>Baja voluntaria</td><td>No hay indemnización</td></tr>
<tr><td>Despido disciplinario declarado procedente</td><td>No hay indemnización</td></tr></table></div>
<p>Calcula la tuya en la <a href="indemnizacion-despido.html">calculadora de indemnización por despido</a>, que tiene en cuenta los años y los días exactos.</p>
<h2>Ejemplo</h2>
<p>Una persona con un salario de 1.800 € brutos al mes (60 € al día) y 4 años en la empresa: si el despido es objetivo, le corresponden 4 × 20 × 60 = <b>4.800 €</b>; si se declara improcedente, 4 × 33 × 60 = <b>7.920 €</b>. A eso se suma el finiquito.</p>
<h2>Antes de firmar</h2>
<ol><li><b>Firma con «no conforme»</b> si no estás de acuerdo con las cantidades: cobras lo que te dan y puedes reclamar el resto.</li>
<li><b>Revisa la antigüedad</b> que figura: cuenta desde el primer contrato si encadenaste varios sin interrupción relevante. La calculas en <a href="calcular-antiguedad-laboral.html">antigüedad laboral</a>.</li>
<li><b>No dejes pasar el plazo:</b> para impugnar un despido hay 20 días hábiles desde el día siguiente. Cuéntalos en <a href="dias-habiles.html">días hábiles</a> y, si tienes dudas, consulta a un abogado laboralista o a tu sindicato.</li>
<li><b>Pide el paro</b> en los 15 días hábiles siguientes a la salida si te corresponde: cuánto cobrarás lo ves en <a href="calcular-paro.html">calcular el paro</a>.</li></ol>""",
[("¿Qué diferencia hay entre finiquito e indemnización?", "El finiquito es lo que te deben a fecha de salida (días trabajados, vacaciones no disfrutadas y parte de las pagas extra) y se cobra siempre. La indemnización compensa la pérdida del empleo y solo se cobra en algunos casos, como el despido o el fin de un contrato temporal."),
 ("¿Si me voy voluntariamente cobro indemnización?", "No, pero sí el finiquito: días trabajados, vacaciones no disfrutadas y la parte proporcional de las pagas extra."),
 ("¿Cuánto tiempo tengo para reclamar un despido?", "20 días hábiles desde el día siguiente al despido. Es un plazo de caducidad: si se pasa, ya no se puede reclamar.")],
"Finiquito e indemnización: qué te corresponde al dejar un trabajo"))


# --- Enlaces a las guías desde sus calculadoras (20/12/2026) ---
_GL = {'guia-contar-plazos': ['dias-habiles', 'sumar-dias', 'plazos-procesales', 'plazo-devolucion-garantia', 'dias-entre-fechas'], 'guia-vacaciones-puentes-2027': ['calendario-laboral-2027', 'puentes-2027', 'calculadora-vacaciones', 'horas-trabajo-2027', 'calendario-turnos'], 'guia-finiquito-indemnizacion': ['calcular-finiquito', 'indemnizacion-despido', 'calcular-paro', 'calcular-antiguedad-laboral']}
_GT = {t[0]: (lambda x: x[:1].upper() + x[1:])(t[1].replace("Guía: ", "")) for t in S['tools'] if t[0].startswith("guia-")}
_by = {}
for _g, _ps in _GL.items():
    for _s in _ps:
        _by.setdefault(_s, []).append(_g)
for _i, _p in enumerate(P):
    if _p[0] in _by and 'class="relguia"' not in _p[3]:
        _l = " · ".join(f'<a href="{_g}.html">{_GT[_g]}</a>' for _g in _by[_p[0]] if _g in _GT)
        _p = list(_p); _p[3] = _p[3] + f'<p class="relguia" style="margin-top:22px"><b>Guía relacionada:</b> {_l}</p>'; P[_i] = tuple(_p)


# --- Títulos de temporada que cambian solos según la fecha de generación (20/12/2026) ---
# Datos: Nochevieja 2026 jueves 31/12; Reyes y sorteo del Niño miércoles 6/1/2027; Jueves Santo 2027 = 25/3 (BOE-A-2026-21254).
_hoy = datetime.date.today()
if datetime.date(2026, 12, 25) <= _hoy <= datetime.date(2026, 12, 31):
    _seo({'cuantos-dias-faltan': ('¿Cuántos días faltan para Nochevieja y 2027? Cuenta atrás', 'Cuenta atrás en directo para Nochevieja (jueves 31), Año Nuevo y Reyes (miércoles 6 de enero): días, horas y minutos que quedan. También para la fecha que elijas.')})
elif datetime.date(2027, 1, 1) <= _hoy <= datetime.date(2027, 1, 6):
    _seo({'cuantos-dias-faltan': ('¿Cuántos días faltan para Reyes 2027? Cuenta atrás', 'Cuenta atrás en directo para el Día de Reyes (miércoles 6 de enero de 2027), la vuelta al cole y Semana Santa. También para la fecha que tú elijas.')})
elif datetime.date(2027, 1, 7) <= _hoy <= datetime.date(2027, 3, 25):
    _seo({'cuantos-dias-faltan': ('¿Cuántos días faltan para Semana Santa 2027? Cuenta atrás', 'Cuenta atrás en directo para Semana Santa 2027 (Jueves Santo 25 de marzo), las vacaciones y cualquier fecha que elijas: días, horas y minutos.')})
if datetime.date(2026, 12, 23) <= _hoy <= datetime.date(2027, 1, 7):
    _seo({'premio-loteria-navidad': ('Lotería del Niño 2027: cuánto cobras tras Hacienda', 'Calcula lo que te queda limpio de tu premio del Niño (6 de enero) o de Navidad: Hacienda retiene el 20 % de lo que pase de 40.000 € por décimo.')})


# --- Mejoras (22/12/2026, 6:23; foco de Pedro: visitas y AdSense) ---
# Antigüedad laboral (197 impresiones en posición 7,5 a 28 días): trienios según el año de alta, la antigüedad en la indemnización con euros, dónde ver tu fecha de antigüedad y más FAQ.
def _ant_tabla():
    ws = [2026, 2024, 2022, 2021, 2019, 2017, 2015, 2012, 2010, 2007, 2002, 1997]
    r = ""
    for y in ws:
        n = 2027 - y
        r += f"<tr><td>1 de enero de {y}</td><td>{n} {'año' if n == 1 else 'años'}</td><td>{n // 3}</td><td>{n // 5}</td><td>{n // 6}</td><td>1 de enero de {y + 3 * (n // 3 + 1)}</td></tr>"
    return r
def _ant_ind():
    sd = 1800 * 14 / 365
    f = lambda x: f"{x:,.0f}".replace(",", ".")
    r = ""
    for n in (1, 2, 5, 10, 15, 20, 25):
        im, ob = min(33 * n, 720), min(20 * n, 360)
        tt = f"{12 * n} días · {f(12 * n * sd)} €" if n <= 5 else "—"
        r += f"<tr><td>{n} {'año' if n == 1 else 'años'}</td><td>{im} días · {f(im * sd)} €</td><td>{ob} días · {f(ob * sd)} €</td><td>{tt}</td></tr>"
    return r
_add("calcular-antiguedad-laboral", "<h2>Qué periodos cuentan y cuáles no</h2>", """<h2>Trienios cumplidos según el año en que entraste</h2>
<p>Antigüedad a <b>1 de enero de 2027</b> si tu fecha de alta es el 1 de enero de cada año. Si entraste otro día, el trienio se cumple ese mismo día y mes: pon tu fecha exacta en la calculadora.</p>
<div style="overflow-x:auto"><table><tr><th>Fecha de alta</th><th>Antigüedad</th><th>Trienios</th><th>Quinquenios</th><th>Sexenios</th><th>Próximo trienio</th></tr>""" + _ant_tabla() + """</table></div>
<h2>La antigüedad en la indemnización por despido</h2>
<p>Donde más pesa la antigüedad es en el despido: la indemnización se calcula en días de salario por cada año trabajado, y los meses sueltos se cuentan a prorrata (artículos 49, 53 y 56 del Estatuto de los Trabajadores). Ejemplo con un sueldo de <b>1.800 € brutos al mes en 14 pagas</b>, que son unos 69 € de salario diario:</p>
<div style="overflow-x:auto"><table><tr><th>Antigüedad</th><th>Improcedente (33 días por año, máx. 720)</th><th>Objetivo (20 días por año, máx. 360)</th><th>Fin de contrato temporal (12 días por año)</th></tr>""" + _ant_ind() + """</table></div>
<p class="note">Si tu contrato empezó antes del 12 de febrero de 2012, el tiempo anterior a esa fecha se indemniza a 45 días por año en el despido improcedente, con otros topes. Para tu caso exacto, usa la <a href="indemnizacion-despido.html">calculadora de indemnización por despido</a>.</p>
<h2>Dónde ver tu fecha de antigüedad</h2>
<p>En la <b>cabecera de la nómina</b> suele figurar tu fecha de antigüedad, que es la que usa la empresa para los trienios. Si no coincide con la de tu primer contrato, compárala con tu <b>informe de vida laboral</b>, que puedes descargar gratis en la <a href="https://sede.seg-social.gob.es/" rel="noopener" target="_blank">sede electrónica de la Seguridad Social</a> con certificado, Cl@ve o un SMS al móvil: ahí aparece cada alta y baja en cada empresa, con sus fechas. Si encadenaste contratos temporales en la misma empresa y la nómina pone la fecha del último, reclámalo por escrito: puede cambiar tus trienios y tu indemnización. Para contar los días exactos entre dos fechas de alta y baja, usa <a href="dias-entre-fechas.html">días entre dos fechas</a>.</p>
<h2>Qué periodos cuentan y cuáles no</h2>""")
_set("calcular-antiguedad-laboral", 4, lambda f: list(f) + [
    ("¿Dónde puedo ver mi antigüedad en la empresa?", "En la cabecera de tu nómina suele aparecer la fecha de antigüedad. Para comprobarla, descarga gratis el informe de vida laboral en la sede electrónica de la Seguridad Social: indica cada alta y baja con sus fechas."),
    ("¿Cuántos trienios tengo si entré en 2017?", "Si entraste el 1 de enero de 2017, a 1 de enero de 2027 llevas 10 años y tienes 3 trienios (cumplidos en 2020, 2023 y 2026); el cuarto llega el 1 de enero de 2029. Con otra fecha de alta, ponla en la calculadora."),
    ("¿Se pierde la antigüedad al pasar de temporal a indefinido?", "No en la misma empresa si no hay una ruptura real entre contratos: la antigüedad se cuenta desde el primer contrato. Si entre contratos hubo huecos largos, puede discutirse; revisa tu vida laboral y tu convenio.")])
_set("calcular-antiguedad-laboral", 2, "Calcula tu antigüedad laboral en años, meses y días desde la fecha de alta, cuántos trienios o quinquenios llevas y cuándo llega el siguiente. Tabla por año de alta y lo que vale en el despido.")

# Cuenta atrás (527 impresiones en posición 10,1): tabla día a día que se rehace con la fecha de generación (antes, fija del 15 al 24 de diciembre)
def _cd_tabla():
    hoy = datetime.date.today()
    ev = [("Nochebuena", datetime.date(2026, 12, 24)), ("Navidad", datetime.date(2026, 12, 25)), ("Nochevieja", datetime.date(2026, 12, 31)),
          ("Año Nuevo", datetime.date(2027, 1, 1)), ("Reyes", datetime.date(2027, 1, 6)), ("Jueves Santo", datetime.date(2027, 3, 25)), ("Domingo de Pascua", datetime.date(2027, 3, 28))]
    ev = [e for e in ev if e[1] > hoy][:4]
    dsem = ["Lun.", "Mar.", "Mié.", "Jue.", "Vie.", "Sáb.", "Dom."]
    mes = {12: "dic.", 1: "ene.", 2: "feb.", 3: "mar."}
    h = "<tr><th>Si hoy es…</th>" + "".join(f"<th>{n} ({d.day} {mes[d.month]})</th>" for n, d in ev) + "</tr>"
    for i in range(10):
        d = hoy + datetime.timedelta(days=i)
        h += f"<tr><td>{dsem[d.weekday()]} {d.day} {mes.get(d.month, '')}</td>" + "".join(f"<td>{(e - d).days if e > d else ('hoy' if e == d else '—')}</td>" for _, e in ev) + "</tr>"
    return h
def _cd_fix(b):
    import re
    i = b.index("<h2>Días que quedan para Nochebuena, Navidad y Reyes, día a día</h2>")
    j = b.index("</table></div>", i)
    return b[:i] + "<h2>Días que quedan para las próximas fiestas, día a día</h2>\n<div style=\"overflow-x:auto\"><table>" + _cd_tabla() + b[j:]
_set("cuantos-dias-faltan", 3, _cd_fix)
_set("cuantos-dias-faltan", 4, lambda f: list(f) + [
    ("¿Cuántos días faltan para 2027?", "El 1 de enero de 2027 cae en viernes. La cuenta atrás de arriba te dice los días, horas y minutos que quedan para las 00:00 de Nochevieja; el 22 de diciembre quedan 10 días."),
    ("¿Cuándo es Semana Santa en 2027?", "Muy pronto: el Jueves Santo es el 25 de marzo, el Viernes Santo el 26 y el Domingo de Pascua el 28 de marzo de 2027. Elige la fecha en la calculadora para ver cuánto falta.")])


# --- Mejoras (25/12/2026, 6:23; foco de Pedro: visitas y AdSense) ---
# Calendario laboral 2027 (13 vistas; búsqueda fuerte en enero): tabla estática con los festivos de cada comunidad, sacada de FEST27 (BOE-A-2026-21254),
# para que se lea sin JavaScript y responda «festivos 2027 + comunidad».
_DS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
_MS = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
def _f27(d):
    x = datetime.date.fromisoformat(d); return f"{_DS[x.weekday()]} {x.day} de {_MS[x.month - 1]}"
def _cal_ccaa():
    nat = sum(1 for d, n, c in FEST27 if c == _ALL)
    r = ""
    for cod, nom in CCAA:
        prop = [(d, n) for d, n, c in FEST27 if c != _ALL and cod in c.split()]
        tot = nat + len(prop) + (1 if cod == "CN" else 0)
        lst = "; ".join(f"{_f27(d)} ({n})" for d, n in prop)
        if cod == "CN":
            lst += "; y la fiesta de cada isla"
        r += f"<tr><td>{nom}</td><td>{lst}</td><td>{tot}</td></tr>"
    return nat, r
_n27, _t27 = _cal_ccaa()
_add("calendario-laboral-2027", "<h2>Festivos locales</h2>", f"""<h2>Festivos de 2027 de cada comunidad autónoma</h2>
<p>A los {_n27} festivos comunes se suman los que fija cada comunidad (incluido el Jueves Santo, que no es fiesta en Cataluña ni en la Comunitat Valenciana, donde se descansa el Lunes de Pascua). Esta es la lista completa de la resolución publicada en el <a href="https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-21254" rel="noopener" target="_blank">BOE</a>, sin contar las dos fiestas locales de cada municipio:</p>
<div style="overflow-x:auto"><table><tr><th>Comunidad</th><th>Festivos propios en 2027</th><th>Total sin locales</th></tr>{_t27}</table></div>
<p>Los primeros festivos del año son iguales para todos: Año Nuevo (viernes 1 de enero) y Reyes (miércoles 6). Después llegan el 1 de marzo en Andalucía y Baleares, San José (viernes 19 de marzo) en cinco comunidades y la Semana Santa, del jueves 25 al lunes 29 de marzo según la comunidad. Para aprovecharlos, mira los <a href="puentes-2027.html">puentes de 2027</a> y la <a href="guia-vacaciones-puentes-2027.html">guía para sacar más días de vacaciones</a>; para contar plazos con los festivos descontados, usa los <a href="dias-habiles.html">días hábiles entre dos fechas</a>.</p>
<h2>Festivos locales</h2>""")
_set("calendario-laboral-2027", 4, lambda f: list(f) + [("¿Cuántos festivos hay en 2027?", f"En toda España hay {_n27} festivos comunes. Con los de cada comunidad, la mayoría suma 12 días festivos, a los que se añaden 2 fiestas locales: 14 en total. La tabla de esta página recoge los de cada comunidad según el BOE.")])

# Lotería: del 23/12 al 7/01 el H1 pone primero el Niño (el título ya cambia solo).
if datetime.date(2026, 12, 23) <= _hoy <= datetime.date(2027, 1, 7):
    _set("premio-loteria-navidad", 5, "Calculadora del premio de la Lotería del Niño y de Navidad")


# --- Calendario 2027 para imprimir (28/12/2026): regalo de temporada; festivos de FEST27 (BOE-A-2026-21254) e ISLAS ---
S['tools'].append(("calendario-2027-imprimir", "Calendario 2027 para imprimir", "Calendario 2027 en A4 con los festivos de tu comunidad y de tu pueblo, gratis en PDF.", "Calendario 2027"))
for _c in S['cats']:
    if _c[0] == "calendario":
        _c[3].insert(0, "calendario-2027-imprimir")
S['src']["calendario-2027-imprimir"] = [_FEST, ("Estatuto de los Trabajadores, art. 37.2 (fiestas laborales)", "https://www.boe.es/buscar/act.php?id=BOE-A-2015-11430#a37")]
_opts2 = "".join(f'<option value="{c}"{" selected" if c=="MD" else ""}>{n}</option>' for c, n in CCAA)
P.append(("calendario-2027-imprimir", "Calendario 2027 para imprimir con festivos (PDF gratis)",
"Descarga gratis el calendario 2027 en A4 con los festivos de tu comunidad según el BOE y tus fiestas locales: el año en una hoja o un mes por hoja.",
"""<style>.c27{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:16px;margin:14px 0}.c27 .m h3{margin:0 0 6px;font-size:1rem;text-transform:capitalize}.c27 table{width:100%;border-collapse:collapse;font-size:.85rem;text-align:center}.c27 th{font-weight:600;color:#6b7185;padding:2px 0}.c27 td{padding:4px 0}.c27 .we{color:#8a90a2}.c27 .fe{background:#fde2e1;color:#b42318;font-weight:700;border-radius:4px}.c27 .lo{background:#fff1c2;font-weight:700;border-radius:4px}.c27l{columns:2 240px;font-size:.92rem;margin:8px 0}.c27l li{break-inside:avoid;margin:2px 0}</style>
<p class="lead">Elige tu comunidad, añade si quieres las dos fiestas locales de tu pueblo y descarga el <b>calendario de 2027 listo para imprimir</b>: el año entero en una hoja A4 o un mes por hoja, con los festivos marcados. Gratis, sin registro y sin marcas de agua.</p>
<div class="card">
<label>Comunidad<select id="cc">""" + _opts2 + """</select></label>
<label id="isw" style="display:none">Isla (Canarias)<select id="isl">""" + _isl + """</select></label>
<label>Fiesta local 1 (opcional)<input type="date" id="l1" min="2027-01-01" max="2027-12-31"></label>
<label>Fiesta local 2 (opcional)<input type="date" id="l2" min="2027-01-01" max="2027-12-31"></label>
<label>Formato<select id="fm"><option value="a">El año en una hoja</option><option value="m">Un mes por hoja (12 hojas)</option></select></label>
<button type="button" onclick="imp()">Imprimir o descargar en PDF</button>
</div>
<div id="cal"></div>
<h2>Qué festivos lleva el calendario</h2>
<p>Los festivos son los de la relación oficial de fiestas laborales de 2027 publicada en el BOE: los nacionales, los que cada comunidad ha elegido y, en Canarias, la fiesta de cada isla. En rojo, los festivos; en amarillo, las fiestas locales que añadas tú. Los sábados y domingos van en gris.</p>
<p>Las fiestas locales no salen en el BOE: cada ayuntamiento elige dos al año y la comunidad autónoma las publica en su boletín oficial. Búscalas en la web de tu ayuntamiento o en el boletín de tu comunidad y escríbelas arriba antes de imprimir.</p>
<h2>Cómo guardarlo en PDF o imprimirlo</h2>
<p>Pulsa el botón y en la ventana de impresión elige tu impresora o «Guardar como PDF». El año en una hoja cabe en un A4 vertical; si eliges un mes por hoja, salen 12 páginas con los días grandes para apuntar cosas. En el móvil funciona igual: el PDF se queda en tus descargas para enviarlo por WhatsApp o imprimirlo luego.</p>
<p>2027 empieza en viernes y tiene un Jueves Santo temprano (25 de marzo). Si quieres sacar el máximo partido a los festivos, mira los <a href="puentes-2027.html">puentes de 2027</a>, consulta el <a href="calendario-laboral-2027.html">calendario laboral 2027</a> con los días laborables de cada mes o calcula tus <a href="calculadora-vacaciones.html">días de vacaciones</a>.</p>""",
[("¿Cuántos festivos hay en 2027?", "Como máximo 14 días al año, según el Estatuto de los Trabajadores: 12 que fijan el Estado y cada comunidad (están en el BOE) y 2 fiestas locales que elige cada ayuntamiento."),
 ("¿Dónde encuentro las fiestas locales de mi pueblo?", "Las publica cada comunidad autónoma en su boletín oficial a propuesta de los ayuntamientos. También suelen estar en la web de tu ayuntamiento. Añádelas en los campos de fiesta local y saldrán marcadas."),
 ("¿Puedo imprimir el calendario 2027 en A4?", "Sí. Elige «El año en una hoja» para un A4 vertical o «Un mes por hoja» para 12 páginas. En la ventana de impresión puedes guardarlo como PDF.")],
"Calendario 2027 para imprimir con los festivos de tu comunidad",
"const F=" + _fj + """;
const MS=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];
const $=i=>document.getElementById(i),k=(m,d)=>'2027-'+String(m+1).padStart(2,'0')+'-'+String(d).padStart(2,'0');
function fest(){const c=$('cc').value,fs={};F.forEach(x=>{if(x[2].includes(c))fs[x[0]]=[x[1],'fe'];});
if(c=='CN'&&$('isl').value){const p=$('isl').value.split('|');fs[p[0]]=['Fiesta de '+p[1],'fe'];}
['l1','l2'].forEach(i=>{const v=$(i).value;if(v&&v.startsWith('2027'))fs[v]=['Fiesta local','lo'];});return fs;}
function mes(m,fs){let h='<div class="m"><h3>'+MS[m]+' 2027</h3><table><tr><th>L</th><th>M</th><th>X</th><th>J</th><th>V</th><th>S</th><th>D</th></tr><tr>';
const pr=(new Date(2027,m,1).getDay()+6)%7,n=new Date(2027,m+1,0).getDate();for(let i=0;i<pr;i++)h+='<td></td>';
for(let d=1;d<=n;d++){const w=(pr+d-1)%7,f=fs[k(m,d)];h+='<td class="'+(f?f[1]:(w>4?'we':''))+'"'+(f?' title="'+f[0]+'"':'')+'>'+d+'</td>';if(w==6&&d<n)h+='</tr><tr>';}
return h+'</tr></table></div>';}
function draw(){$('isw').style.display=$('cc').value=='CN'?'':'none';const fs=fest(),nom=$('cc').selectedOptions[0].text;let h='<div class="c27">';for(let m=0;m<12;m++)h+=mes(m,fs);h+='</div>';
const ks=Object.keys(fs).sort(),fe=ks.filter(x=>fs[x][1]=='fe').length,lo=ks.length-fe;
h+='<p><b>'+nom+': '+fe+' festivos oficiales'+(lo?' y '+lo+' local'+(lo>1?'es':''):'')+' en 2027.</b></p><ul class="c27l">'+ks.map(x=>{const d=new Date(x+'T12:00');return '<li>'+d.toLocaleDateString('es-ES',{weekday:'short',day:'numeric',month:'long'})+': '+fs[x][0]+'</li>';}).join('')+'</ul>';$('cal').innerHTML=h;}
function imp(){draw();const fs=fest(),nom=$('cc').selectedOptions[0].text,a=$('fm').value=='a';let b='';for(let m=0;m<12;m++)b+=mes(m,fs);
const css='@page{size:A4;margin:10mm}body{font-family:Arial,sans-serif;color:#1d2433;margin:0}h1{font-size:'+(a?'18':'22')+'pt;margin:0 0 6mm}.g{display:grid;grid-template-columns:'+(a?'repeat(3,1fr)':'1fr')+';gap:'+(a?'6mm':'0')+'}.m{break-inside:avoid'+(a?'':';break-after:page')+'}.m h3{text-transform:capitalize;margin:0 0 2mm;font-size:'+(a?'11':'20')+'pt}table{width:100%;border-collapse:collapse;text-align:center;font-size:'+(a?'9':'16')+'pt}th{color:#6b7185}td{padding:'+(a?'1.2mm 0':'7mm 0')+';'+(a?'':'border:1px solid #ddd;vertical-align:top;text-align:left;padding-left:2mm;height:22mm')+'}.we{color:#8a90a2}.fe{background:#fde2e1;color:#b42318;font-weight:700}.lo{background:#fff1c2;font-weight:700}.ft{font-size:8pt;color:#6b7185;margin-top:4mm}';
const fr=document.createElement('iframe');fr.style.cssText='position:fixed;width:0;height:0;border:0';document.body.appendChild(fr);
const doc=fr.contentWindow.document;doc.open();doc.write('<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Calendario 2027 '+nom+'</title><style>'+css+'</style></head><body><h1>Calendario 2027 · '+nom+'</h1><div class="g">'+b+'</div><p class="ft">Festivos según el BOE (Resolución de 8 de octubre de 2026). calculadoradias.es</p></body></html>');doc.close();
setTimeout(()=>{fr.contentWindow.focus();fr.contentWindow.print();setTimeout(()=>fr.remove(),2000);},300);}
['cc','isl','l1','l2'].forEach(i=>$(i).addEventListener('change',draw));draw();"""))
for _i, _p in enumerate(P):
    if _p[0] in ("calendario-laboral-2027", "puentes-2027", "horas-trabajo-2027") and "calendario-2027-imprimir" not in _p[3]:
        _p = list(_p); _p[3] = _p[3] + '<p><b>¿Lo quieres en papel?</b> Descarga gratis el <a href="calendario-2027-imprimir.html">calendario 2027 para imprimir</a> con los festivos de tu comunidad y de tu pueblo.</p>'; P[_i] = tuple(_p)


# --- Mejoras (29/12/2026, 6:23; plan tras el rechazo de AdSense del 26/12: páginas cortas primero y las de primera página sin clics) ---
_D = datetime.date
def _fd(d, y=False):
    return f"{_DS[d.weekday()]} {d.day} de {_MS[d.month - 1]}" + (f" de {d.year}" if y else "")
def _nf(x, n=0):
    return f"{x:,.{n}f}".replace(",", "X").replace(".", ",").replace("X", ".")

# 1) Calculadora de horas (de las más cortas): horarios habituales con sus horas, horas al mes y al año según la jornada, y valor de la hora extra.
def _hh_tabla():
    hs = [("De 9:00 a 18:00 con 1 h para comer", 9 * 60 - 60), ("De 8:00 a 17:00 con 1 h para comer", 8 * 60), ("De 9:00 a 14:00 y de 16:00 a 19:00 (partida)", 8 * 60),
          ("De 8:00 a 15:00 (continua)", 7 * 60), ("De 7:00 a 15:00 con 30 min sin pagar", 7 * 60 + 30), ("De 8:00 a 14:30 (verano)", 6 * 60 + 30), ("De 22:00 a 6:00 (noche)", 8 * 60)]
    hm = lambda m: f"{m // 60} h" + (f" {m % 60} min" if m % 60 else "")
    return "".join(f"<tr><td>{n}</td><td>{hm(m)}</td><td>{hm(m * 5)}</td><td>{_nf(m * 5 * 52 / 12 / 60, 1)} h</td></tr>" for n, m in hs)
_DL27 = sum(1 for i in range(365) if (_D(2027, 1, 1) + datetime.timedelta(days=i)).weekday() < 5)
def _hj_tabla():
    dias = _DL27 - 22 - 12
    return "".join(f"<tr><td>{_nf(h, 1).replace(',0', '')} h</td><td>{_nf(h / 5, 1).replace(',0', '')} h</td><td>{_nf(h * 52 / 12, 1)} h</td><td>{_nf(h / 5 * dias)} h</td></tr>" for h in (40, 39, 38.5, 37.5, 35, 30, 25, 20)), dias
_hjt, _hjd = _hj_tabla()
_hext = 1800 * 14 / (_hjd * 8)
_add("calculadora-horas", "<h2>Jornada máxima y horas extra en España</h2>", f"""<h2>Cuántas horas son los horarios más habituales</h2>
<p>Horas trabajadas de los horarios que más se repiten en España, descontando el descanso que no se paga, con 5 días a la semana:</p>
<div style="overflow-x:auto"><table><tr><th>Horario</th><th>Al día</th><th>A la semana</th><th>Al mes</th></tr>{_hh_tabla()}</table></div>
<p>El turno de noche de 22:00 a 6:00 son 8 horas aunque cruce la medianoche: la calculadora suma el día siguiente sola. Si tu horario no está, escríbelo arriba con el segundo tramo si haces jornada partida.</p>
<h2>Horas al mes y al año según tu jornada semanal</h2>
<p>Las horas al año salen de los {_DL27} días de lunes a viernes que tiene 2027, menos 22 días laborables de vacaciones (los 30 días naturales del Estatuto) y unos 12 festivos que caen entre semana: unos <b>{_hjd} días de trabajo</b>. Tu convenio puede fijar otra jornada anual.</p>
<div style="overflow-x:auto"><table><tr><th>Jornada semanal</th><th>Al día (5 días)</th><th>Al mes</th><th>Al año (2027, aprox.)</th></tr>{_hjt}</table></div>
<p>Para el cálculo exacto con los festivos de tu comunidad, mes a mes, usa las <a href="horas-trabajo-2027.html">horas de trabajo de 2027</a> o el <a href="calendario-laboral-2027.html">calendario laboral 2027</a>.</p>
<h2>Cuánto vale tu hora (y una hora extra)</h2>
<p>Para saber lo que cobras por hora, divide tu salario bruto anual entre las horas que trabajas al año. Ejemplo: con <b>1.800 € brutos al mes en 14 pagas</b> (25.200 € al año) y jornada de 40 horas, son unas {_hjd * 8:,} horas al año en 2027 y <b>{_nf(_hext, 2)} € brutos por hora</b>. Una hora extra no puede pagarse por debajo de ese valor; tu convenio dice si se paga más. Si este mes haces 10 horas extra, son al menos {_nf(_hext * 10, 2)} € brutos de más en la nómina, o 10 horas de descanso en los cuatro meses siguientes si se compensan así.</p>
<h2>Jornada máxima y horas extra en España</h2>""".replace(f"{_hjd * 8:,}", _nf(_hjd * 8)))
_set("calculadora-horas", 4, lambda f: list(f) + [
    ("¿Cuántas horas son de 9 a 14 y de 16 a 19?", "8 horas: 5 por la mañana (de 9:00 a 14:00) y 3 por la tarde (de 16:00 a 19:00). A la semana, con 5 días, son 40 horas, unas 173 al mes."),
    ("¿Cuántas horas al año son 40 horas semanales?", f"En 2027, unas {_nf(_hjd * 8)} horas: {_DL27} días de lunes a viernes menos 22 de vacaciones y unos 12 festivos entre semana dan {_hjd} días de 8 horas. Muchos convenios fijan entre 1.750 y 1.800 horas al año.")])
_seo({'calculadora-horas': ('Calculadora de horas trabajadas: suma horas y horas extra', 'Suma las horas trabajadas entre entrada y salida, con descansos, jornada partida o de noche: total del día, la semana, el mes y el año, y lo que vale tu hora extra.')})

# 2) Calculadora de embarazo (de las más cortas): tabla de fecha probable de parto según la última regla en 2027, semanas en meses y FAQ.
def _emb_tabla():
    r = ""
    for m in range(12):
        fur = _D(2027, m + 1, 1)
        fpp, e12, e20 = fur + datetime.timedelta(days=280), fur + datetime.timedelta(weeks=12), fur + datetime.timedelta(weeks=20)
        r += f"<tr><td>{fur.day} de {_MS[fur.month - 1]} de 2027</td><td>{e12.day} de {_MS[e12.month - 1]}</td><td>{e20.day} de {_MS[e20.month - 1]}</td><td><b>{_fd(fpp, True)}</b></td></tr>"
    return r
_fpp1 = _D(2027, 1, 1) + datetime.timedelta(days=280)
_add("calculadora-embarazo", "<h2>Calendario orientativo de pruebas</h2>", f"""<h2>Fecha probable de parto según tu última regla</h2>
<p>Si tu última regla empezó el día 1 de cada mes de 2027 y tus ciclos son de 28 días, estas son las fechas que salen con la regla de Naegele (280 días). Para otro día, suma o resta los días de diferencia, o ponlo en la calculadora:</p>
<div style="overflow-x:auto"><table><tr><th>Primer día de la última regla</th><th>Semana 12</th><th>Semana 20</th><th>Fecha probable de parto</th></tr>{_emb_tabla()}</table></div>
<h2>Semanas de embarazo en meses</h2>
<p>Las semanas no encajan exactas en meses, por eso cada guía da tablas algo distintas. Esta es la equivalencia más usada:</p>
<table><tr><th>Mes</th><th>Semanas</th><th>Trimestre</th></tr>
<tr><td>1.º mes</td><td>1 a 4</td><td rowspan="3">Primero</td></tr><tr><td>2.º mes</td><td>5 a 8</td></tr><tr><td>3.º mes</td><td>9 a 13</td></tr>
<tr><td>4.º mes</td><td>14 a 17</td><td rowspan="3">Segundo</td></tr><tr><td>5.º mes</td><td>18 a 22</td></tr><tr><td>6.º mes</td><td>23 a 27</td></tr>
<tr><td>7.º mes</td><td>28 a 31</td><td rowspan="3">Tercero</td></tr><tr><td>8.º mes</td><td>32 a 35</td></tr><tr><td>9.º mes</td><td>36 a 40</td></tr></table>
<p>Para contar los días que faltan hasta la fecha probable de parto, usa la <a href="cuantos-dias-faltan.html">cuenta atrás</a>; para saber qué día de la semana cae, la calculadora de <a href="que-dia-de-la-semana.html">día de la semana</a>.</p>
<h2>Calendario orientativo de pruebas</h2>""")
_set("calculadora-embarazo", 4, lambda f: list(f) + [
    ("Si mi última regla fue el 1 de enero de 2027, ¿cuándo salgo de cuentas?", f"Con ciclos de 28 días, la fecha probable de parto es el {_fd(_fpp1, True)}: 280 días después. La semana 12 sería a finales de marzo y la 20, a mediados de mayo. Tu matrona puede ajustarla con la primera ecografía."),
    ("¿De cuántos meses estoy si estoy de 16 semanas?", "Estás en el cuarto mes (semanas 14 a 17), ya en el segundo trimestre. A las 20 semanas estarías a mitad de embarazo, en el quinto mes.")])

# 3) Qué día de la semana (614 impresiones en posición 8,2 y 0 clics): la tabla de fines de semana se rehace con la fecha de generación
#    (antes, fija de diciembre y enero) y se añade otra con las fechas señaladas de 2027.
_EVQ = {_D(2027, 1, 1): "Año Nuevo", _D(2027, 1, 6): "Reyes", _D(2027, 1, 17): "San Antón", _D(2027, 2, 9): "Martes de Carnaval", _D(2027, 2, 14): "San Valentín",
        _D(2027, 3, 19): "San José y Día del Padre", _D(2027, 3, 25): "Jueves Santo", _D(2027, 3, 26): "Viernes Santo", _D(2027, 3, 29): "Lunes de Pascua"}
def _fs_tabla():
    hoy = _D.today(); s = hoy + datetime.timedelta(days=(5 - hoy.weekday()) % 7 or 7)
    r = ""
    for _ in range(8):
        d = s + datetime.timedelta(days=1)
        cerca = [f"{n} ({_DS[x.weekday()]} {x.day})" for x, n in _EVQ.items() if s - datetime.timedelta(days=2) <= x <= d + datetime.timedelta(days=1)]
        r += f"<tr><td>{s.day} de {_MS[s.month - 1]}</td><td>{d.day} de {_MS[d.month - 1]}</td><td>{'; '.join(cerca) if cerca else '—'}</td></tr>"
        s += datetime.timedelta(days=7)
    return r
def _fs_fix(b):
    i = b.index("<h2>Fines de semana de diciembre de 2026 y enero de 2027</h2>"); j = b.index("</table>", i) + len("</table>")
    return b[:i] + "<h2>Los próximos fines de semana y qué fiestas tienen cerca</h2>\n<table><tr><th>Sábado</th><th>Domingo</th><th>Fiestas cerca</th></tr>" + _fs_tabla() + "</table>" + b[j:]
_set("que-dia-de-la-semana", 3, _fs_fix)
_s27 = [("Día del Padre (San José)", _D(2027, 3, 19)), ("Domingo de Ramos", _D(2027, 3, 21)), ("Día de la Madre (primer domingo de mayo)", _D(2027, 5, 2)),
        ("San Juan", _D(2027, 6, 24)), ("Santiago Apóstol", _D(2027, 7, 25)), ("Asunción", _D(2027, 8, 15)), ("Halloween", _D(2027, 10, 31)),
        ("Black Friday", _D(2027, 11, 26)), ("Nochebuena", _D(2027, 12, 24)), ("Nochevieja", _D(2027, 12, 31))]
_add("que-dia-de-la-semana", "<h2>¿Por qué cada año cambia el día?</h2>", """<h2>Qué día cae cada fecha señalada de 2027</h2>
<div style="overflow-x:auto"><table><tr><th>Fecha</th><th>Día de la semana</th></tr>""" + "".join(
    f"<tr><td>{n}: {d.day} de {_MS[d.month - 1]}</td><td>{_DS[d.weekday()]}</td></tr>" for n, d in _s27) + """</table></div>
<p>En 2027 Nochebuena y Nochevieja caen en viernes, y el 25 de diciembre en sábado. Para ver qué festivos te tocan en tu comunidad, mira el <a href="calendario-laboral-2027.html">calendario laboral 2027</a> o imprime el <a href="calendario-2027-imprimir.html">calendario 2027</a> con ellos marcados.</p>
<h2>¿Por qué cada año cambia el día?</h2>""")
_seo({'que-dia-de-la-semana': ('¿Qué día cae? Día de la semana de cualquier fecha (2027)', 'Reyes 2027 cae en miércoles, San Valentín en domingo y Jueves Santo el 25 de marzo. Mira qué día de la semana cae cualquier fecha, tu cumpleaños o el sábado que viene.')})


# --- Mejoras (01/01/2027, 6:23; plan AdSense tras el rechazo del 26/12: páginas más cortas primero) ---
# 1) Indemnización por despido (una de las más cortas): título 2027, tabla de indemnizaciones por años y salario (arts. 53 y 56 ET: 33 días con
#    tope de 24 mensualidades y 20 días con tope de 12; salario diario = bruto anual / 365), ejemplo con tiempo anterior al 12/02/2012 y qué hacer
#    al recibir la carta (20 días hábiles, art. 59.3 ET y art. 103 LRJS).
def _ind_tabla():
    r = ""
    for an in (1, 3, 5, 10, 15):
        r += f"<tr><td>{an} {'año' if an == 1 else 'años'}</td>"
        for sal in (20000, 30000, 40000):
            sd = sal / 365
            imp = min(sd * 33 * an, sal * 2); obj = min(sd * 20 * an, sal)
            r += f"<td>{_nf(imp)} € / {_nf(obj)} €</td>"
        r += "</tr>"
    return r
def _ind_pre():
    sd = 30000 / 365
    m1 = 24   # del 1/3/2010 al 11/2/2012: 1 año, 11 meses y 11 días -> 24 meses (la fracción de mes cuenta como mes)
    m2 = 180  # del 12/2/2012 al 31/1/2027: 14 años, 11 meses y 20 días -> 180 meses
    d1 = 45 * m1 / 12; d2 = 33 * m2 / 12
    return d1, d2, sd, (d1 + d2) * sd
_d1, _d2, _sdp, _tp = _ind_pre()
_add("indemnizacion-despido", "<h2>Impuestos, plazos y finiquito</h2>", f"""<h2>¿Cuánto me corresponde? Tabla de indemnizaciones en 2027</h2>
<p>Indemnización por <b>despido improcedente / despido objetivo</b> según los años trabajados y el salario bruto anual (con pagas extra), para contratos que empezaron después del 12 de febrero de 2012:</p>
<div style="overflow-x:auto"><table><tr><th>Antigüedad</th><th>20.000 € al año</th><th>30.000 € al año</th><th>40.000 € al año</th></tr>{_ind_tabla()}</table></div>
<p>Con un salario de 30.000 €, cada año trabajado suma unos <b>2.712 € si el despido es improcedente</b> y unos <b>1.644 € si es objetivo</b>. La diferencia entre uno y otro es la razón por la que tantos despidos objetivos acaban en conciliación: si la empresa no demuestra la causa económica, técnica, organizativa o de producción, el despido se declara improcedente y hay que pagar la diferencia.</p>
<h2>Si empezaste a trabajar antes del 12 de febrero de 2012</h2>
<p>La reforma laboral de 2012 bajó la indemnización por despido improcedente de 45 a 33 días por año, pero solo para el tiempo trabajado desde entonces. El tiempo anterior se sigue pagando a 45 días. Ejemplo: alta el 1 de marzo de 2010, despido improcedente el 31 de enero de 2027 y 30.000 € brutos al año (salario diario de {_nf(_sdp, 2)} €):</p>
<table><tr><th>Tramo</th><th>Meses (redondeando al alza)</th><th>Días de indemnización</th></tr>
<tr><td>Hasta el 11/02/2012, a 45 días por año</td><td>24</td><td>{_nf(_d1, 2)}</td></tr>
<tr><td>Desde el 12/02/2012, a 33 días por año</td><td>180</td><td>{_nf(_d2, 2)}</td></tr>
<tr><td><b>Total</b></td><td>204</td><td><b>{_nf(_d1 + _d2, 2)} días: {_nf(_tp)} €</b></td></tr></table>
<p>Como los días no pasan de 720, el tope es el de 24 mensualidades. Si solo con el tramo anterior a 2012 ya superaras 720 días, el tope sube hasta ese importe, con un máximo de 42 mensualidades.</p>
<h2>Qué hacer al recibir la carta de despido</h2>
<ol><li><b>Firma como «no conforme»</b> (o «recibí, no conforme»): firmar solo acredita que la has recibido, no que estés de acuerdo.</li>
<li><b>Comprueba la fecha de efectos y la antigüedad</b> que pone la carta; si la antigüedad está mal, la indemnización también. Puedes calcular la tuya con la <a href="calcular-antiguedad-laboral.html">calculadora de antigüedad</a>.</li>
<li><b>Revisa el finiquito antes de firmarlo</b>: salario de los días trabajados del mes, vacaciones no disfrutadas y parte de las pagas extra. Haz la cuenta en la <a href="calcular-finiquito.html">calculadora del finiquito</a>.</li>
<li><b>Tienes 20 días hábiles</b> (sin sábados, domingos ni festivos) para presentar la papeleta de conciliación si quieres reclamar. Es un plazo de caducidad: si se pasa, ya no se puede reclamar.</li>
<li><b>Pide el paro</b> en los 15 días hábiles siguientes al despido; mira cuánto te corresponde en la <a href="calcular-paro.html">calculadora del paro</a>.</li></ol>
<h2>Impuestos, plazos y finiquito</h2>""")
_set("indemnizacion-despido", 4, lambda f: list(f) + [
    ("¿Cuánto es la indemnización por 10 años trabajados?", "Con 30.000 € brutos al año, unos 27.123 € si el despido es improcedente (33 días por año) y unos 16.438 € si es objetivo (20 días por año). Si parte de esos años son anteriores al 12 de febrero de 2012, ese tramo se paga a 45 días por año."),
    ("¿Cuánto tiempo tengo para reclamar un despido?", "20 días hábiles desde el día siguiente a la fecha de efectos del despido, sin contar sábados, domingos ni festivos. En ese plazo hay que presentar la papeleta de conciliación; si no hay acuerdo, se presenta la demanda en el juzgado de lo social.")])
_seo({'indemnizacion-despido': ('Calcular indemnización por despido 2027: tabla y calculadora', 'Calcula tu indemnización por despido improcedente (33 días por año) u objetivo (20 días) con tu antigüedad y salario. Tabla por años trabajados y qué hacer con la carta.')})

# 2) Semana Santa 2027 (corta; búsqueda que crece desde enero): cuántos días de vacaciones hacen falta según la comunidad (festivos del BOE-A-2026-21254)
#    y fechas de Carnaval 2027 (martes 9/2, 47 días antes del 28/3).
_add("semana-santa", "<h2>Cómo se calcula la fecha de Semana Santa</h2>", """<h2>Semana Santa 2027: cuántos días de vacaciones necesitas</h2>
<p>Con el Jueves y el Viernes Santo festivos, pedir <b>tres días</b> basta para tener nueve seguidos. Depende de qué festivos tenga tu comunidad:</p>
<div style="overflow-x:auto"><table><tr><th>Festivos de tu comunidad</th><th>Días que pides</th><th>Días seguidos libres</th></tr>
<tr><td>Jueves y Viernes Santo (Madrid, Andalucía, Castilla y León, Galicia y la mayoría)</td><td>Lunes 22 a miércoles 24 de marzo (3)</td><td>Del sábado 20 al domingo 28: <b>9 días</b></td></tr>
<tr><td>Jueves, Viernes y Lunes de Pascua (Illes Balears, Navarra, País Vasco, La Rioja)</td><td>Lunes 22 a miércoles 24 de marzo (3)</td><td>Del sábado 20 al lunes 29: <b>10 días</b></td></tr>
<tr><td>Viernes Santo y Lunes de Pascua (Cataluña, Comunitat Valenciana)</td><td>Lunes 22 a jueves 25 de marzo (4)</td><td>Del sábado 20 al lunes 29: <b>10 días</b></td></tr>
<tr><td>Cualquier comunidad, la semana de Pascua</td><td>Martes 30 de marzo a viernes 2 de abril (4 o 3)</td><td>Del jueves 25 o viernes 26 al domingo 4 de abril: <b>10-11 días</b></td></tr></table></div>
<p>Si tu convenio cuenta las vacaciones en días naturales y no laborables, pedir una semana completa de lunes a domingo consume siete días aunque haya festivos dentro. Cuenta los días laborables exactos de tu petición con la <a href="dias-habiles.html">calculadora de días hábiles</a> y mira los demás puentes del año en <a href="puentes-2027.html">puentes de 2027</a>. Las vacaciones escolares de Semana Santa las fija cada comunidad en su calendario escolar: no siempre coinciden con los festivos laborales.</p>
<p><b>Otras fechas de 2027 que dependen de la Pascua:</b> el martes de Carnaval es el <b>9 de febrero</b> y el Miércoles de Ceniza, el 10 de febrero; Pentecostés cae el 16 de mayo y el Corpus Christi, el jueves 27 de mayo.</p>
<h2>Cómo se calcula la fecha de Semana Santa</h2>""")
_set("semana-santa", 4, lambda f: list(f) + [
    ("¿Cuántos días de vacaciones necesito para Semana Santa 2027?", "Tres: del lunes 22 al miércoles 24 de marzo. Con el Jueves y el Viernes Santo festivos y los fines de semana, tienes nueve días seguidos, del 20 al 28 de marzo. En Cataluña y la Comunitat Valenciana, donde el Jueves Santo no es festivo, hacen falta cuatro para tener diez días, hasta el Lunes de Pascua."),
    ("¿Cuándo es Carnaval en 2027?", "El martes de Carnaval es el 9 de febrero de 2027 y el Miércoles de Ceniza, el 10. Se calculan desde el Domingo de Resurrección (28 de marzo): 47 y 46 días antes.")])

# 3) Cuenta atrás: el H1 sigue la temporada, igual que el título (hasta ahora decía Navidad todo el año).
def _cd_sel(v):
    def f(body):
        o = f'<option value="{v}">'; assert o in body
        return body.replace(' selected>', '>').replace(o, f'<option value="{v}" selected>', 1)
    return f
if datetime.date(2027, 1, 1) <= _hoy <= datetime.date(2027, 1, 6):
    _set("cuantos-dias-faltan", 5, "¿Cuántos días faltan para Reyes? Cuenta atrás en directo")
    _set("cuantos-dias-faltan", 3, _cd_sel("01-06"))
elif datetime.date(2027, 1, 7) <= _hoy <= datetime.date(2027, 3, 25):
    _set("cuantos-dias-faltan", 5, "¿Cuántos días faltan para Semana Santa? Cuenta atrás en directo")
    _set("cuantos-dias-faltan", 3, _cd_sel("ss"))
_seo({'calculadora-vacaciones': ('¿Cuántos días de vacaciones me quedan? Calculadora 2027', 'Calcula los días de vacaciones que te corresponden en 2027 según lo trabajado, los que te quedan de 2026 y cuándo caducan. Días naturales o laborables.'),
      'calcular-finiquito': ('Calcular finiquito 2027: vacaciones, pagas y días', 'Calcula tu finiquito en 2027: salario de los días trabajados, vacaciones no disfrutadas y parte proporcional de las pagas extra. Con ejemplo y qué revisar antes de firmar.')})

# 4) «Lo más buscado» de enero: Niño y Reyes hasta el 6/1, calendario 2027, puentes y Semana Santa.
import re as _re_f
_chf = ('<a href="premio-loteria-navidad.html">Lotería del Niño</a><a href="cuantos-dias-faltan.html">Días para Reyes</a>'
    '<a href="calendario-2027-imprimir.html">Calendario 2027 para imprimir</a><a href="calendario-laboral-2027.html">Calendario laboral 2027</a>'
    '<a href="puentes-2027.html">Puentes 2027</a><a href="semana-santa.html">Semana Santa 2027</a><a href="dias-entre-fechas.html">Días entre fechas</a>')
S['home_intro'] = _re_f.sub(r'(<nav class="share" aria-label="Lo más buscado estos días"><span>Lo más buscado estos días:</span>).*?(</nav>)', lambda m: m.group(1) + _chf + m.group(2), S['home_intro'], count=1, flags=_re_f.S)
S['home_hero'] = _re_f.sub(r'(<nav class="hchips" aria-label="Lo más buscado estos días"><span>Lo más buscado:</span>).*?(</nav>)', lambda m: m.group(1) + _chf + m.group(2), S['home_hero'], count=1, flags=_re_f.S)
