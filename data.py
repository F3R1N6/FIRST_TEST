# -*- coding: utf-8 -*-
"""
Datos centrales de GeoScan Ingeniería.
Toda la información de servicios, cursos y reglas de precio del cotizador
vive aquí para que sea fácil editar sin tocar las plantillas.
"""

SERVICES = {
    "fotogrametria": {
        "slug": "fotogrametria",
        "nombre": "Fotogrametría Aérea",
        "tag": "Precisión cm",
        "imagen": "hero_drone_mountain.svg",
        "resumen": "Modelos 3D, ortomosaicos y nubes de puntos de alta densidad a partir de vuelos con drones.",
        "descripcion_larga": (
            "Capturamos el terreno con drones multirrotor y ala fija equipados con sensores RGB, "
            "multiespectrales y LiDAR. Procesamos la información en software especializado para "
            "entregar ortomosaicos georreferenciados, nubes de puntos densificadas, modelos digitales "
            "de terreno (MDT) y de superficie (MDS), con precisión centimétrica validada con puntos "
            "de control en tierra (GCP)."
        ),
        "entregables": [
            "Ortomosaico georreferenciado (GSD desde 1.5 cm/px)",
            "Nube de puntos densificada (formato LAS/LAZ)",
            "Modelo Digital de Terreno (MDT) y Superficie (MDS)",
            "Curvas de nivel cada 0.5 / 1 / 2 m",
            "Reporte de precisión con puntos de control",
        ],
        "aplicaciones": ["Minería y canteras", "Agricultura de precisión", "Proyectos viales", "Catastro y planeación urbana"],
        "precio_base": 2800000,
        "unidad": "hectárea",
        "precio_por_unidad": 95000,
        "min_unidades": 5,
    },
    "bim": {
        "slug": "bim",
        "nombre": "Modelado BIM",
        "tag": "LOD 300–500",
        "imagen": "bim_construction.svg",
        "resumen": "Integración de levantamientos en modelos BIM con gestión de información para toda la vida útil del activo.",
        "descripcion_larga": (
            "Convertimos datos de campo —nubes de puntos, planos as-built, escaneo láser— en modelos "
            "BIM inteligentes y coordinados. Trabajamos en Revit, Civil 3D y Navisworks, integrando "
            "disciplinas estructurales, arquitectónicas y MEP en un solo modelo federado, listo para "
            "detección de interferencias y planeación 4D/5D."
        ),
        "entregables": [
            "Modelo BIM federado (LOD 300 a 500)",
            "Detección y reporte de interferencias (clash detection)",
            "Planos 2D derivados automáticamente del modelo",
            "Cómputos de cantidades de obra",
            "Modelo en formato IFC para interoperabilidad",
        ],
        "aplicaciones": ["Edificación", "Infraestructura vial", "Proyectos hidráulicos", "Plantas industriales"],
        "precio_base": 4500000,
        "unidad": "m² construidos",
        "precio_por_unidad": 3200,
        "min_unidades": 500,
    },
    "topografia": {
        "slug": "topografia",
        "nombre": "Topografía de Precisión",
        "tag": "GNSS RTK",
        "imagen": "topo_scene.svg",
        "resumen": "Levantamientos con estaciones totales y GNSS RTK para batimetrías, replanteos, perfiles y cartografía.",
        "descripcion_larga": (
            "Equipos certificados de estación total y GNSS RTK para levantamientos topográficos de "
            "alta precisión: poligonales, nivelación geométrica, batimetrías, replanteos de diseño y "
            "perfiles longitudinales/transversales. Entregamos planos georreferenciados compatibles "
            "con AutoCAD Civil 3D y sistemas GIS."
        ),
        "entregables": [
            "Plano topográfico georreferenciado (Magna-Sirgas)",
            "Libreta de campo digital y reporte de poligonal",
            "Perfiles longitudinales y transversales",
            "Replanteo de ejes y niveles de diseño",
            "Batimetría con sondeo multihaz (si aplica)",
        ],
        "aplicaciones": ["Diseño vial", "Proyectos hidráulicos", "Linderos y catastro", "Construcción civil"],
        "precio_base": 1900000,
        "unidad": "hectárea",
        "precio_por_unidad": 110000,
        "min_unidades": 3,
    },
    "gemelos-digitales": {
        "slug": "gemelos-digitales",
        "nombre": "Gemelos Digitales",
        "tag": "IoT + BIM",
        "imagen": "digital_twin.svg",
        "resumen": "Réplicas digitales de infraestructura actualizadas en tiempo real para monitoreo predictivo.",
        "descripcion_larga": (
            "Diseñamos gemelos digitales que conectan el modelo BIM/GIS de tu activo con datos de "
            "sensores IoT en tiempo real: temperatura, vibración, carga, consumo energético y más. "
            "El resultado es un dashboard web donde puedes monitorear, simular escenarios y recibir "
            "alertas predictivas antes de que ocurra una falla."
        ),
        "entregables": [
            "Modelo 3D del activo vinculado a base de datos en vivo",
            "Dashboard web de monitoreo (acceso multiusuario)",
            "Integración con sensores IoT existentes o nuevos",
            "Sistema de alertas predictivas configurables",
            "Capacitación de uso para el equipo de mantenimiento",
        ],
        "aplicaciones": ["Plantas industriales", "Infraestructura energética", "Edificios inteligentes", "Redes de servicios públicos"],
        "precio_base": 12000000,
        "unidad": "punto de monitoreo",
        "precio_por_unidad": 850000,
        "min_unidades": 4,
    },
    "inspeccion-drones": {
        "slug": "inspeccion-drones",
        "nombre": "Inspección con Drones",
        "tag": "Termografía",
        "imagen": "bridge_inspection.svg",
        "resumen": "Inspecciones visuales y termográficas de puentes, torres, líneas eléctricas y estructuras de difícil acceso.",
        "descripcion_larga": (
            "Inspeccionamos infraestructura crítica sin poner en riesgo a tu personal ni detener la "
            "operación. Usamos drones con cámaras de alta resolución y sensores térmicos para detectar "
            "fisuras, corrosión, puntos calientes eléctricos y anomalías estructurales, con reporte "
            "georreferenciado de cada hallazgo."
        ),
        "entregables": [
            "Video e imágenes de alta resolución por punto de interés",
            "Mapa térmico con anomalías georreferenciadas",
            "Reporte técnico con clasificación de severidad",
            "Comparativa histórica si hay inspecciones previas",
            "Recomendaciones de mantenimiento priorizadas",
        ],
        "aplicaciones": ["Puentes y viaductos", "Torres de transmisión eléctrica", "Cubiertas industriales", "Plantas y tanques"],
        "precio_base": 2200000,
        "unidad": "punto de inspección",
        "precio_por_unidad": 180000,
        "min_unidades": 5,
    },
    "seguimiento-obra": {
        "slug": "seguimiento-obra",
        "nombre": "Seguimiento de Obra",
        "tag": "4D BIM",
        "imagen": "bim_construction.svg",
        "resumen": "Control de avance con vuelos periódicos, cálculo de volúmenes y comparativa contra cronograma BIM.",
        "descripcion_larga": (
            "Monitoreamos el avance físico de tu proyecto con vuelos periódicos de drone, comparando "
            "automáticamente el estado real contra el modelo BIM 4D y el cronograma planeado. Calculamos "
            "volúmenes de corte/relleno, generamos curvas S de avance y entregamos reportes ejecutivos "
            "listos para interventoría."
        ),
        "entregables": [
            "Vuelos periódicos con ortomosaico comparativo",
            "Cálculo de volúmenes de movimiento de tierra",
            "Curva S de avance real vs. planeado",
            "Visualización 4D (tiempo) sobre el modelo BIM",
            "Reporte ejecutivo mensual o quincenal",
        ],
        "aplicaciones": ["Obras viales", "Movimiento de tierras", "Construcción de edificación", "Proyectos de minería"],
        "precio_base": 3200000,
        "unidad": "mes de monitoreo",
        "precio_por_unidad": 1400000,
        "min_unidades": 1,
    },
}

COURSES = [
    {
        "slug": "fotogrametria-drones",
        "nombre": "Fotogrametría con Drones · Nivel Profesional",
        "descripcion": "Planificación de vuelo, procesamiento en Agisoft Metashape y entrega de productos cartográficos.",
        "horas": 40,
        "modalidad": "Online + Campo",
        "imagen": "hero_drone_mountain.svg",
        "temario": [
            "Marco normativo UAS en Colombia (RAC 91/UAS)",
            "Planificación de misiones de vuelo y patrones de cobertura",
            "Puntos de control terrestre (GCP) y precisión geodésica",
            "Procesamiento fotogramétrico en Agisoft Metashape",
            "Generación de ortomosaicos, MDT/MDS y nubes de puntos",
            "Entrega de productos cartográficos y control de calidad",
        ],
        "precio": 1450000,
    },
    {
        "slug": "bim-infraestructura",
        "nombre": "Modelado BIM para Infraestructura",
        "descripcion": "Revit, Civil 3D y Navisworks aplicados a proyectos viales, hidráulicos y de edificación.",
        "horas": 60,
        "modalidad": "Online",
        "imagen": "bim_construction.svg",
        "temario": [
            "Fundamentos de la metodología BIM y niveles de desarrollo (LOD)",
            "Modelado de corredores viales en Civil 3D",
            "Coordinación multidisciplinar en Revit",
            "Detección de interferencias en Navisworks",
            "Extracción de cantidades y planos derivados",
            "Estándares ISO 19650 y plan de gestión BIM",
        ],
        "precio": 1950000,
    },
    {
        "slug": "topografia-gnss-uav",
        "nombre": "Topografía con GNSS RTK y UAV",
        "descripcion": "Levantamientos integrados con GPS RTK y drones para batimetrías, replanteos y perfiles.",
        "horas": 32,
        "modalidad": "Presencial",
        "imagen": "topo_scene.svg",
        "temario": [
            "Fundamentos de geodesia y sistemas de referencia",
            "Operación de receptores GNSS en modo RTK/RTK-PPK",
            "Integración de datos UAV con control terrestre",
            "Batimetrías con ecosonda y procesamiento de datos",
            "Replanteo de diseño y cálculo de perfiles",
            "Práctica de campo con equipos profesionales",
        ],
        "precio": 1280000,
    },
    {
        "slug": "inspeccion-drones-termografia",
        "nombre": "Inspección de Infraestructura con Drones",
        "descripcion": "Técnicas de inspección visual y termográfica, reporte de daños y sistemas de gestión de activos.",
        "horas": 24,
        "modalidad": "Online + Práctica",
        "imagen": "bridge_inspection.svg",
        "temario": [
            "Principios de termografía infrarroja aplicada",
            "Planificación de misiones de inspección segura",
            "Identificación de patologías estructurales y eléctricas",
            "Procesamiento e interpretación de imágenes térmicas",
            "Elaboración de reportes técnicos georreferenciados",
            "Integración con sistemas de gestión de activos (EAM)",
        ],
        "precio": 980000,
    },
]

EMPRESA = {
    "nombre": "GeoScan Ingeniería",
    "tagline": "El terreno visto desde otro nivel",
    "telefono": "+57 300 000 0000",
    "whatsapp": "573000000000",
    "email": "contacto@geoscan-ingenieria.com",
    "ciudad": "Bogotá, Colombia",
    "stats": [
        {"valor": "+120", "unidad": "ha", "etiqueta": "Área levantada"},
        {"valor": "98", "unidad": "%", "etiqueta": "Precisión garantizada"},
        {"valor": "+60", "unidad": "", "etiqueta": "Proyectos entregados"},
    ],
}


def calcular_cotizacion(servicio_slug, unidades, urgencia, entregables_extra):
    """Calcula el precio estimado para un servicio dado.

    Reglas de negocio (simples y transparentes, ajustables):
    - precio_base: costo fijo de movilizacion / configuracion inicial
    - precio_por_unidad * max(unidades, min_unidades)
    - urgencia 'estandar' = x1.0, 'prioritaria' = x1.25, 'urgente' = x1.5
    - cada entregable extra seleccionado suma un 8% sobre el subtotal
    """
    servicio = SERVICES.get(servicio_slug)
    if not servicio:
        return None

    unidades = max(int(unidades or 0), servicio["min_unidades"])
    subtotal_variable = unidades * servicio["precio_por_unidad"]
    subtotal = servicio["precio_base"] + subtotal_variable

    factor_urgencia = {"estandar": 1.0, "prioritaria": 1.25, "urgente": 1.5}.get(urgencia, 1.0)
    subtotal *= factor_urgencia

    extra_count = len(entregables_extra or [])
    recargo_extras = subtotal * 0.08 * extra_count
    total = subtotal + recargo_extras

    return {
        "servicio": servicio,
        "unidades": unidades,
        "precio_base": servicio["precio_base"],
        "subtotal_variable": round(subtotal_variable),
        "factor_urgencia": factor_urgencia,
        "urgencia": urgencia,
        "extra_count": extra_count,
        "recargo_extras": round(recargo_extras),
        "subtotal": round(subtotal),
        "total": round(total),
    }
