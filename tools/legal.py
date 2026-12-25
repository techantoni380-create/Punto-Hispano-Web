"""Textos legales de Punto Hispano (facilitados por la empresa).

La versión alemana está en legal_de.py: si cambias un texto aquí, cámbialo también allí.
En francés, italiano, portugués e inglés se publican en español: el generador de
traducciones no toca lo que está entre <!--i18n:off--> y <!--i18n:on-->.
"""

# Datos de la empresa: se usan en el pie, en contacto y en los textos legales.
COMPANY = {
    'holding': 'Punto Hispano Holding GmbH',
    'street': 'Thurgauerstrasse 117',
    'floor': '1.ª planta, oficina 181',
    'city': '8152 Opfikon, Zürich',
    'phone': '+41 79 770 03 42',
    'phone_href': '+41797700342',
    'email': 'info@puntohispano.ch',
    'web': 'www.puntohispano.ch',
    'entities': [
        ('Punto Hispano Holding GmbH', 'CHE-340.218.268'),
        ('Punto Hispano Gestoria GmbH', 'CHE-374.730.280'),
        ('Punto Hispano Immobilien GmbH', 'CHE-240.749.559'),
        ('Punto Hispano Seguros y Pensiones GmbH', 'CHE-241.821.751'),
    ],
}
C = COMPANY

# Redes sociales del pie y de contacto. Pon solo enlaces confirmados; una red vacía no se muestra.
SOCIAL = [
    ('Instagram', 'https://www.instagram.com/puntohispanoch/'),
    ('Facebook', 'https://www.facebook.com/p/Punto-Hispano-61553177270040/'),
    ('TikTok', 'https://www.tiktok.com/@puntohispano.ch'),
]

# Registro público de la FINMA. El número es de Santiago Castillo como persona, no de la GmbH.
INSURANCE = {
    'person': 'Santiago Castillo',
    'finma': 'F01468595',
    'register': 'https://www.finma.ch/en/supervision/versicherungsvermittler/registersuche/F01468595/',
    'entity': C['entities'][3],
}
I = INSURANCE

ADDRESS = f'{C["street"]}, {C["floor"]}<br>{C["city"]}, Suiza'
CONTACT = (f'<p><strong>Email:</strong> <a href="mailto:{C["email"]}">{C["email"]}</a><br>'
           f'<strong>Teléfono:</strong> <a href="tel:{C["phone_href"]}">{C["phone"]}</a><br>'
           f'<strong>Dirección:</strong> {C["street"]}, {C["floor"]}, {C["city"]}</p>')


def ul(items):
    return '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'


AVISO_LEGAL = f'''
<p class="legal-lead">Información legal sobre Punto Hispano y el uso de este sitio web.</p>
<h2>¿Qué es este aviso legal?</h2>
<p>Este aviso legal regula el uso del sitio web {C["web"]}, del que es titular {C["holding"]}, empresa registrada en Suiza. Al navegar por el sitio web, usted acepta las condiciones aquí establecidas. Le recomendamos leer detenidamente esta información.</p>

<h2>Datos de identificación</h2>
<p><strong>{C["holding"]}</strong> ({C["entities"][0][1]})<br>Gestoría y asesoría en Suiza<br>{ADDRESS}</p>
<p><strong>Email:</strong> <a href="mailto:{C["email"]}">{C["email"]}</a><br><strong>Teléfono:</strong> <a href="tel:{C["phone_href"]}">{C["phone"]}</a><br><strong>Horario de atención:</strong> lunes a viernes de 8:00 a 18:00. Recomendamos concertar cita previa.</p>
<p>Las sociedades del grupo y sus números de identificación (UID) figuran al pie de esta página.</p>

<h2 id="seguros">Intermediación de seguros</h2>
<p>Los servicios de seguros y previsión del grupo corresponden a <strong>{I["entity"][0]}</strong> ({I["entity"][1]}), con domicilio en la misma dirección.</p>
<p><strong>Intermediario registrado:</strong> {I["person"]}<br><strong>Número de registro FINMA:</strong> {I["finma"]}<br><strong>Categoría:</strong> intermediario de seguros no vinculado (<span lang="de">ungebundener Versicherungsvermittler</span>)<br><strong>Ramos registrados:</strong> seguro complementario de salud, vida, vehículos y no vida</p>
<p>Puede comprobar estos datos en el <a href="{I["register"]}" target="_blank" rel="noopener">registro público de la FINMA</a>, la Autoridad Federal de Supervisión de los Mercados Financieros.</p>

<h2>Condiciones de uso del sitio web</h2>
<h3>1. Aceptación de condiciones</h3>
<p>Al acceder y utilizar este sitio web, usted acepta estar sujeto a estas condiciones de uso. Si no está de acuerdo con alguna de ellas, le recomendamos que no utilice el sitio.</p>
<h3>2. Uso permitido</h3>
<p>Este sitio web está destinado exclusivamente a:</p>
{ul(['Obtener información sobre nuestros servicios', 'Solicitar consultas y presupuestos', 'Contactar con nuestro equipo profesional', 'Acceder a recursos y documentación'])}
<h3>3. Uso prohibido</h3>
<p>Está estrictamente prohibido:</p>
{ul(['Utilizar el sitio para actividades ilegales', 'Intentar acceder a áreas restringidas', 'Copiar o reproducir contenidos sin autorización', 'Enviar información falsa o engañosa', 'Interferir con el funcionamiento del sitio'])}

<h2>Propiedad intelectual e industrial</h2>
<p>Todos los elementos de este sitio web están protegidos por las leyes de propiedad intelectual e industrial de Suiza y las normativas internacionales aplicables: diseño y maquetación, logotipos y marcas, imágenes y fotografías, iconografía y gráficos, código de programación, bases de datos, arquitectura web y funcionalidades.</p>
<p>Queda expresamente prohibida la reproducción, distribución, comunicación pública, transformación o cualquier otra forma de explotación, total o parcial, de los contenidos de este sitio sin autorización expresa y por escrito de Punto Hispano.</p>

<h2>Responsabilidades y limitaciones</h2>
<p>Punto Hispano se compromete a mantener este sitio web operativo y actualizado. Sin embargo, no puede garantizar la disponibilidad continua del sitio, la ausencia total de errores técnicos, la compatibilidad con todos los navegadores ni la protección absoluta contra ataques informáticos.</p>
<p>Como usuario, usted es responsable de proporcionar información veraz y actualizada, mantener la confidencialidad de sus credenciales, utilizar el sitio de forma responsable y legal y respetar los derechos de propiedad intelectual.</p>

<h2>Legislación aplicable y jurisdicción</h2>
<p>Este aviso legal se rige por la legislación federal suiza y la del cantón de Zúrich. Para cualquier controversia relacionada con el uso de este sitio web, las partes se someten expresamente a la jurisdicción de los tribunales de Zúrich, Suiza.</p>

<h2>Preguntas frecuentes</h2>
<div class="faq">
<details><summary>¿Cuáles son mis derechos como usuario del sitio web?</summary><p>Tiene derecho a acceder a información veraz sobre nuestros servicios, a la protección de sus datos personales según la legislación suiza, a solicitar la corrección o eliminación de su información personal y a recibir una atención profesional de calidad.</p></details>
<details><summary>¿Qué servicios ofrece Punto Hispano en Suiza?</summary><p>Servicios administrativos y de asesoría: gestoría fiscal, asesoría legal, trámites de migración y extranjería, seguros y pensiones, formación en idiomas (alemán e inglés) y soluciones digitales para empresas y particulares.</p></details>
<details><summary>¿Qué documentos necesito para los servicios de gestoría?</summary><p>Generalmente, un documento de identidad válido, los permisos de residencia o trabajo en Suiza, documentos fiscales anteriores y la documentación específica de cada trámite.</p></details>
<details><summary>¿Qué ventajas tiene trabajar con una gestoría especializada en Suiza?</summary><p>Conocimiento de la legislación suiza, experiencia con los trámites de cada cantón, comunicación en español y acompañamiento integral en procesos complejos.</p></details>
</div>

<p>Consulte también la <a href="privacidad.html">política de privacidad y protección de datos</a> y la <a href="cookies.html">política de cookies</a>.</p>
<p class="legal-date">Última actualización: 22 de diciembre de 2026</p>
'''

PRIVACIDAD = f'''
<p class="legal-lead">Tu privacidad es fundamental. Aquí te explicamos qué datos recopilamos, cómo los usamos y protegemos, y cuáles son tus derechos según la Ley Federal de Protección de Datos de Suiza (nLPD) y el Reglamento General de Protección de Datos europeo (RGPD).</p>
<p>Esta política se aplica cuando visitas nuestro sitio web, utilizas nuestros servicios o te comunicas con nosotros. Al utilizar nuestros servicios, aceptas las prácticas aquí descritas.</p>

<h2>¿Quién es responsable de tus datos?</h2>
<p><strong>{C["holding"]}</strong><br>{ADDRESS}<br>Email: <a href="mailto:{C["email"]}">{C["email"]}</a> · Teléfono: <a href="tel:{C["phone_href"]}">{C["phone"]}</a></p>

<h2>¿Qué información recopilamos?</h2>
<p>Solo recopilamos la información necesaria para prestarte nuestros servicios. El tipo de datos depende del servicio que solicites.</p>
<h3>Información que tú nos proporcionas</h3>
{ul(['<strong>Identificación:</strong> nombre y apellidos, documento de identidad (DNI, NIE, pasaporte), fecha de nacimiento y nacionalidad.',
     '<strong>Contacto:</strong> email, teléfono, dirección postal y, si procede, un contacto de emergencia.',
     '<strong>Datos profesionales y financieros:</strong> situación laboral, empresa y cargo, ingresos, información fiscal y la documentación necesaria para cada servicio.',
     '<strong>Datos especiales (solo con tu consentimiento expreso):</strong> estado civil, datos de salud (para seguros médicos) e información bancaria. Puedes retirar este consentimiento en cualquier momento.'])}
<h3>Información que se recopila al usar esta web</h3>
<p>Los formularios de esta web envían los datos que escribes al correo del área que eliges. Para ello usamos el servicio externo FormSubmit (formsubmit.co, de Devro LABS), que recibe el contenido del formulario y nos lo reenvía por correo. FormSubmit no publica en qué país trata los datos, así que pueden tratarse fuera de Suiza y del Espacio Económico Europeo. Si prefieres que tus datos no pasen por este servicio, escríbenos directamente por correo o llámanos. La web no utiliza herramientas de analítica ni publicidad. Encontrarás el detalle en la <a href="cookies.html">política de cookies</a>.</p>

<h2>¿Cómo utilizamos tu información?</h2>
{ul(['<strong>Servicios:</strong> prestar y mantener nuestros servicios, procesar pagos y cumplir obligaciones contractuales.',
     '<strong>Comunicación:</strong> responder a consultas y solicitudes, enviarte documentos e información importante sobre tus servicios.',
     '<strong>Mejora:</strong> mejorar nuestros servicios y la atención que ofrecemos.',
     '<strong>Seguridad y obligaciones legales:</strong> prevenir fraudes, cumplir la ley, proteger derechos y resolver disputas.'])}

<h2>Base legal del tratamiento</h2>
{ul(['<strong>Ejecución de un contrato:</strong> cuando es necesario para cumplir nuestras obligaciones contigo.',
     '<strong>Consentimiento:</strong> cuando nos lo has dado de forma explícita para un fin concreto.',
     '<strong>Interés legítimo:</strong> cuando es necesario para nuestros intereses legítimos y no prevalecen tus derechos.',
     '<strong>Obligación legal:</strong> cuando lo exige la normativa aplicable.'])}

<h2>¿Con quién compartimos tu información?</h2>
<p><strong>No vendemos tu información personal a terceros.</strong> Solo la compartimos con:</p>
{ul(['<strong>Proveedores de servicios</strong> que trabajan en nuestro nombre (pagos, alojamiento web, soporte), bajo acuerdos de confidencialidad.',
     '<strong>Socios</strong> con los que colaboramos para prestar un servicio concreto, siempre con tu consentimiento previo.',
     '<strong>Autoridades competentes</strong>, cuando lo exija la ley o una resolución judicial o administrativa.',
     '<strong>En operaciones societarias</strong> (fusión, adquisición o venta de activos), protegiendo siempre tus derechos.'])}

<h2>Transferencias internacionales</h2>
<p>Si es necesario transferir datos fuera de Suiza o del Espacio Económico Europeo, solo lo hacemos a países con un nivel de protección adecuado (como España) o con garantías apropiadas, como las cláusulas contractuales tipo aprobadas por la Comisión Europea.</p>
<p>La excepción es el formulario de esta web: como FormSubmit no indica el país de tratamiento, no podemos confirmarte que se cumplan esas condiciones. Por eso te pedimos que no incluyas en él documentos ni datos sensibles.</p>

<h2>¿Cómo protegemos tu información?</h2>
<p>Aplicamos medidas técnicas y organizativas: cifrado de los datos almacenados, comunicaciones seguras SSL/TLS, copias de seguridad cifradas, acceso restringido al personal autorizado, formación periódica del equipo y políticas internas de seguridad. Aunque aplicamos las mejores medidas disponibles, ningún sistema es completamente invulnerable.</p>

<h2>¿Cuánto tiempo conservamos tus datos?</h2>
{ul(['Documentos contractuales: durante la vigencia del contrato y 6 años más.',
     'Documentos fiscales: 10 años (obligación legal suiza).',
     'Comunicaciones: 3 años desde la última interacción.',
     'Marketing: hasta que retires tu consentimiento.',
     'Datos de navegación: máximo 2 años.'])}

<h2>¿Cuáles son tus derechos?</h2>
{ul(['<strong>Acceso:</strong> saber qué datos tenemos, cómo los usamos y con quién los compartimos.',
     '<strong>Rectificación:</strong> corregir datos inexactos o incompletos.',
     '<strong>Supresión:</strong> pedir que eliminemos tus datos cuando ya no sean necesarios, respetando las obligaciones legales.',
     '<strong>Portabilidad:</strong> recibir tus datos en formato digital para transferirlos.',
     '<strong>Oposición:</strong> oponerte al tratamiento en determinadas circunstancias.',
     '<strong>Retirada del consentimiento:</strong> en cualquier momento.'])}
<p>Para ejercerlos, escríbenos a <a href="mailto:{C["email"]}">{C["email"]}</a> adjuntando una copia de tu documento de identidad, llámanos al <a href="tel:{C["phone_href"]}">{C["phone"]}</a> en horario de oficina o visítanos con cita previa. Respondemos en un máximo de 30 días; si el caso es complejo, puede ampliarse a 60 días y te avisaremos.</p>
<p>Si consideras que no cumplimos la normativa, puedes presentar una reclamación ante el Encargado Federal de Protección de Datos y Transparencia de Suiza (FDPIC) o ante la autoridad de tu país de residencia.</p>

<h2>Cambios en esta política</h2>
<p>Podemos actualizar esta política para reflejar cambios en nuestras prácticas o en la normativa. Publicaremos la nueva versión en esta página con su fecha de actualización.</p>
<p class="legal-date">Última actualización: 22 de diciembre de 2026</p>
'''

COOKIES = f'''
<p class="legal-lead">Qué son las cookies y qué datos guarda esta web en tu navegador.</p>
<h2>¿Qué son las cookies?</h2>
<p>Las cookies son pequeños archivos de texto que un sitio web guarda en tu dispositivo. Existe una tecnología parecida, el almacenamiento local del navegador, que permite recordar datos entre páginas.</p>

<h2>¿Qué utiliza esta web?</h2>
<p>Actualmente, esta web <strong>no utiliza cookies de analítica, publicidad ni de terceros</strong>. Tampoco guarda datos en el almacenamiento local de tu navegador.</p>
<p>Si en el futuro incorporamos herramientas de analítica o marketing, actualizaremos esta política y te pediremos el consentimiento antes de activarlas.</p>
<p>Al abrir enlaces externos (por ejemplo WhatsApp o la web del taller), esos servicios pueden usar sus propias cookies según sus políticas.</p>

<h2>¿Cómo controlar las cookies?</h2>
<p>Puedes bloquear o eliminar las cookies y los datos de los sitios desde tu navegador:</p>
{ul(['<strong>Google Chrome:</strong> Configuración → Privacidad y seguridad → Cookies y otros datos de sitios',
     '<strong>Mozilla Firefox:</strong> Ajustes → Privacidad y seguridad → Cookies y datos del sitio',
     '<strong>Microsoft Edge:</strong> Configuración → Privacidad, búsqueda y servicios → Cookies',
     '<strong>Safari:</strong> Ajustes → Privacidad → Gestionar datos de sitios web'])}

<h2>Cambios en esta política</h2>
<p>Podemos actualizar esta política para reflejar cambios en la web o en la normativa. Cualquier cambio importante se publicará en esta página.</p>
<p>Si tienes dudas, escríbenos a <a href="mailto:{C["email"]}">{C["email"]}</a>.</p>
'''

PAGES = [
    ('aviso-legal', 'Impressum / Aviso legal', AVISO_LEGAL),
    ('privacidad', 'Privacidad y protección de datos', PRIVACIDAD),
    ('cookies', 'Política de cookies', COOKIES),
]
