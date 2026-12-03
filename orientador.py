"""Orientación por síntomas y registro imprimible para comunidades."""
from html import escape

SINTOMAS = (
    ("techo", "Mancha en el techo", "M8 9h24v6H8z M20 19c-2 4-5 6-5 9a5 5 0 0 0 10 0c0-3-3-5-5-9z",
     "La entrada de agua puede estar alejada de la mancha. Si aparece en el último piso después de llover, interesa revisar la cubierta; si aparece en días secos, también cabe comprobar instalaciones cercanas.",
     "Fotografía la mancha completa y luego su borde con una referencia fija. Anota cuándo apareció y cuándo dejó de crecer. No pinches ni rasques el techo.",
     "/guias/documentar-una-gotera/", "Documentar la evolución de la gotera"),
    ("ventana", "Humedad alrededor de una ventana de tejado", "M8 30 16 9h16l-8 21z M16 20h16 M24 9l-8 21",
     "Puede entrar agua por el encuentro del marco con la cubierta, por el remate superior o acumularse condensación en la cara interior del cristal.",
     "Mira desde el interior si se moja primero el cristal, el borde superior del marco o la pared de un lado. Indica si el fenómeno coincide con lluvia o con mañanas frías.",
     "/trabajos/reparacion-limpieza-tejado-llanes/", "Ver el trabajo real junto a dos ventanas en Llanes"),
    ("chimenea", "Mancha junto a chimenea o pared", "M4 30 20 14l16 16 M23 17V6h7v18",
     "El agua puede entrar en la unión del faldón con el muro o el remate de la chimenea. La mancha puede desplazarse por debajo de las tejas.",
     "Indica qué lado del muro se moja y si sucede solo cuando llueve con viento. Una foto de la habitación y otra exterior tomada desde el suelo son útiles.",
     "/guias/humedad-junto-a-chimenea-o-pared/", "Reconocer el encuentro de cubierta y muro"),
    ("fachada", "Chorreo o pintura levantada en fachada", "M9 5h22v30H9z M14 13h12v9H14z M12 29h16 M32 5v17l3 5",
     "Si el agua cae desde el alero puede tratarse de un rebose, una unión o una bajante deteriorada. Una pared mojada por lluvia directa no demuestra por sí sola una gotera de tejado.",
     "Desde un lugar protegido señala dónde empieza el rastro: encima de una ventana, en una junta del canalón o a media altura de la bajante. No pintes por encima sin conocer la causa.",
     "/servicios/reparacion-de-canalones-y-bajantes/", "Revisión de canalones y bajantes"),
    ("canalon", "Agua que rebosa o gotea por el canalón", "M5 10h30v8H5z M25 18v13h8v5 M13 23v4 M18 26v4",
     "Una obstrucción, poca pendiente, una junta deteriorada o una evacuación insuficiente pueden producir síntomas parecidos.",
     "Anota si ocurre con lluvia suave o solo con aguacero y si el agua sale en un punto o por todo el borde. No pruebes el conducto con una escalera durante la lluvia.",
     "/guias/canalon-rebosa-o-gotea/", "Distinguir rebose y goteo"),
)

def enlace_orientador():
    return """<section class="wrap home-section guide-teaser"><div><p class="eyebrow">Orientación por síntomas</p><h2>¿Dónde aparece la humedad?</h2></div><div><p>Si ves una mancha en casa o agua en la fachada, elige el lugar donde aparece. Te ayudamos a describir la incidencia sin subir al tejado.</p><a class="button" href="/guias/orientador-de-goteras/">Consultar el orientador</a></div></section>"""

def orientador():
    fichas=[]
    for slug,titulo,icono,causa,observacion,url,etiqueta in SINTOMAS:
        fichas.append(f'''<details class="sintoma" id="{slug}"><summary><svg aria-hidden="true" viewBox="0 0 40 40"><path d="{icono}"/></svg><span>{escape(titulo)}</span></summary><div class="sintoma-cuerpo"><h3>Qué podría estar pasando</h3><p>{escape(causa)}</p><h3>Qué observar sin riesgo</h3><p>{escape(observacion)}</p><p><a href="{url}">{escape(etiqueta)}</a></p><a class="button" href="/preparar-consulta/#sintoma=humedad-{slug}">Preparar una consulta</a></div></details>''')
    return '''<section class="orientador"><h2>Elige el lugar donde ves el problema</h2><p>Abre la opción que más se parece a lo que observas. Puedes consultar varias: una sola avería puede provocar señales en puntos diferentes.</p>'''+''.join(fichas)+'''</section><section class="aviso-seguridad"><h2>Cuándo no esperar</h2><p>Si el techo abomba, cae material o hay agua cerca de una lámpara o instalación eléctrica, mantén a las personas alejadas, no toques los elementos mojados y solicita ayuda profesional urgente. Ante peligro inmediato, llama al 112. No subas a la cubierta ni uses una escalera para buscar la entrada.</p><p>Esta orientación no diagnostica la causa: la visita permite comprobar de dónde viene el agua.</p></section>'''

def enlace_registro():
    return '''<section><h2>Registro de mantenimiento del edificio</h2><p>Con una ficha por tramo o incidencia puedes organizar las visitas y comprobar qué queda pendiente tras cada revisión, sin mezclar avisos de diferentes portales.</p><p><a class="button" href="/guias/registro-de-mantenimiento/">Abrir ficha de mantenimiento</a></p></section>'''

def registro():
    campos=("Comunidad o referencia del inmueble", "Portal / patio / tramo de cubierta", "Fecha de observación o revisión", "Incidencia observada y condiciones de lluvia", "Punto revisado / trabajo realizado", "Fotos o número de presupuesto", "Pendiente / responsable", "Próxima comprobación prevista")
    fichas=''.join(f'<label>{escape(c)}<input autocomplete="off" type="text"></label>' for c in campos)
    return f'''<section class="registro-cubierta"><h2>Ficha por tramo o aviso</h2><p>Rellénala en tu dispositivo e imprímela o guárdala como PDF con la función de impresión del navegador. La web no envía ni guarda los datos de esta ficha.</p><div class="registro-campos">{fichas}</div><label>Estado<select><option>Pendiente de revisar</option><option>Revisión realizada</option><option>Reparación pendiente</option><option>Intervención finalizada</option><option>Comprobación posterior pendiente</option></select></label><div class="registro-acciones"><button class="button" type="button" id="imprimir-registro">Imprimir o guardar PDF</button><a class="button registro-descarga" href="/assets/registro-mantenimiento.csv" download>Descargar plantilla (CSV)</a></div><script defer src="/assets/registro.js"></script></section><section><h2>Cómo organizar las fichas</h2><ol><li>Usa una ficha distinta para cada portal, patio o tramo si la comunidad tiene varias cubiertas.</li><li>Antes de cerrar un aviso, registra si la revisión o reparación abarcó la bajante y los encuentros cercanos.</li><li>Si la incidencia reaparece, conserva la fecha de la nueva observación y relaciónala con la anterior.</li></ol><p><a href="/comunidades/">Preparar un aviso para Alero Norte</a></p></section>'''
