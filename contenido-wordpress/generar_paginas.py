import json,sys,re
media={}
for l in open(sys.argv[1]):
    k,i,u=l.rstrip('\n').split('\t'); media[k]=(int(i),u)
alts={}
for l in open(sys.argv[2]):
    k,f,n,a=l.rstrip('\n').split('\t'); alts[k]=a
out=sys.argv[3]
WA="https://wa.me/34699447293?text=Hola%2C%20quiero%20informaci%C3%B3n%20para%20reservar%20en%20Glamping%20de%20Huerta%20La%20Arboleja"
def H(t,l=2,c=False):
    attrs={} 
    if l!=2: attrs['level']=l
    if c: attrs['textAlign']='center'
    a=(' '+json.dumps(attrs,ensure_ascii=False)) if attrs else ''
    cls='wp-block-heading'+(' has-text-align-center' if c else '')
    return f'<!-- wp:heading{a} -->\n<h{l} class="{cls}">{t}</h{l}>\n<!-- /wp:heading -->\n\n'
def P(t,c=False):
    if c: return f'<!-- wp:paragraph {{"align":"center"}} -->\n<p class="has-text-align-center">{t}</p>\n<!-- /wp:paragraph -->\n\n'
    return f'<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->\n\n'
def UL(items):
    li=''.join(f'<!-- wp:list-item -->\n<li>{i}</li>\n<!-- /wp:list-item -->\n\n' for i in items)
    return f'<!-- wp:list -->\n<ul class="wp-block-list">{li}</ul>\n<!-- /wp:list -->\n\n'
def BTN(items,center=False):
    b=''.join(f'<!-- wp:button -->\n<div class="wp-block-button"><a class="wp-block-button__link wp-element-button" href="{u}">{t}</a></div>\n<!-- /wp:button -->\n\n' for t,u in items)
    if center: return f'<!-- wp:buttons {{"layout":{{"type":"flex","justifyContent":"center"}}}} -->\n<div class="wp-block-buttons">{b}</div>\n<!-- /wp:buttons -->\n\n'
    return f'<!-- wp:buttons -->\n<div class="wp-block-buttons">{b}</div>\n<!-- /wp:buttons -->\n\n'
def IMG(k):
    i,u=media[k]; a=alts[k]
    return f'<!-- wp:image {{"id":{i},"sizeSlug":"full","linkDestination":"none"}} -->\n<figure class="wp-block-image size-full"><img src="{u}" alt="{a}" class="wp-image-{i}"/></figure>\n<!-- /wp:image -->\n\n'
def GAL(keys):
    inner=''.join(IMG(k).replace('"sizeSlug":"full"','"sizeSlug":"large"').replace('size-full','size-large') for k in keys)
    return f'<!-- wp:gallery {{"linkTo":"none","align":"wide"}} -->\n<figure class="wp-block-gallery alignwide has-nested-images columns-default is-cropped">{inner}</figure>\n<!-- /wp:gallery -->\n\n'
def COLS(*cols):
    c=''.join(f'<!-- wp:column -->\n<div class="wp-block-column">{x}</div>\n<!-- /wp:column -->\n\n' for x in cols)
    return f'<!-- wp:columns {{"align":"wide"}} -->\n<div class="wp-block-columns alignwide">{c}</div>\n<!-- /wp:columns -->\n\n'
def COVER(k,inner,h=560):
    i,u=media[k]
    return (f'<!-- wp:cover {{"url":"{u}","id":{i},"dimRatio":50,"minHeight":{h},"minHeightUnit":"px","isDark":true,"align":"full"}} -->\n'
     f'<div class="wp-block-cover alignfull is-dark" style="min-height:{h}px"><span aria-hidden="true" class="wp-block-cover__background has-background-dim"></span>'
     f'<img class="wp-block-cover__image-background wp-image-{i}" alt="" src="{u}" data-object-fit="cover"/>'
     f'<div class="wp-block-cover__inner-container">{inner}</div></div>\n<!-- /wp:cover -->\n\n')
def QUOTE(t,a): return f'<!-- wp:quote -->\n<blockquote class="wp-block-quote"><!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph --><cite>{a}</cite></blockquote>\n<!-- /wp:quote -->\n\n'
def SEP(): return '<!-- wp:separator -->\n<hr class="wp-block-separator has-alpha-channel-opacity"/>\n<!-- /wp:separator -->\n\n'
def HTML(x): return f'<!-- wp:html -->\n{x}\n<!-- /wp:html -->\n\n'
inc=['Piscina','Mesa de ping pong','Pequeño gimnasio rústico con pesas y TRX','Nevera común']
ext=['Alquiler de bicicletas','Cesta de desayuno (10 €/persona)','Decoraciones personalizadas: pedidas de matrimonio, cumpleaños y baby showers']
TEL='<a href="tel:+34699447293">+34 699 447 293</a>'
MAIL='<a href="mailto:glamping.murcia@gmail.com">glamping.murcia@gmail.com</a>'
CTA=(SEP()+H('Reserva tu tienda en la huerta de Murcia',2,True)+P(f'A solo 1 km del centro de Murcia. Escríbenos por WhatsApp o llámanos al {TEL}.',True)
     +BTN([('Reservar por WhatsApp',WA),('Llamar ahora','tel:+34699447293')],True))
pages={}
pages['inicio']=('Inicio',
 COVER('t1',H('Glamping de lujo en Murcia – Huerta La Arboleja',1,True)+P('Vive una experiencia única entre naranjos, a solo 1 km del centro de Murcia.',True)+BTN([('Reservar ahora',WA),('Ver alojamientos','/alojamiento/')],True),620)
 +COLS(H('¿Te imaginas dormir bajo las estrellas, rodeado de naranjos?',2)+P('Despertar con el aroma de la huerta murciana, desayunar al aire libre y descansar en una hamaca bajo los árboles.')
       +P('En <strong>Glamping de Huerta La Arboleja</strong> te ofrecemos una escapada diferente: descanso, naturaleza y confort de hotel, en un entorno tranquilo y con encanto, a tan solo un kilómetro del corazón de Murcia.'),
       IMG('c1'))
 +SEP()+COLS(IMG('t7'),H('Confort y naturaleza en perfecta armonía',2)+P('Nuestras tiendas combinan el encanto del campo con el confort más exclusivo:')
       +UL(['Un espacio amplio y elegante','Aire acondicionado y calefacción','Baño privado','Cama doble y opción de camas supletorias','Microondas, cafetera y mini nevera'])+BTN([('Ver alojamientos','/alojamiento/')]))
 +SEP()+H('Servicios que harán tu estancia inolvidable',2,True)
 +COLS(IMG('s1')+H('Incluido en tu estancia',3)+UL(inc), IMG('s6')+H('Servicios adicionales',3)+UL(ext))
 +BTN([('Conoce todos los servicios','/servicios/')],True)
 +SEP()+H('Lo que dicen nuestros huéspedes',2,True)
 +COLS(QUOTE('Bonito lugar donde pasar unos días de vacaciones, seguro y con una atención por parte de los propietarios excelente. Volveremos.','Alejandro Vico Bastida'),
       QUOTE('¡Una pasada de sitio! Y los propietarios encantadores, volveremos seguro, recomendable 100%.','Miguel Ángel Lafuente Grillo'),
       QUOTE('La tienda es tal cual se ve en fotos, muy amplia y bonita. Todo muy limpio y acogedor. Realmente se puede descansar, no hay ruido ninguno y se pueden ver las estrellas desde la hamaca.','Karlis T Rejo'))
 +BTN([('Ver más reseñas en Google','https://www.google.com/search?q=glamping+de+huerta+la+arboleja')],True)
 +CTA,
 'Glamping de lujo entre naranjos a 1 km del centro de Murcia. Tiendas con baño privado, aire acondicionado y piscina. Reserva tu escapada.')
pages['alojamiento']=('Alojamiento',
 COVER('t12',H('Alojamientos Glamping en Murcia – Huerta La Arboleja',1,True)+P('Lujo, espacio y naturaleza a un paso de Murcia.',True)+BTN([('Reservar ahora',WA)],True),480)
 +COLS(H('Tienda estándar',2)+P('Incluye todo lo necesario para una experiencia premium:')
       +UL(['Aire acondicionado y calefacción','Cama doble + opción de 2 camas supletorias','Baño privado','Mini nevera, microondas, hervidor y cafetera con surtido de café y té','Mesa exterior para comer tranquilamente'])+BTN([('Resérvala ahora',WA)]),
       IMG('t2'))
 +GAL(['t3','t4','t5','t6','t10','t11'])
 +SEP()+COLS(IMG('t9'),H('Tienda pequeña',2)+P('Acogedora y perfecta para una escapada íntima en pareja.')+BTN([('Resérvala ahora',WA)]))
 +GAL(['t7','t8','t1'])
 +SEP()+COLS(H('Servicios incluidos',3)+UL(inc), H('Servicios adicionales',3)+UL(ext)+BTN([('Consulta tu servicio personalizado','/contacto/')]))
 +CTA,
 'Disfruta de glamping de lujo en Huerta La Arboleja, Murcia. Tiendas con baño privado, aire acondicionado y piscina. Reserva tu escapada íntima hoy.')
pages['servicios']=('Servicios',
 COVER('s2',H('Servicios del Glamping en Murcia – Huerta La Arboleja',1,True)+P('Todo lo que necesitas para desconectar y disfrutar.',True),440)
 +H('Relájate y diviértete con nuestras instalaciones',2,True)
 +COLS(IMG('s1')+H('Piscina',3)+P('Pequeña pero perfecta para refrescarte en los días de calor.'),
       IMG('s4')+H('Gimnasio y ping pong',3)+P('Un gimnasio rústico al aire libre con pesas y TRX, y mesa de ping pong.'),
       IMG('s3')+H('Jardín y nevera común',3)+P('Zonas al aire libre bajo los naranjos y nevera común para tus bebidas.'))
 +SEP()+H('Servicios adicionales y experiencias premium',2,True)
 +COLS(IMG('s5')+H('Alquiler de bicicletas',3)+P('Recorre la huerta murciana y llega pedaleando al centro de Murcia.'),
       IMG('s6')+H('Cesta de desayuno',3)+P('Pan, fruta, café y huevos frescos de nuestras gallinas. 10 € por persona.'),
       IMG('s7')+H('Decoraciones personalizadas',3)+P('Pedidas de matrimonio, cumpleaños, aniversarios y baby showers.'))
 +SEP()+H('Personaliza tu estancia',2,True)+P('Cuéntanos qué celebras y lo preparamos para que vivas una experiencia única.',True)
 +BTN([('Contáctanos','/contacto/'),('WhatsApp',WA)],True),
 'Servicios del glamping en Murcia: piscina, gimnasio, ping pong, alquiler de bicicletas, cesta de desayuno y decoraciones para pedidas y celebraciones.')
pages['contacto']=('Contacto',
 H('Contacto Glamping de Huerta La Arboleja – Murcia',1)
 +COLS(P('Ven a disfrutar de la huerta murciana, a solo 1 km de la ciudad. ¿Tienes dudas o quieres personalizar tu experiencia? Cuéntanos lo que imaginas y lo hacemos posible.')
       +UL([f'<strong>Teléfono y WhatsApp:</strong> {TEL}',f'<strong>Email:</strong> {MAIL}','<strong>Dirección:</strong> Camino de la Iglesia 65, 30009 Murcia','<strong>Instagram:</strong> <a href="https://www.instagram.com/glamping.murcia/">@glamping.murcia</a>'])
       +BTN([('Escríbenos por WhatsApp',WA),('Llamar','tel:+34699447293')])
       +'<!-- FORMULARIO -->',
       IMG('c1'))
 +H('Cómo llegar',2)
 +HTML('<iframe src="https://www.google.com/maps?q=Camino+de+la+Iglesia+65,+30009+Murcia&amp;output=embed" width="100%" height="400" style="border:0" loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="Mapa de Glamping de Huerta La Arboleja"></iframe>')
 +BTN([('Abrir en Google Maps','https://maps.app.goo.gl/3sf8VtE1LKsJYBfL6')]),
 'Contacta con Glamping de Huerta La Arboleja en Murcia: teléfono y WhatsApp +34 699 447 293. Camino de la Iglesia 65, a 1 km del centro.')
pages['gracias']=('Gracias',
 H('Gracias por contactar con nosotros',1,True)+P('Hemos recibido tu mensaje y te responderemos lo antes posible. Si es urgente, escríbenos por WhatsApp.',True)+BTN([('WhatsApp',WA),('Volver al inicio','/')],True),'')
pages['blog']=('Blog','', 'Blog de Glamping de Huerta La Arboleja: escapadas, planes y rincones de la huerta de Murcia.')
pages['aviso-legal']=('Aviso legal',
 H('Aviso legal',1)+H('Datos identificativos',2)
 +P('En cumplimiento de la Ley 34/2002, de servicios de la sociedad de la información y de comercio electrónico (LSSI-CE), se informa de que el titular de este sitio web es <strong>PEDRO JOSE MARTINI GONZALEZ</strong>, con N.I.F. 34821496W y domicilio en Camino de la Iglesia 65, 30009 Murcia (España).')
 +P(f'Contacto: {MAIL} · {TEL}')
 +H('Condiciones de uso',2)+P('El acceso a este sitio web es gratuito. Todo el contenido (textos, fotografías, logotipo y diseño) es propiedad intelectual de su titular o se usa con licencia. Cualquier utilización contraria a la normativa de propiedad intelectual será perseguida con arreglo a la legislación vigente.')
 +H('Legislación aplicable',2)+P('Las presentes condiciones se rigen por la legislación española.'),'Aviso legal de Glamping de Huerta La Arboleja.')
priv=['<strong>Responsable del tratamiento:</strong> PEDRO JOSE MARTINI GONZALEZ (datos completos en el <a href="/aviso-legal/">aviso legal</a>).',
 '<strong>Finalidad:</strong> atender tus consultas y solicitudes de reserva, y, solo si lo autorizas expresamente, enviarte comunicaciones comerciales.',
 '<strong>Legitimación:</strong> tu consentimiento al enviarnos el formulario o contactar con nosotros, y la ejecución de la reserva que solicites.',
 '<strong>Destinatarios:</strong> no se ceden datos a terceros salvo obligación legal. Los proveedores de alojamiento web y mantenimiento actúan como encargados del tratamiento.',
 '<strong>Conservación:</strong> mientras se mantenga la relación y no solicites su supresión, y después durante los plazos legales.',
 '<strong>Derechos:</strong> puedes ejercer los derechos de acceso, rectificación, supresión, limitación, oposición y portabilidad, y retirar tu consentimiento, escribiendo a glamping.murcia@gmail.com o al domicilio del aviso legal. También puedes reclamar ante la Agencia Española de Protección de Datos (www.aepd.es).']
pages['politica-de-privacidad']=('Política de privacidad',
 H('Política de privacidad',1)+P('Te informamos sobre el tratamiento de los datos personales que nos facilites a través de este sitio web, por teléfono, WhatsApp o email, conforme al Reglamento (UE) 2016/679 (RGPD) y la Ley Orgánica 3/2018 (LOPDGDD).')
 +UL(priv)+H('Cambios en esta política',2)+P('Podemos actualizar esta política para adaptarla a cambios legislativos. Te recomendamos revisarla periódicamente.'),
 'Política de privacidad de Glamping de Huerta La Arboleja: cómo tratamos tus datos personales y cómo ejercer tus derechos.')
pages['politica-de-cookies']=('Política de cookies',
 H('Política de cookies',1)+P('Este sitio web utiliza únicamente cookies técnicas, necesarias para su funcionamiento (por ejemplo, para recordar sesiones de administración o preferencias básicas). Estas cookies están exentas de consentimiento según el artículo 22.2 de la LSSI-CE.')
 +P('Algunos contenidos incrustados, como el mapa de Google Maps de la página de contacto, pueden instalar cookies de Google al cargarse. Puedes consultar su política en la web de Google.')
 +P('Si en el futuro incorporamos cookies analíticas o publicitarias, te pediremos el consentimiento previo mediante un aviso y actualizaremos esta política.')
 +H('Cómo desactivar las cookies',2)+P('Puedes bloquear o eliminar las cookies desde la configuración de tu navegador (Chrome, Firefox, Safari o Edge).'),
 'Política de cookies de Glamping de Huerta La Arboleja.')
pages['declaracion-de-accesibilidad']=('Declaración de accesibilidad',
 H('Declaración de accesibilidad',1)+P('En Glamping de Huerta La Arboleja queremos que todas las personas puedan consultar nuestra web. Hemos cuidado los textos alternativos de las imágenes, la estructura de encabezados y el contraste de los textos.')
 +P(f'Si encuentras alguna dificultad para acceder a algún contenido, escríbenos a {MAIL} o llámanos al {TEL} y te facilitaremos la información por otro medio.'),
 'Declaración de accesibilidad de Glamping de Huerta La Arboleja.')
for slug,(title,content,desc) in pages.items():
    json.dump({'title':title,'slug':slug,'content':content,'status':'publish','excerpt':desc},open(f'{out}/{slug}.json','w'),ensure_ascii=False)
print(len(pages))
