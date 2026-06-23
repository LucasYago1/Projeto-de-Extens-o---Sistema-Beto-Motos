from database import inicializar_banco
from telas import SistemaControleEstoque

if __name__ == "__main__":
    # 1. Garante que o banco de dados e as tabelas existam
    inicializar_banco()
    
    # 2. Instancia e roda o aplicativo
    app = SistemaControleEstoque()
    app.mainloop()