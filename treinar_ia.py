import os
from multiprocessing import freeze_support
from anomalib.data import Folder 
from anomalib.models import Padim
from anomalib.engine import Engine
from anomalib.deploy import ExportType

def treinar_modelo():
    print("Verificando os caminhos das pastas...")
    
    # 1. Definindo os caminhos absolutos
    pasta_raiz = os.path.join(os.getcwd(), "meu_banco_parafusos")
    pasta_treino = os.path.join(pasta_raiz, "train", "good")
    pasta_teste = os.path.join(pasta_raiz, "test", "defeito")
    
    # 2. Forçando a criação (se já existir, ele apenas confirma)
    os.makedirs(pasta_treino, exist_ok=True)
    os.makedirs(pasta_teste, exist_ok=True)
    
    print(f"Lendo imagens perfeitas de: {pasta_treino}")
    
    # 3. O banco de dados 
    banco_de_dados = Folder(
        name="parafusos_madeira",
        root=pasta_raiz,
        normal_dir="train/good",
        abnormal_dir="test/defeito"
    )

    modelo_ia = Padim()
    motor = Engine(max_epochs=1)

    print("Ensinando a IA a ignorar a madeira...")
    motor.fit(datamodule=banco_de_dados, model=modelo_ia)
    
    print("Gerando o novo cérebro de produção...")
    motor.export(model=modelo_ia, export_type=ExportType.TORCH)

if __name__ == '__main__':
    freeze_support()
    treinar_modelo()