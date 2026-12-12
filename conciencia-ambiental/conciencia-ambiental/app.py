"""
Test de Tipos de Conciencia Ambiental
-------------------------------------
Aplicación en Streamlit que determina, mediante un test de elección forzada,
el perfil de conciencia ambiental de una persona en porcentajes (suman 100 %).

Tipos evaluados:
  ECO  Ecocéntrica          (Thompson y Barton, 1994; Naess, 1973)
  ANT  Antropocéntrica      (Thompson y Barton, 1994)
  TEC  Tecnocéntrica        (O'Riordan, 1981)
  ACT  Activa / Proactiva   (Stern, 2000; Gomera, 2008)
  APA  Apática / Indiferente (Thompson y Barton, 1994)

Ejecutar localmente:  streamlit run app.py
"""

import datetime
import io
import random

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ---------------------------------------------------------------------------
# Configuración general
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Test de Conciencia Ambiental",
    page_icon="🌎",
    layout="wide",
)

ORDEN = ["ECO", "ANT", "TEC", "ACT", "APA"]

TIPOS = {
    "ECO": {
        "nombre": "Ecocéntrica",
        "emoji": "🌿",
        "color": "#2E7D32",
        "descripcion": (
            "Valora la naturaleza por sí misma, independientemente de su utilidad "
            "para el ser humano. Siente una conexión emocional y ética con los "
            "seres vivos y los ecosistemas."
        ),
        "caracteristicas": [
            "Respeto por todas las formas de vida.",
            "Sensibilidad emocional ante la pérdida de naturaleza y especies.",
            "Disposición a renunciar a comodidades o beneficios económicos para proteger ecosistemas.",
            "Se ve como parte de la naturaleza, no como su dueño.",
        ],
        "fortalezas": [
            "Motivación ética fuerte y estable.",
            "Defensa activa de la biodiversidad.",
            "Tendencia al consumo responsable.",
        ],
        "mejorar": [
            "Puede quedarse en la sensibilidad sin pasar a la acción colectiva.",
            "Puede subestimar las necesidades sociales y económicas de las personas.",
            "Riesgo de ecoansiedad ante las malas noticias ambientales.",
        ],
        "recomendaciones": [
            "Canaliza tu sensibilidad en voluntariados de conservación o reforestación.",
            "Aprende a dialogar con quienes priorizan el desarrollo económico.",
            "Participa en programas de ciencia ciudadana (monitoreo de aves, flora, agua).",
        ],
        "referencia": "Thompson y Barton (1994); Naess (1973), ecología profunda.",
    },
    "ANT": {
        "nombre": "Antropocéntrica",
        "emoji": "🏙️",
        "color": "#1565C0",
        "descripcion": (
            "Protege el ambiente principalmente porque de él dependen la salud, "
            "la economía y la calidad de vida de las personas y de las futuras generaciones."
        ),
        "caracteristicas": [
            "Preocupación centrada en la salud y el bienestar humano.",
            "Valoración utilitaria de los recursos naturales.",
            "Sensibilidad al ahorro y a los incentivos económicos.",
            "Interés por el bienestar de las futuras generaciones.",
        ],
        "fortalezas": [
            "Pragmatismo y sentido práctico.",
            "Facilidad para relacionar el cuidado ambiental con beneficios concretos.",
            "Apertura al desarrollo sostenible.",
        ],
        "mejorar": [
            "Puede justificar daños ambientales si hay beneficio económico.",
            "Menor valoración de especies o ecosistemas «sin utilidad» aparente.",
            "Su conducta proambiental suele depender de incentivos.",
        ],
        "recomendaciones": [
            "Explora el concepto de servicios ecosistémicos y su valor real.",
            "Calcula tu huella ecológica para dimensionar tu impacto.",
            "Reflexiona sobre el valor de las especies más allá de su utilidad.",
        ],
        "referencia": "Thompson y Barton (1994).",
    },
    "TEC": {
        "nombre": "Tecnocéntrica",
        "emoji": "⚙️",
        "color": "#6A1B9A",
        "descripcion": (
            "Confía en que la ciencia, la tecnología y una buena gestión pueden "
            "resolver los problemas ambientales sin cambiar radicalmente el estilo de vida."
        ),
        "caracteristicas": [
            "Optimismo frente a la innovación tecnológica.",
            "Interés por energías renovables, eficiencia y tecnologías verdes.",
            "Enfoque en soluciones técnicas y de gestión.",
            "Cree que crecimiento económico y ambiente son compatibles.",
        ],
        "fortalezas": [
            "Orientación a soluciones concretas.",
            "Adopta pronto innovaciones verdes (LED, paneles solares, vehículos eléctricos).",
            "Visión basada en datos y evidencia.",
        ],
        "mejorar": [
            "Puede delegar toda la responsabilidad en la tecnología.",
            "Riesgo de «efecto rebote»: ahorrar con eficiencia y luego consumir más.",
            "Puede subestimar la necesidad de cambiar hábitos y los límites del planeta.",
        ],
        "recomendaciones": [
            "Combina la tecnología con la reducción del consumo.",
            "Infórmate sobre el efecto rebote (paradoja de Jevons).",
            "Participa en proyectos de innovación social y ambiental en tu comunidad.",
        ],
        "referencia": "O'Riordan (1981), tecnocentrismo vs. ecocentrismo.",
    },
    "ACT": {
        "nombre": "Activa / Proactiva",
        "emoji": "📣",
        "color": "#E65100",
        "descripcion": (
            "Transforma su preocupación ambiental en acción personal y colectiva: "
            "participa, organiza, propone y exige cambios."
        ),
        "caracteristicas": [
            "Alta participación ciudadana y comunitaria.",
            "Liderazgo y capacidad de movilizar a otras personas.",
            "Coherencia entre lo que piensa y lo que hace.",
            "Fuerte sentido de justicia ambiental.",
        ],
        "fortalezas": [
            "Genera impacto real y visible en su entorno.",
            "Influye positivamente en otras personas.",
            "Ejerce vigilancia ciudadana sobre proyectos y autoridades.",
        ],
        "mejorar": [
            "Riesgo de agotamiento o desgaste personal.",
            "Puede generar polarización si no dialoga.",
            "Necesita sustentar sus propuestas con evidencia técnica.",
        ],
        "recomendaciones": [
            "Fundamenta tus propuestas con datos y fuentes confiables.",
            "Trabaja en red y cuida tu energía para sostener el compromiso.",
            "Forma a nuevos líderes ambientales en tu comunidad.",
        ],
        "referencia": "Stern (2000); dimensión activa de la conciencia ambiental (Chuliá, 1995; Gomera, 2008).",
    },
    "APA": {
        "nombre": "Apática / Indiferente",
        "emoji": "😐",
        "color": "#757575",
        "descripcion": (
            "Muestra poco interés o poca percepción de responsabilidad frente a los "
            "problemas ambientales; considera que no le afectan o que no puede hacer nada."
        ),
        "caracteristicas": [
            "Baja percepción del riesgo ambiental.",
            "Delega la responsabilidad en otros (gobierno, empresas).",
            "Prioriza la comodidad y el precio.",
            "Escepticismo frente a los problemas ambientales.",
        ],
        "fortalezas": [
            "Gran potencial de cambio con información práctica y cercana.",
            "Pequeños cambios de hábito generan una mejora notable.",
            "Suele responder bien a ejemplos concretos de su entorno.",
        ],
        "mejorar": [
            "Desconocimiento de los impactos de sus hábitos diarios.",
            "Hábitos de alto consumo de agua, energía y plásticos.",
            "Poca participación en iniciativas ambientales.",
        ],
        "recomendaciones": [
            "Empieza con un hábito sencillo: botella reutilizable o apagar luces.",
            "Infórmate sobre los problemas ambientales de tu localidad.",
            "Acompaña a alguien en una actividad ambiental (limpieza, plantación).",
        ],
        "referencia": "Thompson y Barton (1994), apatía ambiental.",
    },
}

PREGUNTAS = [
    {
        "texto": "¿Por qué crees que es importante cuidar un bosque?",
        "opciones": {
            "ECO": "Porque los bosques y sus especies tienen valor por sí mismos.",
            "ANT": "Porque nos dan agua, aire limpio, madera y recursos para vivir.",
            "TEC": "Porque con buena tecnología y gestión podemos aprovecharlos sin agotarlos.",
            "ACT": "Porque si no lo defendemos organizadamente, nadie lo hará.",
            "APA": "No lo he pensado mucho; no me afecta directamente.",
        },
    },
    {
        "texto": "Cuando ves basura en la calle o en la playa, tú…",
        "opciones": {
            "ECO": "Pienso en el daño que causa a los animales y al ecosistema.",
            "ANT": "Me preocupa porque puede afectar la salud de las personas.",
            "TEC": "Pienso que se necesitan mejores sistemas de recolección y reciclaje.",
            "ACT": "La recojo, animo a otros a hacerlo o reporto el problema.",
            "APA": "Sigo mi camino; es responsabilidad del municipio.",
        },
    },
    {
        "texto": "Sobre el cambio climático, piensas que…",
        "opciones": {
            "ECO": "Es una crisis que amenaza a todas las formas de vida del planeta.",
            "ANT": "Es grave porque pone en riesgo la economía y el bienestar humano.",
            "TEC": "La innovación (energías limpias, captura de carbono) lo resolverá.",
            "ACT": "Exige acción ciudadana y presión a gobiernos y empresas ya.",
            "APA": "Se exagera mucho; hay problemas más importantes.",
        },
    },
    {
        "texto": "Al comprar un producto, lo que más pesa en tu decisión es…",
        "opciones": {
            "ECO": "Que no dañe la naturaleza ni a los animales.",
            "ANT": "El precio y que sea bueno para mi salud.",
            "TEC": "Que sea eficiente o innovador (ahorro de energía, tecnología verde).",
            "ACT": "Apoyar a empresas con compromiso ambiental y evitar a las que contaminan.",
            "APA": "Solo el precio y la comodidad.",
        },
    },
    {
        "texto": "Sobre el agua que usas en casa…",
        "opciones": {
            "ECO": "La cuido porque es escasa y de ella dependen ríos y especies.",
            "ANT": "La cuido para pagar menos y para que no le falte a mi familia.",
            "TEC": "Uso dispositivos ahorradores (grifos, inodoros de bajo consumo).",
            "ACT": "La cuido y promuevo campañas de ahorro en mi comunidad.",
            "APA": "No me fijo mucho en cuánta consumo.",
        },
    },
    {
        "texto": "Una empresa quiere instalarse cerca de una zona natural. Tú piensas que…",
        "opciones": {
            "ECO": "Me opongo si daña ecosistemas, aunque genere empleo.",
            "ANT": "Si genera empleo y desarrollo, y se cuida el ambiente, está bien.",
            "TEC": "Es aceptable si usa la mejor tecnología para reducir impactos.",
            "ACT": "Participo en audiencias y consultas para vigilar el proyecto.",
            "APA": "No me interesa mientras no me afecte.",
        },
    },
    {
        "texto": "En tu tiempo libre prefieres…",
        "opciones": {
            "ECO": "Contemplar la naturaleza, caminar u observar aves.",
            "ANT": "Actividades al aire libre que me relajen y mejoren mi salud.",
            "TEC": "Aprender sobre innovaciones, apps o energías renovables.",
            "ACT": "Hacer voluntariado ambiental: limpiezas, reforestación.",
            "APA": "Actividades que no tienen nada que ver con el ambiente.",
        },
    },
    {
        "texto": "Sobre el reciclaje…",
        "opciones": {
            "ECO": "Separo residuos porque reduce la presión sobre la naturaleza.",
            "ANT": "Reciclo cuando obtengo algún beneficio (dinero, puntos, ahorro).",
            "TEC": "Debería automatizarse con plantas modernas de tratamiento.",
            "ACT": "Separo residuos y he motivado a vecinos o compañeros a hacerlo.",
            "APA": "No separo; no creo que sirva de mucho.",
        },
    },
    {
        "texto": "Sobre los animales en peligro de extinción…",
        "opciones": {
            "ECO": "Tienen derecho a existir aunque no nos den ningún beneficio.",
            "ANT": "Importan porque nos aportan medicinas, alimentos o turismo.",
            "TEC": "La ciencia puede salvarlos (bancos genéticos, cría en cautiverio).",
            "ACT": "Hay que apoyar a organizaciones y denunciar la caza y el tráfico.",
            "APA": "Es algo natural; las especies siempre se han extinguido.",
        },
    },
    {
        "texto": "Para movilizarte, eliges…",
        "opciones": {
            "ECO": "El medio que menos contamine, aunque tarde más.",
            "ANT": "El más rápido y cómodo; si además es barato y saludable, mejor.",
            "TEC": "Me interesan los autos eléctricos o híbridos.",
            "ACT": "Bicicleta, caminar o transporte público, y lo promuevo.",
            "APA": "El que me resulte más cómodo, sin pensar en la contaminación.",
        },
    },
    {
        "texto": "Sobre la energía en tu hogar…",
        "opciones": {
            "ECO": "Reduzco el consumo porque generar energía afecta a los ecosistemas.",
            "ANT": "Ahorro luz para pagar menos.",
            "TEC": "Uso focos LED, equipos eficientes o me interesan los paneles solares.",
            "ACT": "Comparto consejos de ahorro y apoyo iniciativas de energía limpia.",
            "APA": "Dejo luces y aparatos encendidos sin preocuparme.",
        },
    },
    {
        "texto": "¿Quién es el principal responsable de los problemas ambientales?",
        "opciones": {
            "ECO": "Un modelo de vida en el que el ser humano se cree dueño de la naturaleza.",
            "ANT": "El gobierno, que debe garantizar la calidad de vida de la población.",
            "TEC": "La falta de ciencia y tecnología aplicada a las soluciones.",
            "ACT": "Todos; la ciudadanía organizada debe exigir cambios.",
            "APA": "No es mi problema.",
        },
    },
    {
        "texto": "Cuando ves noticias ambientales…",
        "opciones": {
            "ECO": "Me conmueven y me entristecen las pérdidas de naturaleza.",
            "ANT": "Me interesan cuando afectan mi salud o mi economía.",
            "TEC": "Me interesan las que hablan de innovaciones y soluciones.",
            "ACT": "Las comparto y busco cómo actuar.",
            "APA": "Las paso de largo.",
        },
    },
    {
        "texto": "Sobre los plásticos de un solo uso…",
        "opciones": {
            "ECO": "Los evito pensando en los mares y la fauna.",
            "ANT": "Los evito si me cuestan dinero (por ejemplo, el cobro de bolsas).",
            "TEC": "Deben reemplazarse por bioplásticos o materiales nuevos.",
            "ACT": "Llevo mi bolsa y botella, y promuevo que se prohíban.",
            "APA": "Los uso sin problema; son prácticos.",
        },
    },
    {
        "texto": "Las áreas verdes de tu ciudad son importantes porque…",
        "opciones": {
            "ECO": "Son hábitat para aves, insectos y plantas.",
            "ANT": "Mejoran la salud y el valor de las viviendas.",
            "TEC": "Pueden gestionarse con riego tecnificado y sensores.",
            "ACT": "Participo en su cuidado o reclamo cuando se descuidan.",
            "APA": "Me da igual si hay un parque o un estacionamiento.",
        },
    },
    {
        "texto": "Si te piden firmar una petición ambiental…",
        "opciones": {
            "ECO": "Firmo si protege ecosistemas o especies.",
            "ANT": "Firmo si beneficia directamente a mi comunidad.",
            "TEC": "Firmo si propone soluciones técnicas viables.",
            "ACT": "Firmo, la difundo y me sumo a las acciones.",
            "APA": "No suelo firmar.",
        },
    },
    {
        "texto": "Sobre desarrollo económico y ambiente, crees que…",
        "opciones": {
            "ECO": "Hay límites naturales que la economía no debe cruzar.",
            "ANT": "El bienestar humano es prioridad, usando la naturaleza de forma sostenible.",
            "TEC": "Son compatibles gracias a la tecnología.",
            "ACT": "Se necesita un cambio de modelo impulsado por la sociedad.",
            "APA": "El desarrollo es lo importante; el ambiente es secundario.",
        },
    },
    {
        "texto": "En tu alimentación…",
        "opciones": {
            "ECO": "Prefiero alimentos producidos con respeto a la naturaleza y a los animales.",
            "ANT": "Elijo lo más saludable para mí y mi familia.",
            "TEC": "Me interesan alimentos innovadores (hidroponía, proteínas alternativas).",
            "ACT": "Compro a productores locales y apoyo ferias o huertos comunitarios.",
            "APA": "Como lo que sea, sin pensar en su impacto.",
        },
    },
    {
        "texto": "¿Qué te motiva a cuidar el ambiente?",
        "opciones": {
            "ECO": "El respeto y la conexión con la naturaleza.",
            "ANT": "Asegurar el bienestar de las personas y de las futuras generaciones.",
            "TEC": "La curiosidad por encontrar soluciones eficientes.",
            "ACT": "Mi sentido de justicia y compromiso social.",
            "APA": "Casi nada me motiva.",
        },
    },
    {
        "texto": "¿Con qué frase te identificas más?",
        "opciones": {
            "ECO": "«Somos parte de la naturaleza, no sus dueños».",
            "ANT": "«Cuidar el planeta es cuidarnos a nosotros mismos».",
            "TEC": "«La ciencia y la tecnología salvarán el planeta».",
            "ACT": "«El cambio empieza cuando actuamos juntos».",
            "APA": "«Lo ambiental no cambia nada en mi vida».",
        },
    },
]

N_PREG = len(PREGUNTAS)
PAGINAS = ["🏠 Inicio", "📝 Test", "📊 Resultados", "📚 Tipos de conciencia", "👥 Registro grupal"]

# ---------------------------------------------------------------------------
# Estado de sesión
# ---------------------------------------------------------------------------
ss = st.session_state
ss.setdefault("pagina", PAGINAS[0])
ss.setdefault("semilla", random.randint(1, 10_000_000))
ss.setdefault("resultado", None)
ss.setdefault("registro", [])

st.markdown(
    """
    <style>
    .tarjeta {border-radius: 14px; padding: 1.1rem 1.3rem; color: white; margin-bottom: .8rem;}
    .tarjeta h2, .tarjeta h3, .tarjeta p {color: white; margin: 0.2rem 0;}
    .pregunta {font-weight: 600; font-size: 1.05rem; margin-top: .6rem;}
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------------------
# Funciones de cálculo
# ---------------------------------------------------------------------------
def porcentajes_100(conteo: dict, total: int) -> dict:
    """Convierte conteos a porcentajes con 1 decimal que suman exactamente 100."""
    brutos = {t: conteo[t] * 100 / total for t in ORDEN}
    redondeados = {t: int(brutos[t] * 10) / 10 for t in ORDEN}
    resto = round(100 - sum(redondeados.values()), 1)
    # Reparte el residuo (en décimas) a los mayores residuos
    orden_resid = sorted(ORDEN, key=lambda t: brutos[t] * 10 - int(brutos[t] * 10), reverse=True)
    i = 0
    while resto > 0.05:
        redondeados[orden_resid[i % len(ORDEN)]] += 0.1
        resto -= 0.1
        i += 1
    return {t: round(v, 1) for t, v in redondeados.items()}


def calcular_resultado(respuestas: list) -> dict:
    conteo = {t: 0 for t in ORDEN}
    for r in respuestas:
        conteo[r] += 1
    pct = porcentajes_100(conteo, len(respuestas))
    ranking = sorted(ORDEN, key=lambda t: (-pct[t], ORDEN.index(t)))
    return {"conteo": conteo, "pct": pct, "ranking": ranking}


def interpretar(pct: dict, ranking: list) -> tuple:
    p1, p2 = pct[ranking[0]], pct[ranking[1]]
    if p1 >= 50:
        nivel = "Perfil marcado"
        texto = (
            f"Tu conciencia ambiental es claramente **{TIPOS[ranking[0]]['nombre']}**: "
            f"más de la mitad de tus respuestas apuntan a este tipo."
        )
    elif p1 - p2 <= 5:
        nivel = "Perfil mixto"
        texto = (
            f"Tienes un perfil **mixto** entre **{TIPOS[ranking[0]]['nombre']}** y "
            f"**{TIPOS[ranking[1]]['nombre']}**, con pesos muy parecidos."
        )
    else:
        nivel = "Perfil predominante"
        texto = (
            f"Predomina el tipo **{TIPOS[ranking[0]]['nombre']}**, con rasgos "
            f"secundarios del tipo **{TIPOS[ranking[1]]['nombre']}**."
        )
    return nivel, texto


def nivel_compromiso(indice: float) -> str:
    if indice >= 80:
        return "Alto"
    if indice >= 60:
        return "Medio"
    if indice >= 40:
        return "Bajo"
    return "Muy bajo"


# ---------------------------------------------------------------------------
# Gráficos
# ---------------------------------------------------------------------------
def df_resultado(pct: dict) -> pd.DataFrame:
    return pd.DataFrame(
        {
            "Código": ORDEN,
            "Tipo": [f"{TIPOS[t]['emoji']} {TIPOS[t]['nombre']}" for t in ORDEN],
            "Porcentaje": [pct[t] for t in ORDEN],
            "Color": [TIPOS[t]["color"] for t in ORDEN],
        }
    )


def grafico_dona(pct: dict) -> go.Figure:
    df = df_resultado(pct)
    fig = go.Figure(
        go.Pie(
            labels=df["Tipo"],
            values=df["Porcentaje"],
            hole=0.5,
            marker=dict(colors=df["Color"], line=dict(color="white", width=2)),
            textinfo="percent",
            sort=False,
            hovertemplate="%{label}: %{value:.1f} %<extra></extra>",
        )
    )
    fig.update_layout(
        title="Distribución de tu conciencia ambiental (100 %)",
        margin=dict(t=60, b=10, l=10, r=10),
        legend=dict(orientation="h", y=-0.1),
        annotations=[dict(text="100 %", x=0.5, y=0.5, font_size=20, showarrow=False)],
    )
    return fig


def grafico_barras(pct: dict) -> go.Figure:
    df = df_resultado(pct).sort_values("Porcentaje")
    fig = go.Figure(
        go.Bar(
            x=df["Porcentaje"],
            y=df["Tipo"],
            orientation="h",
            marker_color=df["Color"],
            text=[f"{v:.1f} %" for v in df["Porcentaje"]],
            textposition="outside",
            hovertemplate="%{y}: %{x:.1f} %<extra></extra>",
        )
    )
    fig.update_layout(
        title="Porcentaje por tipo",
        xaxis=dict(range=[0, max(100, df["Porcentaje"].max() + 10)], title="%"),
        margin=dict(t=60, b=10, l=10, r=10),
    )
    return fig


def grafico_radar(pct: dict, nombre: str = "Tu perfil") -> go.Figure:
    etiquetas = [TIPOS[t]["nombre"] for t in ORDEN]
    valores = [pct[t] for t in ORDEN]
    fig = go.Figure(
        go.Scatterpolar(
            r=valores + [valores[0]],
            theta=etiquetas + [etiquetas[0]],
            fill="toself",
            name=nombre,
            line_color="#2E7D32",
            fillcolor="rgba(46,125,50,0.35)",
        )
    )
    fig.update_layout(
        title="Mapa radial del perfil",
        polar=dict(radialaxis=dict(visible=True, range=[0, max(60, max(valores) + 10)])),
        showlegend=False,
        margin=dict(t=60, b=30, l=40, r=40),
    )
    return fig


def grafico_indicador(indice: float) -> go.Figure:
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=indice,
            number={"suffix": " %"},
            title={"text": "Índice de compromiso ambiental"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "#1B5E20"},
                "steps": [
                    {"range": [0, 40], "color": "#FFCDD2"},
                    {"range": [40, 60], "color": "#FFE0B2"},
                    {"range": [60, 80], "color": "#FFF9C4"},
                    {"range": [80, 100], "color": "#C8E6C9"},
                ],
            },
        )
    )
    fig.update_layout(margin=dict(t=60, b=10, l=30, r=30), height=300)
    return fig


# ---------------------------------------------------------------------------
# Informe descargable (HTML)
# ---------------------------------------------------------------------------
def lista_html(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def informe_html(res: dict) -> str:
    pct, ranking = res["pct"], res["ranking"]
    dom = TIPOS[ranking[0]]
    filas = "".join(
        f"<tr><td>{TIPOS[t]['emoji']} {TIPOS[t]['nombre']}</td>"
        f"<td style='text-align:center'>{res['conteo'][t]}</td>"
        f"<td style='text-align:center'><b>{pct[t]:.1f} %</b></td></tr>"
        for t in ranking
    )
    figs = (
        grafico_dona(pct).to_html(full_html=False, include_plotlyjs="cdn")
        + grafico_barras(pct).to_html(full_html=False, include_plotlyjs=False)
        + grafico_radar(pct).to_html(full_html=False, include_plotlyjs=False)
    )
    detalle = ""
    for t in ranking:
        d = TIPOS[t]
        detalle += f"""
        <div class="tipo" style="border-left:6px solid {d['color']}">
          <h3>{d['emoji']} {d['nombre']} — {pct[t]:.1f} %</h3>
          <p>{d['descripcion']}</p>
          <p><b>Características:</b></p>{lista_html(d['caracteristicas'])}
          <p><b>Fortalezas:</b></p>{lista_html(d['fortalezas'])}
          <p><b>Aspectos a mejorar:</b></p>{lista_html(d['mejorar'])}
          <p><b>Recomendaciones:</b></p>{lista_html(d['recomendaciones'])}
          <p style="font-size:12px;color:#666">Referencia: {d['referencia']}</p>
        </div>"""
    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<title>Informe de conciencia ambiental - {res['nombre']}</title>
<style>
body {{font-family: Arial, sans-serif; max-width: 960px; margin: 30px auto; color:#222; padding:0 16px}}
h1 {{color:#1B5E20}} table {{border-collapse: collapse; width:100%}}
td, th {{border:1px solid #ccc; padding:8px}} th {{background:#E8F5E9}}
.tipo {{background:#fafafa; padding:10px 16px; margin:14px 0; border-radius:8px}}
.dom {{background:{dom['color']}; color:white; padding:14px 18px; border-radius:10px}}
</style></head><body>
<h1>🌎 Informe de Conciencia Ambiental</h1>
<p><b>Nombre:</b> {res['nombre']} &nbsp; | &nbsp; <b>Edad:</b> {res['edad']} &nbsp; | &nbsp;
<b>Ocupación:</b> {res['ocupacion']} &nbsp; | &nbsp; <b>Fecha:</b> {res['fecha']}</p>
<div class="dom"><h2>Tipo dominante: {dom['emoji']} {dom['nombre']} ({pct[ranking[0]]:.1f} %)</h2>
<p>{res['nivel']} · Índice de compromiso ambiental: {res['indice']:.1f} % ({nivel_compromiso(res['indice'])})</p></div>
<h2>Resultados</h2>
<table><tr><th>Tipo</th><th>Respuestas</th><th>Porcentaje</th></tr>{filas}
<tr><td><b>Total</b></td><td style='text-align:center'>{N_PREG}</td><td style='text-align:center'><b>100 %</b></td></tr></table>
<h2>Gráficos</h2>{figs}
<h2>Características de cada tipo</h2>{detalle}
<p style="font-size:12px;color:#666">Test orientativo con fines educativos; no sustituye a un instrumento psicométrico validado.</p>
</body></html>"""


# ---------------------------------------------------------------------------
# Callbacks
# ---------------------------------------------------------------------------
def ir_a(pagina: str):
    ss.pagina = pagina


def reiniciar_test():
    for i in range(N_PREG):
        ss.pop(f"q{i}", None)
    ss.resultado = None
    ss.semilla = random.randint(1, 10_000_000)
    ss.pagina = "📝 Test"


def enviar_test():
    respuestas = [ss.get(f"q{i}") for i in range(N_PREG)]
    if any(r is None for r in respuestas):
        return
    res = calcular_resultado(respuestas)
    nivel, texto = interpretar(res["pct"], res["ranking"])
    res.update(
        {
            "nombre": (ss.get("nombre") or "Participante").strip(),
            "edad": ss.get("edad") or "-",
            "ocupacion": (ss.get("ocupacion") or "-").strip() or "-",
            "fecha": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
            "respuestas": respuestas,
            "nivel": nivel,
            "texto": texto,
            "indice": round(100 - res["pct"]["APA"], 1),
        }
    )
    ss.resultado = res
    fila = {
        "Fecha": res["fecha"],
        "Nombre": res["nombre"],
        "Edad": res["edad"],
        "Ocupación": res["ocupacion"],
        **{f"{TIPOS[t]['nombre']} (%)": res["pct"][t] for t in ORDEN},
        "Tipo dominante": TIPOS[res["ranking"][0]]["nombre"],
        "Índice de compromiso (%)": res["indice"],
    }
    ss.registro.append(fila)
    ss.pagina = "📊 Resultados"


# ---------------------------------------------------------------------------
# Barra lateral
# ---------------------------------------------------------------------------
with st.sidebar:
    st.title("🌎 Conciencia Ambiental")
    st.radio("Navegación", PAGINAS, key="pagina")
    st.divider()
    st.caption(
        "Test de 20 preguntas de elección única. Cada respuesta suma a uno de los "
        "5 tipos; el resultado se expresa en porcentajes que suman 100 %."
    )
    if ss.resultado:
        dom = TIPOS[ss.resultado["ranking"][0]]
        st.success(f"Último resultado: {dom['emoji']} {dom['nombre']}")

# ---------------------------------------------------------------------------
# Páginas
# ---------------------------------------------------------------------------
pagina = ss.pagina

# ---------------------------- INICIO ---------------------------------------
if pagina == "🏠 Inicio":
    st.title("🌎 Test de Tipos de Conciencia Ambiental")
    st.markdown(
        """
        La **conciencia ambiental** es el conjunto de creencias, valores, emociones y
        conductas que una persona tiene frente al ambiente. No todas las personas la
        viven igual: unas protegen la naturaleza por su valor propio, otras por el
        bienestar humano, otras confían en la tecnología, otras pasan a la acción y
        otras se muestran indiferentes.

        Este test identifica **qué combinación de tipos** describe mejor tu manera de
        relacionarte con el ambiente, expresada en **porcentajes que suman 100 %**.
        """
    )
    cols = st.columns(5)
    for col, t in zip(cols, ORDEN):
        d = TIPOS[t]
        col.markdown(
            f"<div class='tarjeta' style='background:{d['color']}'>"
            f"<h3>{d['emoji']}</h3><p><b>{d['nombre']}</b></p></div>",
            unsafe_allow_html=True,
        )
    st.subheader("¿Cómo funciona?")
    st.markdown(
        f"""
        1. Responde las **{N_PREG} preguntas**; en cada una elige la opción con la que más te identifiques.
        2. Cada opción corresponde a un tipo de conciencia ambiental (el orden de las opciones se mezcla).
        3. Cada respuesta vale **{100 / N_PREG:.0f} %**; al final verás tu perfil en porcentajes.
        4. Revisa tus gráficos, el tipo dominante, sus características y recomendaciones.
        5. Descarga tu informe en HTML o CSV y, si trabajas con un grupo, revisa el **Registro grupal**.
        """
    )
    st.button("Comenzar el test ➜", type="primary", on_click=ir_a, args=("📝 Test",))
    st.info(
        "Test orientativo con fines educativos, basado en las tipologías de Thompson y Barton (1994), "
        "O'Riordan (1981) y Stern (2000). No sustituye a un instrumento psicométrico validado."
    )

# ----------------------------- TEST ----------------------------------------
elif pagina == "📝 Test":
    st.title("📝 Test de conciencia ambiental")
    st.caption("Elige en cada pregunta la opción que mejor te represente. No hay respuestas correctas ni incorrectas.")

    with st.expander("👤 Datos del participante (opcional)", expanded=True):
        c1, c2, c3 = st.columns([2, 1, 2])
        c1.text_input("Nombre", key="nombre", placeholder="Participante")
        c2.number_input("Edad", min_value=5, max_value=100, value=None, step=1, key="edad")
        c3.text_input("Ocupación / grado", key="ocupacion", placeholder="Estudiante, docente…")

    respondidas = sum(ss.get(f"q{i}") is not None for i in range(N_PREG))
    st.progress(respondidas / N_PREG, text=f"Avance: {respondidas} de {N_PREG} preguntas")

    for i, preg in enumerate(PREGUNTAS):
        rng = random.Random(ss.semilla + i)
        claves = ORDEN.copy()
        rng.shuffle(claves)
        st.markdown(f"<div class='pregunta'>{i + 1}. {preg['texto']}</div>", unsafe_allow_html=True)
        st.radio(
            f"Pregunta {i + 1}",
            options=claves,
            format_func=lambda k, p=preg: p["opciones"][k],
            index=None,
            key=f"q{i}",
            label_visibility="collapsed",
        )

    st.divider()
    faltan = [str(i + 1) for i in range(N_PREG) if ss.get(f"q{i}") is None]
    c1, c2 = st.columns([1, 1])
    c1.button(
        "✅ Ver mis resultados",
        type="primary",
        disabled=bool(faltan),
        on_click=enviar_test,
        width="stretch",
    )
    c2.button("🔄 Reiniciar test", on_click=reiniciar_test, width="stretch")
    if faltan:
        st.warning("Faltan responder las preguntas: " + ", ".join(faltan))

# --------------------------- RESULTADOS ------------------------------------
elif pagina == "📊 Resultados":
    res = ss.resultado
    if not res:
        st.title("📊 Resultados")
        st.info("Aún no has completado el test.")
        st.button("Ir al test ➜", type="primary", on_click=ir_a, args=("📝 Test",))
    else:
        pct, ranking = res["pct"], res["ranking"]
        dom, seg = TIPOS[ranking[0]], TIPOS[ranking[1]]
        st.title(f"📊 Resultados de {res['nombre']}")
        st.caption(f"Fecha: {res['fecha']} · Edad: {res['edad']} · Ocupación: {res['ocupacion']}")

        st.markdown(
            f"<div class='tarjeta' style='background:{dom['color']}'>"
            f"<p>Tu tipo de conciencia ambiental dominante es</p>"
            f"<h2>{dom['emoji']} {dom['nombre']} — {pct[ranking[0]]:.1f} %</h2>"
            f"<p>{dom['descripcion']}</p></div>",
            unsafe_allow_html=True,
        )

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Tipo dominante", dom["nombre"], f"{pct[ranking[0]]:.1f} %")
        m2.metric("Segundo tipo", seg["nombre"], f"{pct[ranking[1]]:.1f} %")
        m3.metric("Índice de compromiso", f"{res['indice']:.1f} %", nivel_compromiso(res["indice"]))
        m4.metric("Tipo de perfil", res["nivel"])
        st.markdown(res["texto"])
        st.caption("Índice de compromiso ambiental = 100 % − porcentaje Apático/Indiferente.")

        g1, g2 = st.columns(2)
        g1.plotly_chart(grafico_dona(pct), width="stretch")
        g2.plotly_chart(grafico_barras(pct), width="stretch")
        g3, g4 = st.columns(2)
        g3.plotly_chart(grafico_radar(pct, res["nombre"]), width="stretch")
        g4.plotly_chart(grafico_indicador(res["indice"]), width="stretch")

        st.subheader("📋 Tabla de resultados")
        tabla = pd.DataFrame(
            {
                "Tipo": [f"{TIPOS[t]['emoji']} {TIPOS[t]['nombre']}" for t in ranking],
                "N.º de respuestas": [res["conteo"][t] for t in ranking],
                "Porcentaje (%)": [pct[t] for t in ranking],
            }
        )
        tabla.loc[len(tabla)] = ["Total", N_PREG, round(sum(pct.values()), 1)]
        st.dataframe(tabla, hide_index=True, width="stretch")

        st.subheader(f"{dom['emoji']} Características de tu tipo dominante: {dom['nombre']}")
        a, b, c = st.columns(3)
        a.markdown("**Características**\n\n" + "\n".join(f"- {x}" for x in dom["caracteristicas"]))
        b.markdown("**Fortalezas**\n\n" + "\n".join(f"- {x}" for x in dom["fortalezas"]))
        c.markdown("**Aspectos a mejorar**\n\n" + "\n".join(f"- {x}" for x in dom["mejorar"]))
        st.success("**Recomendaciones para ti**\n\n" + "\n".join(f"- {x}" for x in dom["recomendaciones"]))

        st.subheader("🔎 Tus otros tipos")
        for t in ranking[1:]:
            d = TIPOS[t]
            with st.expander(f"{d['emoji']} {d['nombre']} — {pct[t]:.1f} %"):
                st.markdown(d["descripcion"])
                st.markdown("**Características:**\n" + "\n".join(f"- {x}" for x in d["caracteristicas"]))
                st.markdown("**Recomendaciones:**\n" + "\n".join(f"- {x}" for x in d["recomendaciones"]))

        with st.expander("🧾 Ver mis respuestas"):
            det = pd.DataFrame(
                {
                    "N.º": range(1, N_PREG + 1),
                    "Pregunta": [p["texto"] for p in PREGUNTAS],
                    "Respuesta": [PREGUNTAS[i]["opciones"][r] for i, r in enumerate(res["respuestas"])],
                    "Tipo": [TIPOS[r]["nombre"] for r in res["respuestas"]],
                }
            )
            st.dataframe(det, hide_index=True, width="stretch")

        st.subheader("⬇️ Descargas")
        nombre_arch = "".join(ch for ch in res["nombre"] if ch.isalnum() or ch in " _-").strip().replace(" ", "_") or "participante"
        d1, d2, d3 = st.columns(3)
        d1.download_button(
            "📄 Informe completo (HTML)",
            data=informe_html(res).encode("utf-8"),
            file_name=f"informe_conciencia_ambiental_{nombre_arch}.html",
            mime="text/html",
            width="stretch",
        )
        d2.download_button(
            "📊 Resultados (CSV)",
            data=tabla.to_csv(index=False).encode("utf-8-sig"),
            file_name=f"resultados_{nombre_arch}.csv",
            mime="text/csv",
            width="stretch",
        )
        d3.button("🔄 Hacer el test otra vez", on_click=reiniciar_test, width="stretch")

# ------------------------- TIPOS DE CONCIENCIA -----------------------------
elif pagina == "📚 Tipos de conciencia":
    st.title("📚 Tipos de conciencia ambiental")
    st.markdown("Conoce las características de los cinco tipos que mide este test.")
    for t in ORDEN:
        d = TIPOS[t]
        st.markdown(
            f"<div class='tarjeta' style='background:{d['color']}'>"
            f"<h3>{d['emoji']} {d['nombre']}</h3><p>{d['descripcion']}</p></div>",
            unsafe_allow_html=True,
        )
        a, b, c, e = st.columns(4)
        a.markdown("**Características**\n\n" + "\n".join(f"- {x}" for x in d["caracteristicas"]))
        b.markdown("**Fortalezas**\n\n" + "\n".join(f"- {x}" for x in d["fortalezas"]))
        c.markdown("**Aspectos a mejorar**\n\n" + "\n".join(f"- {x}" for x in d["mejorar"]))
        e.markdown("**Recomendaciones**\n\n" + "\n".join(f"- {x}" for x in d["recomendaciones"]))
        st.caption(f"Referencia: {d['referencia']}")
        st.divider()
    st.subheader("Referencias")
    st.markdown(
        """
        - Chuliá, E. (1995). La conciencia medioambiental de los españoles en los noventa. *ASP Research Paper*, 12(b).
        - Gomera, A. (2008). La conciencia ambiental como herramienta para la educación ambiental. *Universidad de Córdoba*.
        - Naess, A. (1973). The shallow and the deep, long-range ecology movement. *Inquiry*, 16(1–4), 95–100.
        - O'Riordan, T. (1981). *Environmentalism* (2.ª ed.). Pion.
        - Stern, P. C. (2000). Toward a coherent theory of environmentally significant behavior. *Journal of Social Issues*, 56(3), 407–424.
        - Thompson, S. C. G., y Barton, M. A. (1994). Ecocentric and anthropocentric attitudes toward the environment. *Journal of Environmental Psychology*, 14(2), 149–157.
        """
    )

# --------------------------- REGISTRO GRUPAL --------------------------------
elif pagina == "👥 Registro grupal":
    st.title("👥 Registro grupal")
    st.caption(
        "Cada test completado en esta sesión se agrega aquí. Útil para aplicar el test "
        "a varias personas en un mismo equipo (aula, taller, empresa). Descarga el CSV "
        "antes de cerrar la página; puedes volver a cargarlo después para continuar."
    )

    subido = st.file_uploader("Cargar un registro previo (CSV descargado de esta app)", type="csv")
    if subido is not None and ss.get("csv_cargado") != subido.file_id:
        previo = pd.read_csv(subido)
        ss.registro = previo.to_dict("records") + ss.registro
        ss.csv_cargado = subido.file_id
        st.success(f"Se cargaron {len(previo)} registros.")

    if not ss.registro:
        st.info("Todavía no hay resultados registrados en esta sesión.")
    else:
        df = pd.DataFrame(ss.registro)
        cols_pct = [f"{TIPOS[t]['nombre']} (%)" for t in ORDEN]
        st.metric("Personas evaluadas", len(df))
        st.dataframe(df, hide_index=True, width="stretch")

        prom = {t: float(df[f"{TIPOS[t]['nombre']} (%)"].mean()) for t in ORDEN}
        prom = porcentajes_100({t: prom[t] for t in ORDEN}, 100)

        g1, g2 = st.columns(2)
        fig_prom = grafico_dona(prom)
        fig_prom.update_layout(title="Perfil promedio del grupo (100 %)")
        g1.plotly_chart(fig_prom, width="stretch")

        dom_count = df["Tipo dominante"].value_counts().reindex(
            [TIPOS[t]["nombre"] for t in ORDEN], fill_value=0
        )
        fig_dom = px.bar(
            x=dom_count.index,
            y=dom_count.values,
            color=dom_count.index,
            color_discrete_map={TIPOS[t]["nombre"]: TIPOS[t]["color"] for t in ORDEN},
            labels={"x": "Tipo dominante", "y": "N.º de personas"},
            title="Cantidad de personas por tipo dominante",
            text=dom_count.values,
        )
        fig_dom.update_layout(showlegend=False)
        g2.plotly_chart(fig_dom, width="stretch")

        if len(df) > 1:
            largo = df.melt(id_vars=["Nombre"], value_vars=cols_pct, var_name="Tipo", value_name="%")
            largo["Tipo"] = largo["Tipo"].str.replace(" (%)", "", regex=False)
            fig_comp = px.bar(
                largo,
                x="Nombre",
                y="%",
                color="Tipo",
                color_discrete_map={TIPOS[t]["nombre"]: TIPOS[t]["color"] for t in ORDEN},
                title="Comparación de perfiles por persona (cada barra suma 100 %)",
            )
            st.plotly_chart(fig_comp, width="stretch")

        buffer = io.StringIO()
        df.to_csv(buffer, index=False)
        c1, c2 = st.columns(2)
        c1.download_button(
            "⬇️ Descargar registro grupal (CSV)",
            data=buffer.getvalue().encode("utf-8-sig"),
            file_name="registro_grupal_conciencia_ambiental.csv",
            mime="text/csv",
            width="stretch",
        )
        if c2.button("🗑️ Borrar registro de esta sesión", width="stretch"):
            ss.registro = []
            ss.pop("csv_cargado", None)
            st.rerun()

st.markdown("---")
st.caption("🌱 Test de Tipos de Conciencia Ambiental · Herramienta educativa desarrollada con Streamlit.")
