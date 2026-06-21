import os                        # Interação com o sistema operacional (pastas, caminhos e arquivos)
import sys                       # Manipulação do ambiente de execução do Python (argumentos, caminhos do sistema)
from streamlit.web import cli as stcli # Permite rodar o aplicativo Streamlit programaticamente direto pelo script Python

if __name__ == "__main__":
    # 1. Descobre a pasta exata onde este arquivo 'runner.py' está guardado
    pasta_do_projeto = os.path.dirname(os.path.abspath(__file__))
    
    # 2. Cria o caminho completo e correto para o 'MarleyITSolutions.py'
    caminho_app = os.path.join(pasta_do_projeto, "MarleyITSolutions.py")

    # 3. Avisa o Streamlit para rodar usando o caminho completo
    sys.argv = ["streamlit", "run", caminho_app]
    sys.exit(stcli.main())