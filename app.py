# region IMPORTACIONES_Y_CONFIGURACION
# Motor web que transforma este script de Python en una aplicación interactiva
import streamlit as st

# Librerías estándar de Python (vienen integradas, no requieren pip install)
import math      # Trigonometría, raíces y constantes escalares
import sqlite3   # Base de datos SQL local en un solo archivo .db
import io        # Manejo de archivos en memoria RAM (bytes/texto) para descargas
import base64    # Codificación del logo institucional para el banner HTML
from pathlib import Path  # Rutas portables del logo (local y Streamlit Cloud)

# Librerías Core (Sílabo PO-IC-02 y Proyecto)
import numpy as np                         # Vectores, matrices y álgebra lineal
import pandas as pd                        # Tablas de datos (DataFrames)
import matplotlib.pyplot as plt            # Gráficos técnicos 2D
import plotly.graph_objects as go          # Modelos y gráficos 3D interactivos
from scipy.spatial import ConvexHull       # Algoritmos geométricos y de cobertura
import sympy as sp                         # Álgebra simbólica (derivadas y ecuaciones)
import openpyxl                            # Lectura y escritura nativa de Excel (.xlsx)
from fpdf import FPDF                      # Generación automática de PDF (paquete fpdf2)

# Librerías Radar de Futuro (Especialidad en Redes y Telecomunicaciones)
import ezdxf                               # Generación de planos CAD (.dxf)
from shapely.geometry import Polygon       # Geometría computacional de coberturas
from anastruct import SystemElements       # Análisis estructural 2D por elementos finitos (soporte de antenas)
from sklearn.linear_model import LinearRegression  # Machine Learning predictivo

# Logo oficial de la UCACUE (se usa en sidebar, banner y favicon)
RUTA_LOGO = Path(__file__).with_name("logo.png")


def _logo_data_uri() -> str:
    """Convierte logo.png en data URI para incrustarlo en el banner HTML."""
    try:
        return "data:image/png;base64," + base64.b64encode(RUTA_LOGO.read_bytes()).decode("ascii")
    except OSError:
        return ""


# Configuración inicial de la pestaña del navegador y uso del ancho completo
st.set_page_config(
    page_title="Ecosistema Python · Redes y Telecomunicaciones | UCACUE",
    page_icon=str(RUTA_LOGO) if RUTA_LOGO.exists() else "📡",
    layout="wide",
    initial_sidebar_state="expanded"
)
# endregion


# region ESTILOS_INSTITUCIONALES
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');

:root {
    --ucacue-red: #C8102E;
    --ucacue-red-dark: #9E0C24;
    --ucacue-red-soft: #FDECEF;
    --ink: #0F172A;
    --muted: #64748B;
    --line: #E6EAF2;
    --card: #FFFFFF;
}

html, body, [class*="css"] {
    font-family: 'Poppins', 'Segoe UI', 'Helvetica Neue', Arial, sans-serif;
}

.stApp {
    background:
        radial-gradient(1100px 500px at 100% -10%, rgba(200, 16, 46, 0.08), transparent 60%),
        radial-gradient(900px 420px at -10% 0%, rgba(15, 23, 42, 0.05), transparent 55%),
        #F5F7FB;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 1.4rem;
    padding-bottom: 3.5rem;
    max-width: 1300px;
}

/* ---------- Sidebar institucional ---------- */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #FFFFFF 0%, #F7F8FC 100%);
    border-right: 1px solid var(--line);
}
section[data-testid="stSidebar"] > div {
    padding-top: 1rem;
}
section[data-testid="stSidebar"] [data-testid="stImage"] img {
    background: #FFFFFF;
    border-radius: 16px;
    padding: 10px 14px;
    box-shadow: 0 8px 22px rgba(15, 23, 42, 0.08);
    border-bottom: 4px solid var(--ucacue-red);
}
.side-brand {
    font-size: 1.32rem;
    font-weight: 800;
    color: var(--ink);
    line-height: 1.2;
    margin: 0.9rem 0 0.15rem 0;
    letter-spacing: -0.02em;
}
.side-brand span { color: var(--ucacue-red); }
.side-sub {
    font-size: 0.8rem;
    font-weight: 600;
    color: var(--muted);
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 0.9rem;
}
section[data-testid="stSidebar"] .stSelectbox label p {
    font-weight: 600;
    color: var(--ink);
    font-size: 0.9rem;
}
section[data-testid="stSidebar"] [data-baseweb="select"] > div {
    border-radius: 12px;
    border-color: var(--line);
    background: #FFFFFF;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
}
section[data-testid="stSidebar"] [data-baseweb="select"] > div:focus-within {
    border-color: var(--ucacue-red);
    box-shadow: 0 0 0 3px rgba(200, 16, 46, 0.12);
}
.side-foot {
    margin-top: 1.5rem;
    padding-top: 0.9rem;
    border-top: 1px solid var(--line);
    font-size: 0.76rem;
    color: var(--muted);
    line-height: 1.55;
}
.side-foot strong { color: var(--ucacue-red); }

/* ---------- Banner principal ---------- */
.hero {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 2rem;
    background: linear-gradient(125deg, #FFFFFF 0%, #FFF7F8 55%, #FDECEF 100%);
    border: 1px solid #F3D6DB;
    border-radius: 22px;
    padding: 1.7rem 2rem;
    margin: 0.2rem 0 1.5rem 0;
    box-shadow: 0 14px 34px rgba(15, 23, 42, 0.07);
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: "";
    position: absolute;
    left: 0; top: 0; bottom: 0;
    width: 7px;
    background: linear-gradient(180deg, var(--ucacue-red), #F43F5E);
}
.hero-copy { flex: 1 1 auto; min-width: 0; }
.hero-tag {
    display: inline-block;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--ucacue-red);
    background: rgba(200, 16, 46, 0.08);
    border: 1px solid rgba(200, 16, 46, 0.16);
    padding: 0.3rem 0.75rem;
    border-radius: 999px;
    margin-bottom: 0.7rem;
}
.hero h1 {
    font-size: 2.05rem;
    line-height: 1.15;
    font-weight: 800;
    color: var(--ink);
    letter-spacing: -0.03em;
    margin: 0 0 0.55rem 0;
    padding: 0;
}
.hero h1 span { color: var(--ucacue-red); }
.hero p {
    color: #475569 !important;
    font-size: 0.97rem;
    line-height: 1.55;
    margin: 0 0 0.9rem 0;
    max-width: 62ch;
}
.hero-pills { display: flex; flex-wrap: wrap; gap: 0.45rem; }
.hero-pills span {
    background: #FFFFFF;
    border: 1px solid var(--line);
    color: #334155;
    font-size: 0.76rem;
    font-weight: 600;
    padding: 0.28rem 0.7rem;
    border-radius: 999px;
}
.hero-logo { flex: 0 0 auto; display: flex; align-items: center; justify-content: center; }
.hero-logo img {
    max-height: 128px;
    width: auto;
    display: block;
    background: #FFFFFF;
    border-radius: 18px;
    padding: 12px 16px;
    box-shadow: 0 8px 22px rgba(15, 23, 42, 0.08);
}
@media (max-width: 900px) {
    .hero { flex-direction: column-reverse; align-items: flex-start; padding: 1.3rem 1.4rem; }
    .hero-logo img { max-height: 88px; }
    .hero h1 { font-size: 1.55rem; }
}

/* ---------- Encabezados ---------- */
.stApp h2 {
    color: var(--ink);
    font-weight: 700;
    letter-spacing: -0.02em;
}
.stApp h2 code {
    background: var(--ucacue-red-soft);
    color: var(--ucacue-red);
    font-weight: 700;
    border-radius: 8px;
    padding: 0.1rem 0.45rem;
    font-size: 0.9em;
}
.stApp h3 {
    color: var(--ink);
    font-weight: 700;
}

/* ---------- Tarjetas de métricas ---------- */
[data-testid="stMetric"] {
    background: var(--card);
    border: 1px solid var(--line);
    border-left: 4px solid var(--ucacue-red);
    border-radius: 14px;
    padding: 14px 18px;
    box-shadow: 0 6px 18px rgba(15, 23, 42, 0.05);
    transition: transform 0.18s ease, box-shadow 0.18s ease;
}
[data-testid="stMetric"]:hover {
    transform: translateY(-2px);
    box-shadow: 0 12px 26px rgba(15, 23, 42, 0.09);
}
[data-testid="stMetricLabel"] p {
    color: var(--muted) !important;
    font-size: 0.74rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}
[data-testid="stMetricValue"] {
    color: var(--ink);
    font-weight: 700;
}

/* ---------- Paneles de código / explicación ---------- */
[data-testid="stExpander"] {
    background: var(--card);
    border: 1px solid var(--line) !important;
    border-radius: 16px !important;
    box-shadow: 0 6px 18px rgba(15, 23, 42, 0.04);
    overflow: hidden;
}
[data-testid="stExpander"] details {
    border: none !important;
}
[data-testid="stExpander"] summary {
    padding: 0.85rem 1.05rem !important;
    font-weight: 600;
    color: var(--ink);
}
[data-testid="stExpander"] summary:hover {
    color: var(--ucacue-red);
}
[data-testid="stAlert"] {
    border-radius: 12px;
}

/* ---------- Botones y descargas ---------- */
.stDownloadButton button, .stFormSubmitButton button, .stButton button {
    border-radius: 10px !important;
    font-weight: 600 !important;
    transition: all 0.18s ease;
}
.stDownloadButton button, .stFormSubmitButton button {
    background: linear-gradient(135deg, var(--ucacue-red), var(--ucacue-red-dark)) !important;
    color: #FFFFFF !important;
    border: none !important;
    padding: 0.55rem 1.15rem !important;
    box-shadow: 0 8px 18px rgba(200, 16, 46, 0.24) !important;
}
.stDownloadButton button p, .stFormSubmitButton button p {
    color: #FFFFFF !important;
}
.stDownloadButton button:hover, .stFormSubmitButton button:hover {
    transform: translateY(-1px);
    box-shadow: 0 12px 22px rgba(200, 16, 46, 0.32) !important;
    filter: brightness(1.05);
}
.stButton button {
    border: 1px solid #F3C4CC !important;
    background: #FFFFFF !important;
    color: var(--ucacue-red) !important;
}
.stButton button p { color: var(--ucacue-red) !important; }
.stButton button:hover {
    background: var(--ucacue-red-soft) !important;
    border-color: var(--ucacue-red) !important;
}

/* ---------- Tablas y gráficos ---------- */
[data-testid="stDataFrame"], [data-testid="stDataEditor"] {
    border-radius: 12px;
    overflow: hidden;
    border: 1px solid var(--line);
}
[data-testid="stPlotlyChart"] {
    background: #FFFFFF;
    border: 1px solid var(--line);
    border-radius: 16px;
    padding: 0.5rem;
    box-shadow: 0 6px 18px rgba(15, 23, 42, 0.04);
}
.stSlider label p, .stNumberInput label p, .stTextInput label p, .stTextArea label p,
.stSelectbox label p, .stRadio label p, .stCheckbox label p {
    font-weight: 600;
    color: #334155;
}
</style>
""",
    unsafe_allow_html=True
)
# endregion


# region FUNCION_TRANSPARENCIA_DOCENTE
def mostrar_motor(que_hace: str, procedimiento: str, codigo: str, latex: str = None):
    """Abre la 'caja negra' mostrando explicación, fórmula y código real ejecutado."""
    st.divider()
    with st.expander("🔍 ¿Qué está haciendo Python internamente? (Ver proceso y código)", expanded=True):
        st.markdown(f"**Rol de la librería:** {que_hace}")
        if latex:
            st.latex(latex)
        st.info(f"**Proceso paso a paso:** {procedimiento}")
        st.markdown("**Código ejecutado:**")
        st.code(codigo, language="python")


def embellecer_ejes(ax, titulo: str = None):
    """Aplica un estilo visual uniforme a los ejes de Matplotlib."""
    ax.set_facecolor("#FFFFFF")
    ax.set_axisbelow(True)
    ax.grid(True, linestyle="--", alpha=0.35)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#CBD5E1")
    ax.spines["bottom"].set_color("#CBD5E1")
    ax.tick_params(colors="#64748B", labelsize=9)
    ax.xaxis.label.set_color("#334155")
    ax.yaxis.label.set_color("#334155")
    if titulo:
        ax.set_title(titulo, loc="left", fontsize=11, fontweight="bold", color="#0F172A", pad=10)
# endregion


# region MENU_LATERAL
if RUTA_LOGO.exists():
    st.sidebar.image(str(RUTA_LOGO), width=230)
st.sidebar.markdown('<div class="side-brand">Ecosistema <span>Python</span></div>', unsafe_allow_html=True)
st.sidebar.markdown('<div class="side-sub">Redes y Telecomunicaciones</div>', unsafe_allow_html=True)
st.sidebar.markdown("Seleccione una librería en orden progresivo (todas son 100% editables):")

# Menú progresivo con las 15 librerías exactas, cerrando con Streamlit en el puesto 15
OPCIONES_MODULO = [
    "1. math (Fasores I/Q)",
    "2. numpy (Balance de tráfico)",
    "3. pandas (Drive test de cobertura)",
    "4. matplotlib (Señal y espectro)",
    "5. plotly (Cobertura inalámbrica 3D)",
    "6. scipy (Área de cobertura)",
    "7. sympy (Optimización de throughput)",
    "8. openpyxl (Presupuesto de red)",
    "9. sqlite3 (Pruebas de latencia)",
    "10. fpdf2 (Informe de enlace PDF)",
    "11. ezdxf (Rack CAD automático)",
    "12. shapely (Cobertura garantizada)",
    "13. anastruct (Soporte de antenas 2D)",
    "14. scikit-learn (Predicción de throughput)",
    "15. streamlit (Panel de red)"
]
modulo = st.sidebar.selectbox("Módulo activo:", OPCIONES_MODULO)
num_modulo = OPCIONES_MODULO.index(modulo) + 1
st.sidebar.progress(num_modulo / len(OPCIONES_MODULO))
st.sidebar.caption(f"Módulo {num_modulo} de {len(OPCIONES_MODULO)}")
st.sidebar.markdown(
    '<div class="side-foot"><strong>UCACUE</strong> · Universidad Católica de Cuenca<br>'
    'Programación 2 · Redes y Telecomunicaciones</div>',
    unsafe_allow_html=True
)
# endregion


# region BANNER_INSTITUCIONAL
_logo_uri = _logo_data_uri()
_logo_html = f'<div class="hero-logo"><img src="{_logo_uri}" alt="Logo UCACUE"></div>' if _logo_uri else ""

st.markdown(
    f"""
<div class="hero">
    <div class="hero-copy">
        <span class="hero-tag">Universidad Católica de Cuenca · UCACUE</span>
        <h1>Ecosistema Python <span>para Redes y Telecomunicaciones</span></h1>
        <p>15 librerías, 15 aplicaciones reales: del fasor I/Q a la cobertura inalámbrica, con tablas editables, gráficos interactivos y descargas listas para usar.</p>
        <div class="hero-pills">
            <span>15 módulos progresivos</span>
            <span>100 % editable</span>
            <span>Python + Streamlit</span>
        </div>
    </div>
    {_logo_html}
</div>
""",
    unsafe_allow_html=True
)
# endregion


# region MODULO_1_MATH
if modulo == "1. math (Fasores I/Q)":
    st.header("1. `math`: Descomposición Fasorial I/Q de una Señal")
    st.markdown("Edite la amplitud de la señal portadora y su ángulo de fase.")

    col1, col2 = st.columns(2)
    A = col1.number_input("Amplitud de la señal A (V):", min_value=0.1, value=5.0, step=0.5)
    angulo_deg = col2.slider("Ángulo de fase θ (°):", min_value=0, max_value=90, value=35)

    # Python exige radianes en funciones trigonométricas
    angulo_rad = math.radians(angulo_deg)
    I = A * math.cos(angulo_rad)
    Q = A * math.sin(angulo_rad)

    m1, m2, m3 = st.columns(3)
    m1.metric("Componente en fase (I)", f"{I:.2f} V")
    m2.metric("Componente en cuadratura (Q)", f"{Q:.2f} V")
    m3.metric("Verificación √(I² + Q²)", f"{math.hypot(I, Q):.2f} V")

    mostrar_motor(
        que_hace="Convierte ángulos a radianes y evalúa funciones trigonométricas y geométricas escalares con precisión exacta.",
        latex=rf"I = {A:.2f}\cos({angulo_deg}^\circ) = {I:.2f}\text{{ V}} \quad | \quad Q = {A:.2f}\sin({angulo_deg}^\circ) = {Q:.2f}\text{{ V}}",
        procedimiento=f"1) Convierte {angulo_deg}° a {angulo_rad:.4f} rad. 2) Calcula I y Q multiplicando A={A} V por coseno y seno. 3) Verifica la magnitud del fasor con math.hypot().",
        codigo=f"""import math
angulo_rad = math.radians({angulo_deg})
I = {A} * math.cos(angulo_rad)
Q = {A} * math.sin(angulo_rad)
magnitud = math.hypot(I, Q)"""
    )
# endregion


# region MODULO_2_NUMPY
elif modulo == "2. numpy (Balance de tráfico)":
    st.header("2. `numpy`: Balance de Tráfico en una Red ($A \\cdot x = b$)")
    st.markdown("Edite directamente los coeficientes de la matriz $A$ y el vector de demandas $b$:")

    # Tabla editable que combina la matriz A (3x3) y el vector de demanda b (3x1)
    df_sistema = pd.DataFrame({
        "Coef. F1": [2.0, 1.0, 1.0],
        "Coef. F2": [1.0, -3.0, 1.0],
        "Coef. F3": [-1.0, 2.0, 1.0],
        "Demanda b (Mbps)": [10.0, 5.0, 12.0]
    }, index=["Ecuación 1", "Ecuación 2", "Ecuación 3"])

    df_edit = st.data_editor(df_sistema, width="stretch")

    # Extraemos A y b como arreglos de NumPy
    A_mat = df_edit[["Coef. F1", "Coef. F2", "Coef. F3"]].to_numpy(dtype=float)
    b_vec = df_edit["Demanda b (Mbps)"].to_numpy(dtype=float)

    try:
        flujos = np.linalg.solve(A_mat, b_vec)
        det_A = np.linalg.det(A_mat)

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Flujo F1", f"{flujos[0]:.2f} Mbps")
        c2.metric("Flujo F2", f"{flujos[1]:.2f} Mbps")
        c3.metric("Flujo F3", f"{flujos[2]:.2f} Mbps")
        c4.metric("Determinante det(A)", f"{det_A:.2f}")

        mostrar_motor(
            que_hace="Almacena matrices en memoria contigua (C) y resuelve sistemas lineales sin despejar ecuaciones a mano.",
            procedimiento=f"Verifica que det(A) = {det_A:.2f} ≠ 0 y aplica descomposición LU (np.linalg.solve) para hallar los flujos [F1, F2, F3] en Mbps.",
            codigo=f"""import numpy as np
A = np.array({np.round(A_mat, 2).tolist()})
b = np.array({np.round(b_vec, 2).tolist()})
flujos = np.linalg.solve(A, b)"""
        )
    except np.linalg.LinAlgError:
        st.error("Matriz singular (det(A) = 0): el sistema no tiene solución única. Modifique algún coeficiente.")
# endregion


# region MODULO_3_PANDAS
elif modulo == "3. pandas (Drive test de cobertura)":
    st.header("3. `pandas`: Análisis de Cobertura en un Drive Test")
    st.markdown("Edite los niveles RSRP, agregue nuevos puntos con `+` y mueva el umbral mínimo de cobertura:")

    rsrp_min = st.slider("RSRP mínimo de cobertura (dBm):", -110, -70, -90, 1)

    df_base = pd.DataFrame({
        "Punto": ["P1", "P2", "P3", "P4", "P5"],
        "Este_X": [720100.0, 720120.0, 720140.0, 720110.0, 720135.0],
        "Norte_Y": [9680200.0, 9680215.0, 9680205.0, 9680240.0, 9680230.0],
        "RSRP (dBm)": [-78.4, -95.7, -72.1, -101.5, -84.8]
    })
    df_edit = st.data_editor(df_base, num_rows="dynamic", width="stretch")
    df = df_edit.dropna(subset=["RSRP (dBm)"]).copy()

    # Operaciones vectorizadas sobre toda la columna sin bucles for
    df["Margen_dB"] = df["RSRP (dBm)"] - rsrp_min
    df["Estado"] = df["Margen_dB"].apply(lambda v: "COBERTURA" if v >= 0 else "SIN COBERTURA")

    st.subheader("Resultado clasificado automáticamente")
    st.dataframe(df, width="stretch")

    n_cobertura = int((df["Margen_dB"] >= 0).sum())
    n_sin_cobertura = int((df["Margen_dB"] < 0).sum())
    c1, c2 = st.columns(2)
    c1.metric("Puntos con COBERTURA", f"{n_cobertura} de {len(df)}")
    c2.metric("Puntos SIN COBERTURA", f"{n_sin_cobertura} de {len(df)}")

    mostrar_motor(
        que_hace="Manipula tablas completas (DataFrames) aplicando cálculos y filtros sobre miles de filas sin escribir bucles.",
        procedimiento=f"Resta el umbral ({rsrp_min} dBm) a los {len(df)} puntos RSRP editados, clasifica COBERTURA/SIN COBERTURA y contabiliza cada grupo.",
        codigo=f"""import pandas as pd
df["Margen_dB"] = df["RSRP (dBm)"] - ({rsrp_min})
df["Estado"] = df["Margen_dB"].apply(lambda v: "COBERTURA" if v >= 0 else "SIN COBERTURA")
solo_cobertura = df[df["Margen_dB"] >= 0]"""
    )
# endregion


# region MODULO_4_MATPLOTLIB
elif modulo == "4. matplotlib (Señal y espectro)":
    st.header("4. `matplotlib`: Onda AM en el Tiempo y su Espectro en Frecuencia")

    c1, c2, c3, c4 = st.columns(4)
    fc_mhz = c1.slider("Portadora f_c (MHz):", 5.0, 20.0, 10.0, 1.0)
    fm_mhz = c2.slider("Moduladora f_m (MHz):", 0.2, 4.0, 1.0, 0.1)
    m_idx = c3.slider("Índice de modulación m:", 0.0, 1.0, 0.5, 0.05)
    escala_db = c4.checkbox("Espectro en escala dB", value=False)

    N = 8192
    # Resolución en frecuencia = f_m / 10 para que portadora y bandas laterales caigan en bins exactos
    res_mhz = fm_mhz / 10.0
    fc_mhz_eff = round(fc_mhz / res_mhz) * res_mhz
    T = 1.0 / (res_mhz * 1e6)          # Duración total de la captura (s)
    fs = N / T                          # Frecuencia de muestreo (Hz)
    t = np.arange(N) / fs

    # Señal AM: portadora modulada en amplitud por un tono
    x_am = (1 + m_idx * np.cos(2 * np.pi * fm_mhz * 1e6 * t)) * np.sin(2 * np.pi * fc_mhz_eff * 1e6 * t)

    freqs_mhz = np.fft.rfftfreq(N, d=1.0 / fs) / 1e6
    amplitud = (2.0 / N) * np.abs(np.fft.rfft(x_am))

    t_us = t * 1e6
    ventana = t_us <= (2.0 / fm_mhz)     # Mostrar 2 periodos de la moduladora
    if escala_db:
        y_esp = 20 * np.log10(amplitud / amplitud.max() + 1e-12)
        ylabel_esp = "Amplitud relativa (dB)"
    else:
        y_esp = amplitud
        ylabel_esp = "Amplitud (V)"

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8.4, 5.4))
    fig.patch.set_facecolor("#FFFFFF")
    ax1.plot(t_us[ventana], x_am[ventana], color="#1D4ED8", linewidth=1.5)
    ax1.set_xlabel("Tiempo (µs)")
    ax1.set_ylabel("Señal AM (V)")
    embellecer_ejes(ax1, "Señal AM en el dominio del tiempo")

    margen_f = max(3 * fm_mhz, 0.1 * fc_mhz)
    ax2.plot(freqs_mhz, y_esp, color="#C8102E", linewidth=1.5)
    ax2.set_xlim(max(0.0, fc_mhz_eff - margen_f), fc_mhz_eff + margen_f)
    ax2.set_xlabel("Frecuencia (MHz)")
    ax2.set_ylabel(ylabel_esp)
    embellecer_ejes(ax2, "Espectro de amplitud (FFT)")

    plt.tight_layout()
    st.pyplot(fig)

    mostrar_motor(
        que_hace="Construye gráficos técnicos 2D con subejes y control total sobre estilos, además de calcular la FFT con NumPy para el espectro.",
        latex=rf"x(t) = \left[1 + {m_idx:.2f}\cos(2\pi \cdot {fm_mhz:.2f}\,t)\right]\sin(2\pi \cdot {fc_mhz:.2f}\,t) \quad | \quad BW = 2f_m = {2*fm_mhz:.2f}\text{{ MHz}}",
        procedimiento=f"Evalúa {N} muestras de una señal AM con f_c={fc_mhz} MHz, f_m={fm_mhz} MHz y m={m_idx}. Calcula la FFT, grafica 2 periodos en tiempo y el espectro centrado en la portadora (escala dB = {escala_db}).",
        codigo=f"""import numpy as np, matplotlib.pyplot as plt
t = np.arange({N}) / fs
x_am = (1 + {m_idx} * np.cos(2*np.pi*{fm_mhz}e6*t)) * np.sin(2*np.pi*{fc_mhz}e6*t)
espectro = (2/{N}) * np.abs(np.fft.rfft(x_am))
freqs_mhz = np.fft.rfftfreq({N}, d=1/fs) / 1e6
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 5))
ax1.plot(t*1e6, x_am)       # Dominio del tiempo
ax2.plot(freqs_mhz, espectro)  # Dominio de la frecuencia"""
    )
# endregion


# region MODULO_5_PLOTLY
elif modulo == "5. plotly (Cobertura inalámbrica 3D)":
    st.header("5. `plotly`: Mapa 3D Interactivo de Cobertura Inalámbrica (RSSI)")

    c1, c2, c3, c4 = st.columns(4)
    lado = c1.slider("Extensión del área (m):", 20, 100, 50, 10)
    potencia_ap = c2.number_input("Potencia del AP (dBm):", min_value=0, max_value=30, value=20, step=1)
    n_exp = c3.slider("Exponente de pérdida n:", 2.0, 4.5, 3.0, 0.1)
    paleta = c4.selectbox("Paleta de cobertura:", ["Earth", "Viridis", "Cividis", "Portland"])

    x = np.linspace(0, lado, 30)
    y = np.linspace(0, lado, 30)
    X, Y = np.meshgrid(x, y)

    # Modelo log-distancia con el AP en el centro del área
    dist = np.sqrt((X - lado / 2) ** 2 + (Y - lado / 2) ** 2)
    dist = np.maximum(dist, 1.0)
    PL0 = 40.0  # Pérdida de referencia a 1 m (dB)
    RSSI = potencia_ap - (PL0 + 10 * n_exp * np.log10(dist))

    fig = go.Figure(data=[go.Surface(z=RSSI, x=X, y=Y, colorscale=paleta)])
    fig.update_layout(
        height=460,
        scene=dict(xaxis_title="X (m)", yaxis_title="Y (m)", zaxis_title="RSSI (dBm)")
    )
    st.plotly_chart(fig, width="stretch")

    mostrar_motor(
        que_hace="Renderiza superficies 3D interactivas en el navegador usando WebGL para rotar, hacer zoom e inspeccionar niveles de señal.",
        latex=rf"\text{{RSSI}}(d) = {potencia_ap}\text{{ dBm}} - \left(40 + 10 \cdot {n_exp:.1f} \cdot \log_{{10}}(d)\right)",
        procedimiento=f"Genera una malla de {lado}x{lado} m (900 vértices) con el AP en el centro, calcula la distancia a cada punto y aplica el modelo log-distancia con n={n_exp} y paleta '{paleta}'.",
        codigo=f"""import plotly.graph_objects as go
X, Y = np.meshgrid(np.linspace(0, {lado}, 30), np.linspace(0, {lado}, 30))
dist = np.maximum(np.sqrt((X - {lado}/2)**2 + (Y - {lado}/2)**2), 1.0)
RSSI = {potencia_ap} - (40 + 10 * {n_exp} * np.log10(dist))
fig = go.Figure(data=[go.Surface(z=RSSI, x=X, y=Y, colorscale="{paleta}")])"""
    )
# endregion


# region MODULO_6_SCIPY
elif modulo == "6. scipy (Área de cobertura)":
    st.header("6. `scipy`: Área de Cobertura de una Red de Nodos (Envolvente Convexa)")
    st.markdown("Edite las coordenadas de los nodos sensores, agregue filas con `+` o elimine puntos para recalcular la región cubierta:")

    df_inicial = pd.DataFrame({
        "X (m)": [0.0, 18.0, 22.0, 10.0, 1.0, 9.0],
        "Y (m)": [0.0, 2.0, 15.0, 20.0, 14.0, 8.0]
    })
    df_editado = st.data_editor(df_inicial, num_rows="dynamic", width="stretch")
    nodos = df_editado.dropna().to_numpy(dtype=float)

    if len(nodos) >= 3:
        try:
            hull = ConvexHull(nodos)
            c1, c2 = st.columns(2)
            c1.metric("Área de cobertura", f"{hull.volume:.2f} m²")
            c2.metric("Perímetro de la envolvente", f"{hull.area:.2f} m")

            fig, ax = plt.subplots(figsize=(6.4, 3.6))
            fig.patch.set_facecolor("#FFFFFF")
            ax.fill(nodos[hull.vertices, 0], nodos[hull.vertices, 1], color="#C8102E", alpha=0.08)
            ax.plot(nodos[:, 0], nodos[:, 1], "o", color="#1D4ED8", markersize=7, label="Nodos / puntos de cobertura")
            for simplex in hull.simplices:
                ax.plot(nodos[simplex, 0], nodos[simplex, 1], "-", color="#C8102E", linewidth=2)
            ax.set_aspect("equal")
            embellecer_ejes(ax, "Región de cobertura (envolvente convexa)")
            ax.legend(frameon=False, fontsize=9)
            st.pyplot(fig)

            mostrar_motor(
                que_hace="Envuelve dinámicamente cualquier nube de puntos editada por el usuario (descartando nodos interiores).",
                procedimiento=f"Recibe {len(nodos)} nodos desde la tabla editable, construye el polígono convexo y extrae área ({hull.volume:.2f} m²) y perímetro ({hull.area:.2f} m).",
                codigo=f"""from scipy.spatial import ConvexHull
nodos = df_editado.dropna().to_numpy()  # {len(nodos)} nodos activos
hull = ConvexHull(nodos)
area, perimetro = hull.volume, hull.area"""
            )
        except Exception as e:
            st.error(f"No se pudo formar un polígono válido (verifique que los nodos no sean colineales): {e}")
    else:
        st.warning("Ingrese al menos 3 nodos no colineales para formar la región de cobertura.")
# endregion


# region MODULO_7_SYMPY
elif modulo == "7. sympy (Optimización de throughput)":
    st.header("7. `sympy`: Optimización Simbólica del Throughput de una Celda ($R(x)$)")
    st.markdown("Escriba cualquier modelo de throughput en función de `x` (usuarios activos; puede usar `w` = tasa por usuario y `L` = capacidad máxima de usuarios). Use `**` para potencias.")

    expr_texto = st.text_input(
        "Modelo de throughput R(x):",
        value="w * x * (1 - x / L)"
    )

    try:
        x, w, L = sp.symbols("x w L")
        R_x = sp.sympify(expr_texto, locals={"x": x, "w": w, "L": L})
        dR_dx = sp.diff(R_x, x)
        raices = sp.solve(dR_dx, x)

        st.write("**Throughput ingresado $R(x)$:**"); st.latex(sp.latex(R_x))
        st.write("**Derivada exacta — Sensibilidad $dR/dx$:**"); st.latex(sp.latex(dR_dx))
        st.write("**Puntos de Throughput Máximo ($dR/dx = 0$):**")
        if raices:
            st.latex(" , \\quad ".join([f"x = {sp.latex(r)}" for r in raices]))
        else:
            st.info("No existen puntos críticos reales donde dR/dx = 0.")

        mostrar_motor(
            que_hace="Interpreta texto algebraico con sp.sympify(), deriva simbólicamente y despeja raíces exactas.",
            procedimiento=f"1) Parsea '{expr_texto}'. 2) Deriva respecto a x. 3) Resuelve dR/dx = 0 encontrando {len(raices)} solución(es) de usuarios que maximizan el throughput.",
            codigo=f"""import sympy as sp
x, w, L = sp.symbols("x w L")
R_x = sp.sympify("{expr_texto}")
dR_dx = sp.diff(R_x, x)
x_optimo = sp.solve(dR_dx, x)"""
        )
    except Exception as e:
        st.error(f"Error de sintaxis en la ecuación (recuerde usar `*` para multiplicar, ej. `2*x**2`): {e}")
# endregion


# region MODULO_8_OPENPYXL
elif modulo == "8. openpyxl (Presupuesto de red)":
    st.header("8. `openpyxl`: Generador Automático de Planilla de Presupuesto de Red (.xlsx)")
    st.markdown("Edite insumos, cantidades o precios y agregue filas con `+`; el Excel se generará con fórmulas reales:")

    df_presup = pd.DataFrame({
        "Insumo": ["Cable UTP Cat 6 (m)", "Fibra óptica drop (m)", "Conector RJ45 (unid.)"],
        "Cantidad": [12, 8, 48],
        "Longitud/Unid. (m)": [35.0, 45.0, 1.0],
        "Precio Unit ($)": [0.45, 0.60, 0.35]
    })
    df_p_edit = st.data_editor(df_presup, num_rows="dynamic", width="stretch").dropna()

    # Construimos el archivo Excel con fórmulas dinámicas por fila
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "PresupuestoRed"
    ws.append(["Insumo", "Cantidad", "Longitud/Unid. (m)", "Precio Unit ($)", "Subtotal ($)"])

    total_est = 0.0
    for idx, row in enumerate(df_p_edit.itertuples(index=False), start=2):
        ws.append([row[0], float(row[1]), float(row[2]), float(row[3]), f"=B{idx}*C{idx}*D{idx}"])
        total_est += float(row[1]) * float(row[2]) * float(row[3])

    ultima_fila = len(df_p_edit) + 1
    ws.append(["TOTAL GENERAL", "", "", "", f"=SUM(E2:E{ultima_fila})"])

    buffer_excel = io.BytesIO()
    wb.save(buffer_excel)
    buffer_excel.seek(0)

    st.metric("Total estimado de la planilla", f"${total_est:,.2f}")
    st.download_button(
        "Descargar Planilla Excel (.xlsx)",
        data=buffer_excel,
        file_name="presupuesto_red.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

    mostrar_motor(
        que_hace="Construye un libro Excel nativo (.xlsx) inyectando fórmulas dinámicas que Excel recalcula al abrirse.",
        procedimiento=f"Recorre los {len(df_p_edit)} insumos editados, escribe '=B*C*D' en cada fila y agrega '=SUM(E2:E{ultima_fila})' al final.",
        codigo=f"""import openpyxl
wb = openpyxl.Workbook(); ws = wb.active
# Por cada insumo se inserta la fórmula =B{{fila}}*C{{fila}}*D{{fila}}
ws.append(["TOTAL GENERAL", "", "", "", "=SUM(E2:E{ultima_fila})"])"""
    )
# endregion


# region MODULO_9_SQLITE3
elif modulo == "9. sqlite3 (Pruebas de latencia)":
    st.header("9. `sqlite3`: Registro Persistente de Pruebas de Latencia")

    conn = sqlite3.connect("monitoreo_red.db")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS mediciones (id INTEGER PRIMARY KEY AUTOINCREMENT, enlace TEXT, latencia_ms REAL)")

    umbral = st.slider("Latencia máxima permitida - SLA (ms):", 5.0, 100.0, 20.0, 1.0)

    with st.form("form_medicion"):
        c1, c2 = st.columns(2)
        enlace = c1.text_input("Enlace / Nodo:", "Enlace Norte-Sur")
        latencia = c2.number_input("Latencia medida (ms):", min_value=0.5, value=15.5, step=0.5)
        if st.form_submit_button("Guardar en Base de Datos"):
            cursor.execute("INSERT INTO mediciones (enlace, latencia_ms) VALUES (?, ?)", (enlace, latencia))
            conn.commit()
            st.success("Guardado en monitoreo_red.db")

    df_db = pd.read_sql_query("SELECT * FROM mediciones", conn)
    df_fallas = pd.read_sql_query("SELECT * FROM mediciones WHERE latencia_ms > ?", conn, params=(umbral,))

    if st.button("Vaciar tabla de pruebas"):
        cursor.execute("DELETE FROM mediciones")
        conn.commit()
        st.rerun()

    conn.close()

    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Todos los registros")
        st.dataframe(df_db, width="stretch")
    with c2:
        st.subheader(f"Incumplen SLA (> {umbral} ms)")
        st.dataframe(df_fallas, width="stretch")

    mostrar_motor(
        que_hace="Almacena registros permanentes en un archivo local .db y ejecuta consultas SQL de filtrado en tiempo real.",
        procedimiento=f"Inserta nuevas mediciones en 'monitoreo_red.db' y filtra con 'WHERE latencia_ms > {umbral}' ({len(df_fallas)} enlaces fuera de SLA).",
        codigo=f"""import sqlite3
conn = sqlite3.connect("monitoreo_red.db")
cursor = conn.cursor()
cursor.execute("SELECT * FROM mediciones WHERE latencia_ms > ?", ({umbral},))"""
    )
# endregion


# region MODULO_10_FPDF2
elif modulo == "10. fpdf2 (Informe de enlace PDF)":
    st.header("10. `fpdf2`: Emisión de Informe Técnico de Enlace Inalámbrico (.pdf)")

    c1, c2 = st.columns(2)
    proyecto = c1.text_input("Nombre del Proyecto/Enlace:", "Enlace Punto a Punto UCACUE - Cerro")
    autor = c2.text_input("Responsable técnico:", "Ing. Estudiante de Telecomunicaciones")

    c3, c4 = st.columns(2)
    d_km = c3.number_input("Distancia del enlace d (km):", min_value=0.1, value=5.0, step=0.5)
    f_ghz = c4.number_input("Frecuencia de operación f (GHz):", min_value=0.5, value=5.8, step=0.1)

    c5, c6 = st.columns(2)
    ptx = c5.number_input("Potencia de transmisión Ptx (dBm):", min_value=0, max_value=40, value=20, step=1)
    g_ant = c6.number_input("Ganancia por antena G (dBi):", min_value=0.0, max_value=40.0, value=15.0, step=1.0)

    notas = st.text_area("Observaciones técnicas para el informe:", "Enlace verificado con línea de vista despejada y margen de desvanecimiento aceptable.")

    # Pérdida por espacio libre (dB), potencia recibida (dBm) y 60% de la primera zona de Fresnel (m)
    fspl = 92.45 + 20 * math.log10(d_km * f_ghz)
    prx = ptx + 2 * g_ant - fspl
    fresnel = 8.656 * math.sqrt(d_km / f_ghz)

    m1, m2, m3 = st.columns(3)
    m1.metric("Pérdida por espacio libre (FSPL)", f"{fspl:.2f} dB")
    m2.metric("Potencia recibida (Prx)", f"{prx:.2f} dBm")
    m3.metric("Radio de Fresnel (60%)", f"{fresnel:.2f} m")

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 10, "INFORME TECNICO DE ENLACE INALAMBRICO", new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.ln(4)
    pdf.set_font("Helvetica", "", 11)
    pdf.cell(0, 8, f"Proyecto: {proyecto}", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, f"Responsable: {autor}", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, f"Distancia (d): {d_km:.2f} km | Frecuencia (f): {f_ghz:.2f} GHz", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, f"Potencia TX: {ptx:.1f} dBm | Ganancia por antena: {g_ant:.1f} dBi", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, f"Perdida por espacio libre (FSPL): {fspl:.2f} dB", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, f"Potencia recibida (Prx): {prx:.2f} dBm", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, f"Radio de Fresnel (60%): {fresnel:.2f} m", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)
    pdf.multi_cell(0, 7, f"Observaciones: {notas}")

    st.download_button(
        "Descargar Informe (.pdf)",
        data=bytes(pdf.output()),
        file_name="informe_enlace.pdf",
        mime="application/pdf"
    )

    mostrar_motor(
        que_hace="Maqueta y compila un documento PDF vectorial desde cero (encabezados, celdas, párrafos multilínea).",
        latex=rf"\text{{FSPL}} = 92.45 + 20\log_{{10}}(d \cdot f) = {fspl:.2f}\text{{ dB}} \quad | \quad P_{{rx}} = P_{{tx}} + 2G - \text{{FSPL}} = {prx:.2f}\text{{ dBm}}",
        procedimiento=f"Compila los datos editados del enlace '{proyecto}' (d={d_km} km, f={f_ghz} GHz, FSPL={fspl:.2f} dB, Prx={prx:.2f} dBm, Fresnel={fresnel:.2f} m) y los exporta en bytes.",
        codigo=f"""from fpdf import FPDF
pdf = FPDF(); pdf.add_page()
pdf.set_font("Helvetica", "B", 14)
pdf.cell(0, 10, "INFORME TECNICO DE ENLACE INALAMBRICO", new_x="LMARGIN", new_y="NEXT", align="C")
pdf.cell(0, 8, "Potencia recibida (Prx): {prx:.2f} dBm", new_x="LMARGIN", new_y="NEXT")"""
    )
# endregion


# region MODULO_11_EZDXF
elif modulo == "11. ezdxf (Rack CAD automático)":
    st.header("11. `ezdxf`: Dibujo Automático de un Rack de Telecomunicaciones (.dxf)")

    c1, c2, c3, c4 = st.columns(4)
    B = c1.number_input("Ancho del rack B (m):", min_value=0.4, value=0.6, step=0.05)
    H_rack = c2.number_input("Alto del rack H (m):", min_value=1.0, value=2.0, step=0.1)
    sw_b = c3.number_input("Ancho del switch (m):", min_value=0.2, max_value=0.6, value=0.48, step=0.02)
    sw_h = c4.number_input("Alto del switch (m):", min_value=0.05, max_value=0.5, value=0.088, step=0.01)

    doc = ezdxf.new("R2010")
    msp = doc.modelspace()
    msp.add_lwpolyline([(0, 0), (B, 0), (B, H_rack), (0, H_rack)], close=True)
    cx, cy = B / 2, H_rack / 2
    msp.add_lwpolyline([
        (cx - sw_b / 2, cy - sw_h / 2),
        (cx + sw_b / 2, cy - sw_h / 2),
        (cx + sw_b / 2, cy + sw_h / 2),
        (cx - sw_b / 2, cy + sw_h / 2)
    ], close=True)

    # Vista previa rápida en Matplotlib para validar antes de descargar
    fig, ax = plt.subplots(figsize=(5.4, 3.8))
    fig.patch.set_facecolor("#FFFFFF")
    ax.plot([0, B, B, 0, 0], [0, 0, H_rack, H_rack, 0], color="#1D4ED8", linewidth=2.2, label="Rack")
    ax.plot([cx-sw_b/2, cx+sw_b/2, cx+sw_b/2, cx-sw_b/2, cx-sw_b/2],
            [cy-sw_h/2, cy-sw_h/2, cy+sw_h/2, cy+sw_h/2, cy-sw_h/2], color="#C8102E", linewidth=2.2, label="Switch")
    ax.set_aspect("equal")
    embellecer_ejes(ax, "Vista frontal del rack (m)")
    ax.legend(frameon=False, fontsize=9)
    st.pyplot(fig)

    stream = io.StringIO(); doc.write(stream)
    st.download_button(
        "Descargar Plano CAD (.dxf)",
        data=stream.getvalue().encode("utf-8"),
        file_name="rack_telecom.dxf",
        mime="application/dxf"
    )

    mostrar_motor(
        que_hace="Escribe entidades vectoriales (polilíneas cerradas) en formato DXF compatible con AutoCAD y software de planos de telecomunicaciones.",
        procedimiento=f"Traza el rack de {B}x{H_rack} m y centra el switch de {sw_b}x{sw_h} m en ({cx:.2f}, {cy:.2f}).",
        codigo=f"""import ezdxf
doc = ezdxf.new("R2010"); msp = doc.modelspace()
msp.add_lwpolyline([(0, 0), ({B}, 0), ({B}, {H_rack}), (0, {H_rack})], close=True)"""
    )
# endregion


# region MODULO_12_SHAPELY
elif modulo == "12. shapely (Cobertura garantizada)":
    st.header("12. `shapely`: Cobertura Garantizada de una Celda (Margen de Desvanecimiento)")
    st.markdown("Edite los vértices del polígono de cobertura nominal de la celda y ajuste el margen por desvanecimiento:")

    margen = st.slider("Margen de borde por desvanecimiento (m):", 0.0, 5.0, 2.0, 0.5)
    df_celda = pd.DataFrame({
        "X (m)": [0.0, 20.0, 22.0, 2.0],
        "Y (m)": [0.0, 0.0, 15.0, 14.0]
    })
    df_celda_edit = st.data_editor(df_celda, num_rows="dynamic", width="stretch").dropna()

    if len(df_celda_edit) >= 3:
        coords = list(zip(df_celda_edit["X (m)"], df_celda_edit["Y (m)"]))
        cobertura = Polygon(coords)

        if cobertura.is_valid:
            cobertura_util = cobertura.buffer(-margen)
            c1, c2 = st.columns(2)
            c1.metric("Área de Cobertura Nominal", f"{cobertura.area:.2f} m²")
            c2.metric("Área de Cobertura Garantizada", f"{cobertura_util.area:.2f} m²")

            fig, ax = plt.subplots(figsize=(6.4, 3.6))
            fig.patch.set_facecolor("#FFFFFF")
            x_c, y_c = cobertura.exterior.xy
            ax.fill(x_c, y_c, color="#94A3B8", alpha=0.12)
            ax.plot(x_c, y_c, color="#0F172A", linewidth=2, label="Cobertura Nominal")
            if not cobertura_util.is_empty and cobertura_util.geom_type == "Polygon":
                x_u, y_u = cobertura_util.exterior.xy
                ax.fill(x_u, y_u, alpha=0.30, color="#16A34A", label="Cobertura Garantizada")
                ax.plot(x_u, y_u, color="#16A34A", linewidth=1.5)
            ax.set_aspect("equal")
            embellecer_ejes(ax, "Cobertura nominal vs. cobertura garantizada")
            ax.legend(frameon=False, fontsize=9)
            st.pyplot(fig)

            mostrar_motor(
                que_hace="Realiza operaciones geométricas booleanas y desfases (buffers) exactos sobre polígonos de cobertura.",
                procedimiento=f"Construye el polígono con {len(coords)} vértices ({cobertura.area:.2f} m²) y aplica buffer(-{margen}) obteniendo {cobertura_util.area:.2f} m² de cobertura garantizada.",
                codigo=f"""from shapely.geometry import Polygon
cobertura = Polygon({coords})
cobertura_util = cobertura.buffer(-{margen})"""
            )
        else:
            st.error("El polígono se auto-intersecta. Ordene los vértices en sentido horario o antihorario.")
    else:
        st.warning("Ingrese al menos 3 vértices para formar la zona de cobertura.")
# endregion


# region MODULO_13_ANASTRUCT
elif modulo == "13. anastruct (Soporte de antenas 2D)":
    st.header("13. `anastruct`: Pórtico 2D de Soporte de Antenas (Elementos Finitos)")

    c1, c2, c3, c4, c5 = st.columns(5)
    L_p = c1.slider("Luz L (m):", 2.0, 10.0, 5.0, 0.5)
    H_p = c2.slider("Altura H (m):", 2.0, 6.0, 3.0, 0.5)
    carga_w = c3.slider("Peso de antenas/equipos w (kN/m):", 5.0, 50.0, 15.0, 5.0)
    apoyo = c4.selectbox("Apoyo bases:", ["Empotrado", "Articulado"])
    diagrama = c5.selectbox("Diagrama:", ["Momento Flector", "Fuerza Cortante", "Fuerza Axial", "Deformada"])

    ss = SystemElements()
    ss.add_element(location=[[0, 0], [0, H_p]])
    ss.add_element(location=[[0, H_p], [L_p, H_p]])
    ss.add_element(location=[[L_p, H_p], [L_p, 0]])

    if apoyo == "Empotrado":
        ss.add_support_fixed(node_id=1)
        ss.add_support_fixed(node_id=4)
    else:
        ss.add_support_hinged(node_id=1)
        ss.add_support_hinged(node_id=4)

    ss.q_load(q=-carga_w, element_id=2)
    ss.solve()

    if diagrama == "Momento Flector":
        fig = ss.show_bending_moment(show=False)
    elif diagrama == "Fuerza Cortante":
        fig = ss.show_shear_force(show=False)
    elif diagrama == "Fuerza Axial":
        fig = ss.show_axial_force(show=False)
    else:
        fig = ss.show_displacement(show=False)

    st.pyplot(fig)

    mostrar_motor(
        que_hace="Ensambla y resuelve la matriz de rigidez global de estructuras 2D hiperestáticas mediante Elementos Finitos.",
        procedimiento=f"Pórtico de soporte de antenas de L={L_p} m y H={H_p} m con bases en modo '{apoyo}' bajo una carga de -{carga_w} kN/m (peso de antenas/equipos) en la viga superior. Visualizando: {diagrama}.",
        codigo=f"""from anastruct import SystemElements
ss = SystemElements()
ss.add_element([[0, 0], [0, {H_p}]]); ss.add_element([[0, {H_p}], [{L_p}, {H_p}]]); ss.add_element([[{L_p}, {H_p}], [{L_p}, 0]])
# Apoyos: {apoyo} | Diagrama: {diagrama}
ss.q_load(q=-{carga_w}, element_id=2)
ss.solve()"""
    )
# endregion


# region MODULO_14_SCIKIT_LEARN
elif modulo == "14. scikit-learn (Predicción de throughput)":
    st.header("14. `scikit-learn`: Inteligencia Artificial para Predecir Throughput")
    st.markdown("Edite las mediciones históricas de red y mueva el deslizador para predecir una nueva distancia:")

    df_lab = pd.DataFrame({
        "Distancia (m)": [10.0, 20.0, 30.0, 40.0, 50.0, 60.0],
        "Throughput (Mbps)": [92.0, 78.0, 64.5, 50.0, 35.5, 21.0]
    })
    df_lab_edit = st.data_editor(df_lab, num_rows="dynamic", width="stretch").dropna()

    if len(df_lab_edit) >= 2:
        X_dist = df_lab_edit[["Distancia (m)"]].to_numpy(dtype=float)
        y_tp = df_lab_edit["Throughput (Mbps)"].to_numpy(dtype=float)

        modelo = LinearRegression().fit(X_dist, y_tp)
        dist_nueva = st.slider("Distancia (m) a predecir:", 5.0, 100.0, 35.0, 1.0)
        tp_predicho = modelo.predict([[dist_nueva]])[0]
        r2 = modelo.score(X_dist, y_tp)

        c1, c2 = st.columns(2)
        c1.metric("Throughput predicho", f"{tp_predicho:.2f} Mbps")
        c2.metric("Ajuste del modelo (R²)", f"{r2:.4f}")

        fig, ax = plt.subplots(figsize=(6.4, 3.6))
        fig.patch.set_facecolor("#FFFFFF")
        ax.scatter(X_dist, y_tp, color="#1D4ED8", s=60, label="Mediciones editadas")
        x_linea = np.linspace(X_dist.min(), X_dist.max(), 50).reshape(-1, 1)
        ax.plot(x_linea, modelo.predict(x_linea), color="#C8102E", linewidth=2.2, label="Recta aprendida")
        ax.scatter([dist_nueva], [tp_predicho], color="#16A34A", s=140, zorder=5, edgecolor="#FFFFFF", linewidth=1.5, label="Predicción")
        ax.set_xlabel("Distancia (m)"); ax.set_ylabel("Throughput (Mbps)")
        embellecer_ejes(ax, "Regresión lineal del throughput")
        ax.legend(frameon=False, fontsize=9)
        st.pyplot(fig)

        mostrar_motor(
            que_hace="Ajusta modelos de Machine Learning a partir de datos reales editables para predecir comportamientos nuevos.",
            latex=rf"\text{{Throughput}} \approx {modelo.coef_[0]:.2f}\,(d) + {modelo.intercept_:.2f} \quad (R^2 = {r2:.4f})",
            procedimiento=f"Entrena una regresión lineal con {len(df_lab_edit)} mediciones de red y evalúa la ecuación en d = {dist_nueva} m.",
            codigo=f"""from sklearn.linear_model import LinearRegression
modelo = LinearRegression().fit(X_dist, y_tp)
tp_predicho = modelo.predict([[{dist_nueva}]])[0]"""
        )
    else:
        st.warning("Ingrese al menos 2 mediciones de red para entrenar el modelo.")
# endregion


# region MODULO_15_STREAMLIT
elif modulo == "15. streamlit (Panel de red)":
    st.header("15. `streamlit`: Panel de Configuración de un Sitio de Red")
    st.markdown("Pruebe todos los controles de entrada y observe cómo reaccionan las alertas en tiempo real:")

    c1, c2 = st.columns(2)
    proyecto_st = c1.text_input("Nombre del sitio/nodo:", "Nodo Centro UCACUE")
    tipo_red = c2.radio("Tecnología de acceso:", ["Fibra Óptica", "5G NR", "Wi-Fi 6"], horizontal=True)

    c3, c4 = st.columns(2)
    incluir_pico = c3.checkbox("Tráfico en hora pico", value=True)
    umbral = c4.select_slider("Umbral de utilización del enlace (%):", options=[60, 70, 80, 90], value=80)

    if tipo_red == "Wi-Fi 6" and incluir_pico:
        st.warning(f"Sitio '{proyecto_st}': Tecnología {tipo_red} con espectro compartido en hora pico. Umbral seleccionado: {umbral}%")
    else:
        st.success(f"Sitio '{proyecto_st}': Configuración estándar ({tipo_red} | umbral de utilización = {umbral}%)")

    mostrar_motor(
        que_hace="Re-ejecuta el script de arriba hacia abajo ante cada interacción y actualiza la interfaz web sin escribir HTML/JS.",
        procedimiento=f"Lee el estado actual (sitio='{proyecto_st}', tecnología='{tipo_red}', hora_pico={incluir_pico}, umbral={umbral}%) y dispara la alerta correspondiente.",
        codigo=f"""import streamlit as st
sitio = st.text_input("Nombre del sitio/nodo:", "{proyecto_st}")
tipo_red = st.radio("Tecnología de acceso:", ["Fibra Óptica", "5G NR", "Wi-Fi 6"])
incluir_pico = st.checkbox("Tráfico en hora pico", value={incluir_pico})
umbral = st.select_slider("Umbral de utilización del enlace (%):", options=[60, 70, 80, 90])"""
    )
# endregion
