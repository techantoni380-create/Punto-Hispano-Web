"""Preguntas frecuentes (preguntas-frecuentes.html y resumen del Inicio).

Comprobadas en diciembre de 2026 con las fuentes oficiales de cada bloque. Revísalas cada año:
los importes, los plazos y la fecha de la declaración cambian. Si cambias un texto, cambia también
su clave en tools/i18n/*.json.
"""
REVISED = 'Información general, revisada en diciembre de 2026. Tu caso puede ser distinto: la decisión final es siempre de la administración o de la aseguradora.'
QUELLENSTEUER_Q = '¿Tengo que hacer la declaración si tributo en la fuente?'
QUELLENSTEUER_A = 'En el cantón de Zúrich es obligatoria si tu sueldo bruto llega a 120.000 CHF al año, si tienes otros ingresos de 3.000 CHF o más, o un patrimonio de 80.000 CHF o más (160.000 CHF si es un matrimonio). Si no, puedes pedirla hasta el 31 de marzo del año siguiente. Ese plazo no se amplía y, una vez pedida, no se puede retirar: tendrás que declarar cada año. Te ayudamos a calcular si te conviene.'
GROUPS = [
 {'id': 'permisos', 'title': 'Permisos y llegada', 'link': ('Ayuda con tu llegada a Suiza', 'gestoria-llegada.html'),
  'sources': [('SEM', 'https://www.sem.admin.ch/en/faq-free-movement-of-persons'), ('Kanton Zürich', 'https://www.zh.ch/de/migration-integration/aufenthalt/aufenthalt-fuer-euefta-staatsangehoerige.html')],
  'items': [
   ('¿Qué tengo que hacer al llegar a Suiza para trabajar?', 'Si tienes la nacionalidad de un país de la UE o la AELC y vas a trabajar más de tres meses, regístrate en tu municipio en los 14 días siguientes a tu llegada y antes de empezar a trabajar. Allí solicitas también el permiso de residencia.'),
   ('¿Qué documentos me piden para el permiso?', 'Si eres de la UE o la AELC, un pasaporte o documento de identidad válido y una confirmación por escrito de tu empleo, como el contrato con su duración y las horas semanales. El municipio puede pedirte algo más, así que conviene preguntar antes de ir.'),
   ('¿Qué diferencia hay entre el permiso L y el B?', 'Para ciudadanos de la UE y la AELC, el L es para contratos de más de tres meses y menos de un año, y vale lo que dure el contrato. El B es para contratos de un año o más, o indefinidos: dura cinco años y se puede renovar.'),
   ('¿Y si no tengo pasaporte de la UE o la AELC?', 'Las condiciones son más estrictas: el permiso para trabajar se limita, en general, a personal especializado y cualificado. Cuéntanos tu caso antes de viajar y te orientamos sobre los pasos.'),
  ]},
 {'id': 'impuestos', 'title': 'Impuestos', 'link': ('Ayuda con tu declaración', 'gestoria-impuestos.html'),
  'sources': [('Kanton Zürich: Quellensteuer', 'https://www.zh.ch/de/steuern-finanzen/steuern/quellensteuer/Quellensteuerpflichtige-Personen.html'), ('Kanton Zürich: Steuererklärung', 'https://www.zh.ch/de/steuern-finanzen/steuern/treuhaender/steuerbuch/steuerbuch-definition/zstb-133-1.html')],
  'items': [
   ('¿Qué es el impuesto en la fuente (Quellensteuer)?', 'Es el impuesto que tu empresa descuenta directamente de tu sueldo. En el cantón de Zúrich se aplica, en general, si trabajas para una empresa suiza y ni tú ni tu cónyuge tenéis el permiso C o la nacionalidad suiza.'),
   (QUELLENSTEUER_Q, QUELLENSTEUER_A),
   ('¿Hasta cuándo puedo presentar la declaración?', 'En el cantón de Zúrich, la declaración de 2026 se presenta, en general, hasta el 31 de marzo de 2027. Si necesitas más tiempo, pide la prórroga antes de esa fecha: después ya no se acepta.'),
  ]},
 {'id': 'seguro-medico', 'title': 'Seguro médico', 'link': ('Ayuda con tu seguro de salud', 'seguros-salud.html'),
  'sources': [('BAG', 'https://www.bag.admin.ch/en/health-insurance-requirement-to-obtain-insurance-for-persons-resident-in-switzerland'), ('Priminfo', 'https://www.priminfo.admin.ch/de/faq')],
  'items': [
   ('¿Cuánto tiempo tengo para contratar el seguro médico?', 'Tres meses desde que fijas tu residencia en Suiza. Si lo contratas en ese plazo, te cubre desde el primer día, y las primas también se pagan desde entonces.'),
   ('¿Qué pasa si se me pasa el plazo?', 'El seguro solo te cubre desde el día en que te apuntas y puedes pagar un recargo si el retraso no está justificado. Además, el cantón puede elegir la aseguradora por ti.'),
   ('¿Mis hijos necesitan su propio seguro?', 'Sí. En Suiza no hay póliza familiar: cada persona, adulta o menor, necesita su propio seguro básico. Para un recién nacido también tienes tres meses.'),
   ('¿Cuándo puedo cambiar de aseguradora?', 'Para cambiar el seguro básico el 1 de enero, tu cancelación debe llegar a la aseguradora, como muy tarde, el último día laborable de noviembre. Cuenta el día en que llega, no el del matasellos. Ninguna aseguradora puede rechazarte en el seguro básico.'),
  ]},
 {'id': 'cita', 'title': 'Tu cita con nosotros', 'link': ('Pedir cita', 'contacto.html#consulta'), 'sources': [],
  'items': [
   ('¿Qué tengo que llevar a la cita?', 'Tu pasaporte o documento de identidad, tu permiso si ya lo tienes y las cartas o formularios que hayas recibido. Para impuestos, trae también el certificado de salario (Lohnausweis); para seguros, tu póliza actual; y para permisos, tu contrato de trabajo. Si te falta algo, ven igualmente.'),
   ('¿Necesito cita previa?', 'Te la recomendamos, para poder dedicarte el tiempo que necesitas. Atendemos de lunes a viernes, de 8:00 a 18:00, en Opfikon.'),
   ('¿Cuánto cuesta?', 'Depende del trámite. Te damos el precio antes de empezar, sin compromiso.'),
  ]},
]
# Preguntas que se ven en el Inicio (bloque, posición).
HOME = [('permisos', 0), ('impuestos', 1), ('seguro-medico', 0), ('cita', 0)]
