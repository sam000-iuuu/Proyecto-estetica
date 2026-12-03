import sys
from pathlib import Path

from dotenv import load_dotenv

BASE = Path(__file__).resolve().parent
load_dotenv(BASE / ".env")  # antes de importar db/logica: leen las variables al importarse

from PySide6.QtWidgets import QApplication, QMessageBox  # noqa: E402

import logica  # noqa: E402
from ventana import Controlador  # noqa: E402


def main():
    app = QApplication(sys.argv)
    app.setStyleSheet((BASE / "estilo.qss").read_text(encoding="utf-8"))
    try:
        logica.iniciar()
    except Exception as e:  # sin internet, URL mal escrita, contraseña de BD incorrecta...
        QMessageBox.critical(
            None,
            "No se pudo conectar a la base de datos",
            f"Revisa tu internet y la variable DATABASE_URL del archivo .env.\n\nDetalle técnico:\n{e}",
        )
        return 1
    ventana = Controlador(BASE / "ui")
    ventana.ui.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
