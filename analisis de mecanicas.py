import streamlit as st
import cv2
import mediapipe as mp
import tempfile

# --- CONFIGURACIÓN ---
st.set_page_config(page_title="Pitcher Analysis Pro", layout="wide")
st.title("⚾ Analizador de Pitcheo: Control de Tiempo")

# Estilo Negro
st.markdown("<style>.stApp {background-color: #0e1117; color: white;}</style>", unsafe_allow_html=True)

if 'playing' not in st.session_state:
    st.session_state.playing = False

# --- SIDEBAR: CONTROLES ---
st.sidebar.header("🕹️ Panel de Control")
if st.sidebar.button("⏯️ Play / Pausa"):
    st.session_state.playing = not st.session_state.playing

mostrar_esqueleto = st.sidebar.toggle("Mostrar líneas del esqueleto", value=True)
retraso = st.sidebar.slider("Sincronización (Offset)", -100, 100, 0)
escala = st.sidebar.slider("Tamaño (%)", 30, 100, 50)
modo = st.sidebar.radio("Modo de Vista", ["Lado a Lado", "Efecto Fantasma"])

# --- CARGA DE VIDEOS ---
col1, col2 = st.columns(2)
with col1:
    v1 = st.file_uploader("Video A", type=['mp4', 'mov'])
with col2:
    v2 = st.file_uploader("Video B", type=['mp4', 'mov'])

if v1 and v2:
    t1, t2 = tempfile.NamedTemporaryFile(delete=False), tempfile.NamedTemporaryFile(delete=False)
    t1.write(v1.read()); t2.write(v2.read())
    
    cap1 = cv2.VideoCapture(t1.name)
    total_frames = int(cap1.get(cv2.CAP_PROP_FRAME_COUNT))
    
    # --- BARRA DE BÚSQUEDA (SEEK BAR) ---
    # Esta barra controla el frame actual de los videos
    posicion = st.slider("Mover el video (Línea de tiempo)", 0, total_frames, 0)
    
    cap2 = cv2.VideoCapture(t2.name)

    # MediaPipe Setup
    mp_pose = mp.solutions.pose
    pose = mp_pose.Pose()
    mp_drawing = mp.solutions.drawing_utils

    st_frame = st.empty()
    w_base = int(1280 * (escala / 100))
    h_base = int(720 * (escala / 100))

    # Establecer la posición inicial según la barra de búsqueda
    cap1.set(cv2.CAP_PROP_POS_FRAMES, posicion)

    while True:
        if st.session_state.playing:
            ret1, frame1 = cap1.read()
            # Video 2 sigue la posición del 1 + el retraso
            cap2.set(cv2.CAP_PROP_POS_FRAMES, cap1.get(cv2.CAP_PROP_POS_FRAMES) + retraso)
            ret2, frame2 = cap2.read()
            
            if not ret1 or not ret2:
                st.session_state.playing = False
                break
        else:
            # SI ESTÁ PAUSADO: Leemos el frame que marca la barra de búsqueda
            cap1.set(cv2.CAP_PROP_POS_FRAMES, posicion)
            cap2.set(cv2.CAP_PROP_POS_FRAMES, posicion + retraso)
            ret1, frame1 = cap1.read()
            ret2, frame2 = cap2.read()
            if not ret1 or not ret2: break

        # Redimensionar y Esqueleto
        frame1 = cv2.resize(frame1, (w_base, h_base))
        frame2 = cv2.resize(frame2, (w_base, h_base))

        if mostrar_esqueleto:
            for f in [frame1, frame2]:
                res = pose.process(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))
                if res.pose_landmarks:
                    mp_drawing.draw_landmarks(f, res.pose_landmarks, mp_pose.POSE_CONNECTIONS)

        # Combinar Frames
        if modo == "Lado a Lado":
            final = cv2.hconcat([frame1, frame2])
        else:
            final = cv2.addWeighted(frame1, 0.5, frame2, 0.5, 0)

        st_frame.image(final, channels="BGR", use_container_width=True)
        
        # Si está en pausa, solo mostramos un frame y salimos del bucle
        if not st.session_state.playing:
            break

    cap1.release()
    cap2.release()
else:
    st.info("Sube los videos para activar el panel de control.")
