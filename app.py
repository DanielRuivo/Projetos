import streamlit as st
from PIL import Image

# 1. Título e visual da sua plataforma
st.set_page_config(page_title="Inspeção MVTec", page_icon="🏭")
st.title("Plataforma de Inspeção Industrial 🏭")
st.write("Identifique anomalias em peças usando visão computacional.")

# 2. Criando abas para organizar: Upload ou Câmera ao vivo
aba_upload, aba_camera = st.tabs(["📁 Inspecionar por Upload", "📸 Inspecionar por Câmera"])

# --- LÓGICA DA ABA DE UPLOAD ---
with aba_upload:
    st.header("Faça o upload da peça")
    st.info("Utilize as imagens de teste do dataset MVTec AD aqui.")
    
    # Cria o botão de arrastar/soltar arquivos
    arquivo_enviado = st.file_uploader("Escolha uma imagem (JPG, PNG)", type=["jpg", "png", "jpeg"])
    
    if arquivo_enviado is not None:
        imagem = Image.open(arquivo_enviado)
        st.image(imagem, caption="Imagem Carregada do Banco MVTec", width=400)
        
        # Botão de ação
        if st.button("Analisar Peça (Upload)"):
            st.warning("Processando através do modelo de detecção...")
            # Aqui entraria a integração real com o modelo MVTec treinado!
            st.success("Simulação: Nenhuma anomalia crítica detectada nesta peça.")

# --- LÓGICA DA ABA DE CÂMERA ---
with aba_camera:
    st.header("Inspecionar ao vivo na esteira")
    st.write("Ligue a câmera e posicione a peça no centro.")
    
    # Ativa a webcam do computador
    foto_camera = st.camera_input("Tire uma foto da peça para inspeção")
    
    if foto_camera is not None:
        imagem_cam = Image.open(foto_camera)
        
        if st.button("Analisar Peça (Câmera)"):
            st.warning("Processando captura...")
            # Aqui entraria a integração real com o modelo MVTec treinado!
            st.error("Simulação de Alerta: Possível arranhão/defeito estrutural detectado!")