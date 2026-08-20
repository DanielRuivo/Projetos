import os
# A CHAVE DE SEGURANÇA
os.environ["TRUST_REMOTE_CODE"] = "1"

import streamlit as st
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
from anomalib.deploy import TorchInferencer

# 1. Configuração visual
st.set_page_config(page_title="Inspeção de Parafusos", page_icon="🔩")
st.title("Plataforma de Inspeção Industrial 🔩")

# 2. O CAMINHO DO SEU ARQUIVO DE PRODUÇÃO
# Obs: Verifique se este caminho está apontando para a pasta correta (MVTecAD ou parafusos_madeira)
CAMINHO_MODELO = r"C:\Users\daniel_hillesheim150\Documents\inspecao_industrial\results\Padim\MVTecAD\screw\latest\weights\torch\model.pt"

# 3. CARREGANDO A IA
@st.cache_resource
def carregar_ia():
    return TorchInferencer(path=CAMINHO_MODELO, device="cpu")

ia_inferencer = carregar_ia()

# 4. Abas Visuais
aba_upload, aba_camera = st.tabs(["📁 Upload do Parafuso", "📸 Câmera ao Vivo"])

# 5. Função de Inspeção
def analisar_peca(imagem_enviada):
    # Lendo a imagem original
    imagem_pil = Image.open(imagem_enviada).convert("RGB")
    
    if st.button("🤖 Inspecionar Parafuso com IA"):
        with st.spinner("Analisando integridade da rosca e da cabeça..."):
            
            imagem_array = np.array(imagem_pil)
            resultado = ia_inferencer.predict(image=imagem_array)
            
            defeito = bool(resultado.pred_label)
            certeza = float(resultado.pred_score) * 100
            
            if defeito:
                st.error(f"⚠️ PARAFUSO REJEITADO! Anomalia detectada (Certeza: {certeza:.1f}%)")
            else:
                st.success(f"✅ PARAFUSO APROVADO! Peça em perfeitas condições (Risco: {certeza:.1f}%)")
            
            # --- A MÁGICA DA SOBREPOSIÇÃO E CONTROLE DE SENSIBILIDADE ---
            if hasattr(resultado, 'anomaly_map') and resultado.anomaly_map is not None:
                mapa_bruto = resultado.anomaly_map
                
                if hasattr(mapa_bruto, "numpy"):
                    mapa_limpo = mapa_bruto.cpu().numpy().squeeze()
                else:
                    mapa_limpo = np.array(mapa_bruto).squeeze()
                
                mapa_redimensionado = Image.fromarray(mapa_limpo).resize(imagem_pil.size, Image.BILINEAR)
                mapa_limpo = np.array(mapa_redimensionado)
                
                min_val, max_val = np.min(mapa_limpo), np.max(mapa_limpo)
                mapa_norm = (mapa_limpo - min_val) / (max_val - min_val + 1e-8)
                
                # ADICIONAMOS UM SLIDER AQUI PARA VOCÊ CONTROLAR A IA
                st.write("---")
                sensibilidade = st.slider("🎛️ Filtro de Sensibilidade (Aumente para esconder falsos positivos)", min_value=0.0, max_value=1.0, value=0.60, step=0.05)
                
                # Agora a máscara usa o valor do slider
                mapa_transparente = np.ma.masked_where(mapa_norm < sensibilidade, mapa_norm)
                
                fig, ax = plt.subplots()
                ax.imshow(imagem_pil)
                ax.imshow(mapa_transparente, cmap='jet', alpha=0.7)
                ax.axis('off')
                
                st.write("🔥 **Localização Exata do Defeito**")
                st.pyplot(fig)
    else:
        # Se o botão ainda não foi clicado, mostra apenas a foto normal
        st.image(imagem_pil, caption="Parafuso posicionado na esteira", width=400)

# 6. Ligando as abas
with aba_upload:
    st.info("Envie uma foto de um parafuso danificado para testar o mapa de calor sobreposto.")
    arquivo = st.file_uploader("Escolha a foto", type=["jpg", "png", "jpeg"])
    if arquivo is not None:
        analisar_peca(arquivo)

with aba_camera:
    st.info("Ligue a webcam e mostre um parafuso para a câmera.")
    foto = st.camera_input("Tire uma foto na esteira")
    if foto is not None:
        analisar_peca(foto)