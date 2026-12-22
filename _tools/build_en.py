#!/usr/bin/env python3
"""Genera en/index.html (inglés) a partir de index.html (español).

Uso:  python3 _tools/build_en.py
Edite siempre la versión en español y vuelva a correr este script.
Si un texto en español cambia y ya no se encuentra, el script falla y dice cuál.
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "index.html"
DST = ROOT / "en" / "index.html"

# (español, inglés). Se aplican en orden; los más largos/específicos primero.
T = [
    # ---------- head / SEO ----------
    ('<html lang="es">', '<html lang="en">'),
    ('<title>Grupo Barrgutsa | Constructora en Aguascalientes · Obra pública, industrial y privada</title>',
     '<title>Grupo Barrgutsa | Construction Company in Aguascalientes, Mexico · Industrial, Public &amp; Private Works</title>'),
    ('content="Constructora con más de 40 años de experiencia en Aguascalientes, Guanajuato y Jalisco: naves industriales, urbanización, infraestructura hidráulica y vial, edificación pública y privada. Solicite una cotización."',
     'content="General contractor with 40+ years of experience in Aguascalientes, Guanajuato and Jalisco (Bajío, Mexico): industrial buildings, industrial park site development, water and road infrastructure, public and private buildings. Request a quote."'),
    ('content="constructora Aguascalientes, naves industriales Aguascalientes, construcción industrial Bajío, urbanización de parques industriales, obra civil, infraestructura hidráulica, pavimentación, edificación, constructora León, constructora Guadalajara"',
     'content="construction company Mexico, general contractor Aguascalientes, industrial building construction Bajio, warehouse construction Mexico, industrial park site work, civil works contractor Mexico, nearshoring construction, Guanajuato contractor, Jalisco contractor"'),
    ('<link rel="canonical" href="https://grupobarrgutsa.github.io/">', '<link rel="canonical" href="https://grupobarrgutsa.github.io/en/">'),
    ('<meta property="og:locale" content="es_MX">\n<meta property="og:locale:alternate" content="en_US">',
     '<meta property="og:locale" content="en_US">\n<meta property="og:locale:alternate" content="es_MX">'),
    ('content="Grupo Barrgutsa · Constructora en Aguascalientes"', 'content="Grupo Barrgutsa · General Contractor in Aguascalientes, Mexico"'),
    ('content="Más de 40 años y 350+ obras: naves industriales, urbanización, infraestructura y edificación en Aguascalientes, Guanajuato y Jalisco."',
     'content="40+ years and 350+ completed projects: industrial buildings, site development, infrastructure and buildings in Aguascalientes, Guanajuato and Jalisco."'),
    ('<meta property="og:url" content="https://grupobarrgutsa.github.io/">', '<meta property="og:url" content="https://grupobarrgutsa.github.io/en/">'),
    ('"description":"Constructora con más de 40 años de experiencia en obra pública, industrial y privada: naves industriales, urbanización, infraestructura hidráulica y vial, y edificación."',
     '"description":"General contractor with 40+ years of experience in public, industrial and private works: industrial buildings, site development, water and road infrastructure, and buildings."'),
    ('"knowsAbout":["Naves industriales","Urbanización de fraccionamientos industriales","Infraestructura hidráulica","Plantas de tratamiento","Puentes y distribuidores viales","Pavimentación","Edificación pública","Edificación educativa y de salud"]',
     '"knowsAbout":["Industrial buildings","Industrial park site development","Water infrastructure","Wastewater treatment plants","Bridges and interchanges","Paving","Public buildings","Educational and healthcare buildings"]'),
    ('"areaServed":["Aguascalientes","Guanajuato","Jalisco","Bajío, México"]', '"areaServed":["Aguascalientes","Guanajuato","Jalisco","Bajío, Mexico"]'),

    # ---------- nav / lang ----------
    ('<a class="lang mono" href="en/" hreflang="en" lang="en" title="English version">EN</a>',
     '<a class="lang mono" href="../" hreflang="es" lang="es" title="Versión en español">ES</a>'),
    ('aria-label="Logotipo GCEB"', 'aria-label="GCEB logo"'),
    ('<li><a href="#nosotros">Nosotros</a></li>', '<li><a href="#nosotros">About</a></li>'),
    ('<li><a href="#empresas">Empresas</a></li>', '<li><a href="#empresas">Companies</a></li>'),
    ('<li><a href="#obras">Obras</a></li>', '<li><a href="#obras">Projects</a></li>'),
    ('<li><a href="#galeria">Galería</a></li>', '<li><a href="#galeria">Gallery</a></li>'),
    ('<li><a href="#trayectoria">Trayectoria</a></li>', '<li><a href="#trayectoria">History</a></li>'),
    ('<a class="btn" href="#cotizar">Cotizar</a>', '<a class="btn" href="#cotizar">Get a quote</a>'),

    # ---------- hero ----------
    ('data-cap="Centro de Convenciones de Aguascalientes · 2008–2009"', 'data-cap="Aguascalientes Convention Center · 2008–2009"'),
    ('data-cap="Calle Zaragoza · Centro Histórico de Aguascalientes · 2008"', 'data-cap="Zaragoza Street · Aguascalientes Historic Center · 2008"'),
    ('data-cap="Auditorio Polivalente · Campus Sur UAA · 2013"', 'data-cap="Multipurpose Auditorium · UAA South Campus · 2013"'),
    ('data-cap="Distribuidor vial Av. Siglo XXI – Salida a Zacatecas · 2018"', 'data-cap="Av. Siglo XXI – Zacatecas Highway interchange · 2018"'),
    ('data-cap="Centro CRECER · San José de Gracia · 2018"', 'data-cap="CRECER Center · San José de Gracia · 2018"'),
    ('data-cap="Hospital General 60 camas · Pabellón de Arteaga · 2013"', 'data-cap="60-bed General Hospital · Pabellón de Arteaga · 2013"'),
    ('data-cap="Cristo Roto · Presa Plutarco Elías Calles, San José de Gracia · 2006"', 'data-cap="Cristo Roto monument · Plutarco Elías Calles Dam, San José de Gracia · 2006"'),
    ('aria-label="Fotografías de portada"', 'aria-label="Cover photos"'),
    ('21°52′N · 102°17′O', '21°52′N · 102°17′W'),
    ('<div class="tag mono">Cuando construir se convierte en un arte</div>', '<div class="tag mono">When building becomes an art</div>'),
    ('<h1>Obras que <em>trascienden.</em></h1>', '<h1>Works that <em>endure.</em></h1>'),
    ('<p class="lead">Grupo Constructor Empresarial Barrgutsa: más de 40 años de experiencia en obra pública, industrial y privada, con un sello de calidad, funcionalidad y eficiencia en Aguascalientes, Guanajuato y Jalisco.</p>',
     '<p class="lead">Grupo Constructor Empresarial Barrgutsa: a Mexican general contractor with more than 40 years of experience in public, industrial and private construction, known for quality, functionality and efficiency across Aguascalientes, Guanajuato and Jalisco.</p>'),
    ('<a class="btn" href="#obras">Ver obras</a>', '<a class="btn" href="#obras">View projects</a>'),
    ('<a class="btn ghost" href="#cotizar">Solicitar cotización</a>', '<a class="btn ghost" href="#cotizar">Request a quote</a>'),
    ('<div class="cap mono">Centro de Convenciones de Aguascalientes · 2008–2009</div>', '<div class="cap mono">Aguascalientes Convention Center · 2008–2009</div>'),

    # ---------- stats ----------
    ('<span>años de experiencia</span>', '<span>years of experience</span>'),
    ('<span>obras ejecutadas y entregadas</span>', '<span>projects built and delivered</span>'),
    ('<span>dependencias y clientes institucionales</span>', '<span>government agencies and institutional clients</span>'),
    ('<span>estados: Aguascalientes, Guanajuato y Jalisco</span>', '<span>states: Aguascalientes, Guanajuato and Jalisco</span>'),

    # ---------- about ----------
    ('<span class="mono">Quiénes somos</span>\n        <h2>Un grupo de empresas dedicadas a construir</h2>',
     '<span class="mono">About us</span>\n        <h2>A group of companies devoted to building</h2>'),
    ('<p class="big">Nuestro grupo representa la firma de varias empresas dedicadas principalmente al giro de la construcción, con nuestro campo de acción principal en la <strong>obra pública</strong> y un amplio repertorio y variedad de obras.</p>',
     '<p class="big">Our group brings together several companies dedicated mainly to construction, with <strong>public works</strong> as our core field and a broad, varied portfolio of projects.</p>'),
    ('<p>Grupo Constructor Empresarial Barrgutsa se consolida en el ámbito de la construcción tras una trayectoria de más de 40 años, avalada por sus obras en Aguascalientes, Guanajuato y Jalisco, imprimiendo en cada una un sello característico de <strong>calidad, funcionalidad y eficiencia</strong>.</p>',
     '<p>Grupo Constructor Empresarial Barrgutsa is backed by more than 40 years of work in Aguascalientes, Guanajuato and Jalisco, leaving on every project its signature of <strong>quality, functionality and efficiency</strong>.</p>'),
    ('<p>Nuestra amplia gama de obras nos ha permitido colocarnos en el mercado como un grupo versátil, capaz de ejecutar cualquier tipo de obra.</p>',
     '<p>This wide range of work has positioned us as a versatile contractor, able to deliver virtually any type of project.</p>'),
    ('alt="Centro de Convenciones de Aguascalientes" loading="lazy"><figcaption class="mono">Centro de Convenciones · Aguascalientes</figcaption>',
     'alt="Aguascalientes Convention Center" loading="lazy"><figcaption class="mono">Convention Center · Aguascalientes</figcaption>'),
    ('<h3>Infraestructura para servicios</h3>', '<h3>Infrastructure</h3>'),
    ('<ul><li>Infraestructura hidráulica: agua potable, redes sanitarias, colectores pluviales y plantas de tratamiento</li><li>Infraestructura vial y carretera: puentes y pasos a desnivel</li><li>Urbanización de fraccionamientos industriales e inmobiliarios</li></ul>',
     '<ul><li>Water infrastructure: potable water, sewer networks, storm drains and treatment plants</li><li>Roads and highways: bridges and grade-separated interchanges</li><li>Site development for industrial parks and residential subdivisions</li></ul>'),
    ('<h3>Edificios públicos</h3>', '<h3>Public buildings</h3>'),
    ('<ul><li>Auditorios y centros de convenciones</li><li>Aulas y edificios para la docencia</li><li>Hospitales</li><li>Velarias</li><li>Rehabilitación de construcciones y vialidades en centros históricos</li></ul>',
     '<ul><li>Auditoriums and convention centers</li><li>Classrooms and academic buildings</li><li>Hospitals</li><li>Tensile fabric structures</li><li>Restoration of buildings and streets in historic centers</li></ul>'),
    ('<h3>Obra privada</h3>', '<h3>Private works</h3>'),
    ('<ul><li>Naves industriales</li><li>Equipamiento en ranchos: caballerizas, ruedos, picaderos</li><li>Vivienda residencial</li><li>Oficinas corporativas y locales comerciales</li></ul>',
     '<ul><li>Industrial buildings and warehouses</li><li>Ranch facilities: stables, arenas, riding rings</li><li>Residential housing</li><li>Corporate offices and retail spaces</li></ul>'),

    # ---------- philosophy ----------
    ('<span class="mono">Filosofía</span>\n        <h2>Lo que nos guía en cada obra</h2>', '<span class="mono">Philosophy</span>\n        <h2>What guides every project</h2>'),
    ('<span class="mono">Objetivo</span><p>Lograr que cada obra cumpla con los estándares más altos de calidad, seguridad, funcionalidad y eficiencia, cumpliendo con las expectativas y necesidades de nuestros clientes.</p>',
     '<span class="mono">Objective</span><p>To make every project meet the highest standards of quality, safety, functionality and efficiency, fulfilling our clients’ expectations and needs.</p>'),
    ('<span class="mono">Misión</span><p>Seguir consolidándonos como un grupo líder en la construcción en todo tipo de obras públicas o privadas, comprometiéndonos con la sociedad y cumpliendo con los estándares más altos de calidad, entregando obras dignas y funcionales.</p>',
     '<span class="mono">Mission</span><p>To keep growing as a leading construction group in all types of public and private works, committed to society and to the highest quality standards, delivering dignified and functional projects.</p>'),
    ('<span class="mono">Visión</span><p>Construir, proyectar y diseñar obras con la más alta calidad: funcionales, eficientes y seguras.</p>',
     '<span class="mono">Vision</span><p>To build, plan and design projects of the highest quality: functional, efficient and safe.</p>'),
    ('<b>Honestidad</b>', '<b>Honesty</b>'),
    ('<b>Compromiso</b>', '<b>Commitment</b>'),
    ('<b>Responsabilidad</b>', '<b>Responsibility</b>'),
    ('<b>Servicio</b>', '<b>Service</b>'),

    # ---------- companies ----------
    ('<span class="mono">Nuestras empresas</span>\n        <h2>Una sola firma, dos empresas ejecutoras</h2>\n        <p>Cada obra se ejecuta a través de la empresa del grupo que mejor responde a su tipo, ubicación y dependencia contratante.</p>',
     '<span class="mono">Our companies</span>\n        <h2>One group, two operating companies</h2>\n        <p>Each project is carried out by the group company best suited to its type, location and contracting client.</p>'),
    ('<span class="mono">Grupo · Firma corporativa</span>', '<span class="mono">Group · Holding firm</span>'),
    ('<p>Integra a las empresas del grupo y respalda su experiencia, capacidad técnica y trayectoria.</p>',
     '<p>Brings together the group’s companies and backs their experience, technical capacity and track record.</p>'),
    ('<p>Edificación pública, educativa y de salud: Centro de Convenciones, Auditorio Polivalente UAA, Hospital General de Pabellón.</p>',
     '<p>Public, educational and healthcare buildings: Convention Center, UAA Multipurpose Auditorium, Pabellón General Hospital.</p>'),
    ('aria-label="OCEISA, Obras Civiles Especializadas en Infraestructuras"', 'aria-label="OCEISA, Specialized Civil Infrastructure Works"'),
    ('<span class="mono">Obras Civiles Especializadas en Infraestructuras · León</span>', '<span class="mono">Specialized Civil Infrastructure Works · León</span>'),
    ('<p>Infraestructura hidráulica y vial: planta de tratamiento Parque Hidalgo (SAPAL), Av. Héroe Inmortal, puente sobre Arroyo La Hacienda.</p>',
     '<p>Water and road infrastructure: Parque Hidalgo treatment plant (SAPAL), Héroe Inmortal Avenue, La Hacienda creek bridge.</p>'),

    # ---------- projects section ----------
    ('<span class="mono">Portafolio</span>\n        <h2>Obras destacadas</h2>\n        <p>Selección del currículum empresarial, con dependencia contratante y número de contrato. Haga clic en cualquier obra para ampliar la fotografía.</p>',
     '<span class="mono">Portfolio</span>\n        <h2>Featured projects</h2>\n        <p>A selection from our company record, with contracting agency and contract number. Click any project to enlarge the photo.</p>'),
    ('<span>Edificación educativa</span><span>Auditorios</span><span>Salud</span><span>Edificios de gobierno</span><span>Puentes</span><span>Distribuidores viales</span><span>Pavimento hidráulico</span><span>Pavimento asfáltico</span><span>Empedrados</span><span>Agua potable</span><span>Alcantarillado</span><span>Colectores</span><span>Tanques de almacenamiento</span><span>Plantas de tratamiento</span><span>Muros de contención</span><span>Velarias</span><span>Centro histórico</span><span>Residencial</span><span>Obra privada</span>',
     '<span>Educational buildings</span><span>Auditoriums</span><span>Healthcare</span><span>Government buildings</span><span>Bridges</span><span>Interchanges</span><span>Concrete paving</span><span>Asphalt paving</span><span>Cobblestone paving</span><span>Potable water</span><span>Sewers</span><span>Trunk sewers</span><span>Storage tanks</span><span>Treatment plants</span><span>Retaining walls</span><span>Tensile structures</span><span>Historic centers</span><span>Residential</span><span>Private works</span>'),

    # ---------- gallery section ----------
    ('<span class="mono">Reporte fotográfico</span>\n        <h2>Del armado de acero a la entrega</h2>\n        <p>Fotografías de proceso y de obra terminada.</p>',
     '<span class="mono">Photo report</span>\n        <h2>From rebar to handover</h2>\n        <p>Photos of work in progress and finished projects.</p>'),

    # ---------- timeline ----------
    ('<span class="mono">Trayectoria</span>\n        <h2>Cuatro etapas, una misma forma de construir</h2>', '<span class="mono">History</span>\n        <h2>Four stages, one way of building</h2>'),
    ('<div class="who">Obras más relevantes · Aguascalientes</div>', '<div class="who">Key projects · Aguascalientes</div>'),
    ('<ul><li>Pavimentos, guarniciones y banquetas para el Municipio de Aguascalientes</li><li>Redes de agua potable, alcantarillado y colectores (CCAPAMA)</li><li>Urbanización y muros de contención (IVEA)</li><li>Cristo Roto, Presa Plutarco Elías Calles</li></ul>',
     '<ul><li>Paving, curbs and sidewalks for the Municipality of Aguascalientes</li><li>Potable water, sewer and trunk-sewer networks (CCAPAMA)</li><li>Site development and retaining walls (IVEA)</li><li>Cristo Roto monument, Plutarco Elías Calles Dam</li></ul>'),
    ('<ul><li>Centro de Convenciones de Aguascalientes</li><li>Calle Zaragoza, Centro Histórico</li><li>Auditorio Polivalente y aulas, Campus Sur UAA</li><li>Hospital General 60 camas, Pabellón de Arteaga</li></ul>',
     '<ul><li>Aguascalientes Convention Center</li><li>Zaragoza Street, Historic Center</li><li>Multipurpose Auditorium and classrooms, UAA South Campus</li><li>60-bed General Hospital, Pabellón de Arteaga</li></ul>'),
    ('<div class="who">CBG Construcciones y OCEISA</div>', '<div class="who">CBG Construcciones and OCEISA</div>'),
    ('<ul><li>Planta de tratamiento Parque Hidalgo (SAPAL, León)</li><li>Distribuidor vial Av. Siglo XXI – Carr. 45 Norte</li><li>Universidad Tecnológica Metropolitana</li><li>Terminal Sur del Sistema Integrado de Transporte</li></ul>',
     '<ul><li>Parque Hidalgo treatment plant (SAPAL, León)</li><li>Av. Siglo XXI – Highway 45 North interchange</li><li>Metropolitan Technological University</li><li>South Terminal of the Integrated Transit System</li></ul>'),
    ('<div class="who">Etapa actual · Jalisco y Aguascalientes</div>', '<div class="who">Current stage · Jalisco and Aguascalientes</div>'),
    ('<ul><li>Tanque elevado de 50 m³, Los Lira, Pabellón de Arteaga</li><li>Casas residenciales de 3 niveles en Guadalajara</li><li>Oficinas corporativas en Zapopan</li><li>Stand de tiro, Academia de la Policía Estatal de Jalisco</li></ul>',
     '<ul><li>50 m³ elevated water tank, Los Lira, Pabellón de Arteaga</li><li>Three-story homes in Guadalajara</li><li>Corporate offices in Zapopan</li><li>Shooting range, Jalisco State Police Academy</li></ul>'),

    # ---------- quote form ----------
    ('<span class="mono">Cotización</span>\n        <h2>Cuéntenos de su proyecto</h2>', '<span class="mono">Quote</span>\n        <h2>Tell us about your project</h2>'),
    ('<p>Ya sea una nave industrial, la urbanización de un parque o fraccionamiento, obra hidráulica o vial, o un edificio, le respondemos con una propuesta a la medida.</p>',
     '<p>Whether it is an industrial building, site development for an industrial park, water or road works, or a building, we will reply with a tailored proposal. We work in Spanish and English.</p>'),
    ('<p>También participamos como subcontratistas de obra civil para desarrolladores y constructoras generales.</p>',
     '<p>We also work as civil-works subcontractors for developers and general contractors.</p>'),
    ('<li>Más de 40 años en obra pública y privada</li>', '<li>40+ years in public and private construction</li>'),
    ('<li>350+ obras ejecutadas y entregadas</li>', '<li>350+ projects built and delivered</li>'),
    ('<li>Aguascalientes, Guanajuato, Jalisco y el Bajío</li>', '<li>Aguascalientes, Guanajuato, Jalisco and the Bajío region</li>'),
    ('data-sending="Enviando…" data-ok="¡Gracias! Recibimos su solicitud y le contactaremos a la brevedad." data-err="No se pudo enviar. Intente de nuevo o escríbanos directamente a grupobarrgutsa@gmail.com." data-invalid="Por favor complete nombre, un correo válido y la descripción del proyecto."',
     'data-sending="Sending…" data-ok="Thank you! We received your request and will contact you shortly." data-err="The message could not be sent. Please try again or email us at grupobarrgutsa@gmail.com." data-invalid="Please fill in your name, a valid email and the project description."'),
    ('value="Nueva solicitud de cotización · grupobarrgutsa.github.io"', 'value="New quote request (ENGLISH) · grupobarrgutsa.github.io"'),
    ('<input type="hidden" name="Idioma" value="Español">', '<input type="hidden" name="Idioma" value="Inglés">'),
    ('No llenar <input', 'Leave empty <input'),
    ('<label><span>Nombre <span class="req">*</span></span>', '<label><span>Name <span class="req">*</span></span>'),
    ('<label>Empresa<input', '<label>Company<input'),
    ('<label><span>Correo electrónico <span class="req">*</span></span>', '<label><span>Email <span class="req">*</span></span>'),
    ('<label>Teléfono<input', '<label>Phone<input'),
    ('<label>Tipo de proyecto\n', '<label>Project type\n'),
    ('<option>Nave industrial</option>', '<option>Industrial building / warehouse</option>'),
    ('<option>Urbanización (parque industrial / fraccionamiento)</option>', '<option>Site development (industrial park / subdivision)</option>'),
    ('<option>Infraestructura hidráulica</option>', '<option>Water infrastructure</option>'),
    ('<option>Infraestructura vial / pavimentación</option>', '<option>Roads / paving</option>'),
    ('<option>Edificación (oficinas, educativa, salud)</option>', '<option>Building (offices, education, healthcare)</option>'),
    ('<option>Obra privada / residencial</option>', '<option>Private / residential</option>'),
    ('<option>Subcontrato de obra civil</option>', '<option>Civil-works subcontract</option>'),
    ('<option>Otro</option>', '<option>Other</option>'),
    ('<label>Ubicación de la obra<input type="text" name="Ubicación" placeholder="Ciudad, estado">',
     '<label>Project location<input type="text" name="Ubicación" placeholder="City, state">'),
    ('<label class="full"><span>Descripción del proyecto <span class="req">*</span></span><textarea name="Mensaje" placeholder="Superficie aproximada, alcance, fechas estimadas…"',
     '<label class="full"><span>Project description <span class="req">*</span></span><textarea name="Mensaje" placeholder="Approximate area, scope, estimated dates…"'),
    ('<button class="btn" type="submit">Enviar solicitud</button>', '<button class="btn" type="submit">Send request</button>'),
    ('<span class="note">O escríbanos a ', '<span class="note">Or email us at '),

    # ---------- footer ----------
    ('<span class="mono">Contacto</span>\n        <h4>', '<span class="mono">Contact</span>\n        <h4>'),
    ('<p>Obras que trascienden.</p>', '<p>Works that endure.</p>'),
    ('<span class="mono">Dirección</span>\n        <p>Rayón #37, Expo Plaza<br>Aguascalientes, Ags.</p>',
     '<span class="mono">Address</span>\n        <p>Rayón #37, Expo Plaza<br>Aguascalientes, Ags., Mexico</p>'),
    ('<span class="mono">Teléfono</span>\n        <p><a href="tel:+524493295347">449 329 5347</a></p>',
     '<span class="mono">Phone</span>\n        <p><a href="tel:+524493295347">+52 449 329 5347</a></p>'),
    ('<span class="mono" style="margin-top:18px">Correo</span>', '<span class="mono" style="margin-top:18px">Email</span>'),
    ('<span>Urbanización · Infraestructura hidráulica · Pavimentación · Edificación</span>', '<span>Site development · Water infrastructure · Paving · Buildings</span>'),

    # ---------- lightbox ----------
    ('aria-label="Fotografía ampliada"', 'aria-label="Enlarged photo"'),
    ('aria-label="Cerrar"', 'aria-label="Close"'),
    ('aria-label="Anterior"', 'aria-label="Previous"'),
    ('aria-label="Siguiente"', 'aria-label="Next"'),

    # ---------- PROJECTS data ----------
    ('type:"Infraestructura vial",yr:"2017–18",t:"Distribuidor vial Av. Siglo XXI y Carretera 45 Norte, salida a Zacatecas",loc:"Aguascalientes y Jesús María, Ags."',
     'type:"Road infrastructure",yr:"2017–18",t:"Av. Siglo XXI and Highway 45 North interchange (Zacatecas exit)",loc:"Aguascalientes and Jesús María, Ags."'),
    ('type:"Edificación",yr:"2008–09",t:"Centro de Convenciones de Aguascalientes, 1ª etapa y muro de fachada"',
     'type:"Buildings",yr:"2008–09",t:"Aguascalientes Convention Center, phase 1 and façade wall"'),
    ('type:"Centro histórico",yr:"2008",t:"Rehabilitación de la calle Zaragoza, 1ª etapa",loc:"Tramo Pedro Parga – Primo Verdad, Aguascalientes"',
     'type:"Historic center",yr:"2008",t:"Zaragoza Street rehabilitation, phase 1",loc:"Pedro Parga – Primo Verdad section, Aguascalientes"'),
    ('type:"Edificio de gobierno",yr:"2019",t:"Sala Regional del Centro I, Tribunal Federal de Justicia Administrativa"',
     'type:"Government building",yr:"2019",t:"Central Regional Chamber I, Federal Administrative Justice Court"'),
    ('type:"Edificación educativa",yr:"2019",t:"Universidad Tecnológica Metropolitana, nueva creación"',
     'type:"Educational building",yr:"2019",t:"Metropolitan Technological University, new campus"'),
    ('type:"Edificación educativa",yr:"2013",t:"Auditorio Polivalente, Campus Universitario Sur UAA",loc:"Ciudad Universitaria Campus Sur, Aguascalientes"',
     'type:"Educational building",yr:"2013",t:"Multipurpose Auditorium, UAA South Campus",loc:"UAA South Campus, Aguascalientes"'),
    ('type:"Salud",yr:"2013",t:"Hospital General 60 camas, cuerpos «E» y «F», 1ª etapa"',
     'type:"Healthcare",yr:"2013",t:"60-bed General Hospital, wings “E” and “F”, phase 1"'),
    ('type:"Edificio de gobierno",yr:"2016",t:"Ciudad Justicia, Edificio de Justicia Alternativa"',
     'type:"Government building",yr:"2016",t:"Ciudad Justicia, Alternative Justice Building"'),
    ('type:"Edificación educativa",yr:"2015",t:"Universidad Politécnica de Aguascalientes, unidad de docencia de dos niveles"',
     'type:"Educational building",yr:"2015",t:"Polytechnic University of Aguascalientes, two-story teaching building"'),
    ('type:"Infraestructura vial",yr:"2018",t:"Modernización y ampliación Av. Héroe Inmortal, 1ª etapa"',
     'type:"Road infrastructure",yr:"2018",t:"Héroe Inmortal Avenue widening and modernization, phase 1"'),
    ('type:"Velarias",yr:"2016",t:"Velaria en instalaciones deportivas del Instituto Lux",loc:"León, Gto.",dep:"Obra privada",con:"Contrato privado"',
     'type:"Tensile structures",yr:"2016",t:"Tensile fabric canopy at Instituto Lux sports facilities",loc:"León, Gto.",dep:"Private client",con:"Private contract"'),
    ('type:"Velarias",yr:"2010",t:"Reposición de velaria, Museo Descubre"', 'type:"Tensile structures",yr:"2010",t:"Tensile canopy replacement, Descubre Museum"'),
    ('type:"Puentes",yr:"2016",t:"Puente Arroyo La Hacienda",loc:"Aguascalientes, Ags.",dep:"Municipio de Aguascalientes"',
     'type:"Bridges",yr:"2016",t:"La Hacienda creek bridge",loc:"Aguascalientes, Ags.",dep:"Municipality of Aguascalientes"'),
    ('type:"Equipamiento urbano",yr:"2018",t:"Centro CRECER, 1ª etapa"', 'type:"Public facilities",yr:"2018",t:"CRECER Center, phase 1"'),
    ('type:"Obra cultural",yr:"2006",t:"Basamento, explanada y nichos del Cristo Roto",loc:"Presa Plutarco Elías Calles, San José de Gracia"',
     'type:"Cultural works",yr:"2006",t:"Base, plaza and niches of the Cristo Roto monument",loc:"Plutarco Elías Calles Dam, San José de Gracia"'),
    ('type:"Rehabilitación",yr:"2016",t:"Mantenimiento y rehabilitación del Auditorio Morelos UAA"',
     'type:"Rehabilitation",yr:"2016",t:"Maintenance and rehabilitation of the UAA Morelos Auditorium"'),
    ('type:"Edificación educativa",yr:"2012",t:"Módulo de aulas inteligentes, Edificio «B» Campus Sur UAA"',
     'type:"Educational building",yr:"2012",t:"Smart classroom module, Building “B”, UAA South Campus"'),
    ('type:"Edificación educativa",yr:"2015",t:"Edificio académico administrativo (Torre de Rectoría) UAA",loc:"Campus Norte UAA, Aguascalientes"',
     'type:"Educational building",yr:"2015",t:"Academic and administrative building (Rectory Tower), UAA",loc:"UAA North Campus, Aguascalientes"'),
    ('type:"Edificación educativa",yr:"2016",t:"Centro de Idiomas COFETRECE"', 'type:"Educational building",yr:"2016",t:"COFETRECE Language Center"'),
    ('type:"Infraestructura hidráulica",yr:"2022",t:"Suministro y colocación de tanque elevado de 50 m³",loc:"Comunidad Los Lira, Pabellón de Arteaga",dep:"Municipio de Pabellón de Arteaga"',
     'type:"Water infrastructure",yr:"2022",t:"Supply and installation of a 50 m³ elevated water tank",loc:"Los Lira community, Pabellón de Arteaga",dep:"Municipality of Pabellón de Arteaga"'),
    ('<dl><dt>Dependencia</dt><dd>${p.dep}</dd><dt>Contrato</dt>', '<dl><dt>Client</dt><dd>${p.dep}</dd><dt>Contract</dt>'),

    # ---------- GALLERY data ----------
    ('"Estructura de acceso · Centro de Convenciones"', '"Entrance structure · Convention Center"'),
    ('"Calle Zaragoza de noche · Centro Histórico"', '"Zaragoza Street at night · Historic Center"'),
    ('"Subestructura · Distribuidor vial Siglo XXI"', '"Substructure · Siglo XXI interchange"'),
    ('"Colado de losa · Tribunal Federal de Justicia Administrativa"', '"Slab pour · Federal Administrative Justice Court"'),
    ('"Universidad Tecnológica Metropolitana"', '"Metropolitan Technological University"'),
    ('"Montaje de estructura · Hospital General de Pabellón"', '"Steel erection · Pabellón General Hospital"'),
    ('"Montaje de velaria · Instituto Lux, León"', '"Canopy installation · Instituto Lux, León"'),
    ('"Iluminación · Puente Arroyo La Hacienda"', '"Lighting · La Hacienda creek bridge"'),
    ('"Cubierta · Centro de Convenciones"', '"Roof · Convention Center"'),
    ('"Patio interior · Ciudad Justicia"', '"Inner courtyard · Ciudad Justicia"'),
    ('"Pavimento de concreto · Av. Héroe Inmortal"', '"Concrete paving · Héroe Inmortal Avenue"'),
    ('"Interior · Auditorio Morelos UAA"', '"Interior · UAA Morelos Auditorium"'),
    ('"Centro CRECER · San José de Gracia"', '"CRECER Center · San José de Gracia"'),
    ('"Drenaje pluvial · Av. Siglo XXI y Carr. 45 Norte"', '"Storm drainage · Av. Siglo XXI and Highway 45 North"'),
    ('"Interiores · Universidad Politécnica de Aguascalientes"', '"Interiors · Polytechnic University of Aguascalientes"'),
    ('"Calle Zaragoza · Centro Histórico"', '"Zaragoza Street · Historic Center"'),
    ('"Vialidad y estacionamiento · Instituto Lux, León"', '"Roads and parking · Instituto Lux, León"'),
    ('"Tanque elevado de 50 m³ · Los Lira"', '"50 m³ elevated tank · Los Lira"'),
    ('"Parque Micro Productivo Calvillito, 2ª etapa"', '"Calvillito Micro-Industrial Park, phase 2"'),
    ('"Centro de Idiomas COFETRECE"', '"COFETRECE Language Center"'),
    ('"Vista desde la Torre de Rectoría · UAA"', '"View from the Rectory Tower · UAA"'),
    ('"Rehabilitación del Parque México"', '"Parque México rehabilitation"'),
    ('"Caballerizas · Finca San Rafael (obra privada)"', '"Stables · Finca San Rafael (private)"'),
    ('"Hípico · Cañada Honda (obra privada)"', '"Equestrian center · Cañada Honda (private)"'),
    ('"Cristo Roto · San José de Gracia"', '"Cristo Roto monument · San José de Gracia"'),
    ('"Interior · Auditorio Polivalente UAA"', '"Interior · UAA Multipurpose Auditorium"'),
    ("b.setAttribute('aria-label','Foto '+", "b.setAttribute('aria-label','Photo '+"),
]

# Rutas: la página en inglés vive en /en/
PATHS = [
    ('src="img/', 'src="../img/'),
    ('`img/${', '`../img/${'),
]


def main():
    html = SRC.read_text(encoding="utf-8")
    missing = []
    for es, en in T:
        if es not in html:
            missing.append(es)
            continue
        html = html.replace(es, en)
    for a, b in PATHS:
        html = html.replace(a, b)
    if missing:
        print("ERROR: estos textos ya no existen en index.html; actualice _tools/build_en.py:\n", file=sys.stderr)
        for m in missing:
            print("  -", m[:120].replace("\n", "\\n"), file=sys.stderr)
        sys.exit(1)
    DST.parent.mkdir(exist_ok=True)
    DST.write_text(html, encoding="utf-8")
    print(f"OK: {DST.relative_to(ROOT)} ({len(T)} traducciones)")


if __name__ == "__main__":
    main()
