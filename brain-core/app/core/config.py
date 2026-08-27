# app/core/config.py

from enum import Enum
from pathlib import Path
from typing import Optional

from pydantic import Field, computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict


# Localiza a raiz do projeto para o arquivo .env
BASE_DIR = Path(__file__).resolve().parent.parent.parent

ENV_FILE_CANDIDATES = [
    BASE_DIR / ".env",
    BASE_DIR.parent / ".env",
]

ENV_FILE = next(
    (path for path in ENV_FILE_CANDIDATES if path.exists()),
    BASE_DIR / ".env"
)


class AppEnvironment(str, Enum):
    DEVELOPMENT = "development"
    STAGING = "staging"
    PRODUCTION = "production"


class Settings(BaseSettings):
    """
    Configurações e gerenciamento das variáveis de ambiente
    do Optimus Core.

    A validação de tipos e dados é feita pelo Pydantic Settings.
    """

    # --- CONFIGURAÇÕES GERAIS ---
    APP_ENV: AppEnvironment = Field(
        default=AppEnvironment.DEVELOPMENT
    )

    PORT: int = Field(
        default=8000
    )

    # --- BANCO DE DADOS / FIREBASE / FIRESTORE ---
    FIREBASE_PROJECT_ID: str = Field(
        default="optimus-robot-dev"
    )

    GOOGLE_APPLICATION_CREDENTIALS: Optional[str] = Field(
        default=None
    )

    # --- INFRAESTRUTURA & MENSAGERIA (REDIS) ---
    REDIS_HOST: str = Field(
        default="localhost"
    )

    REDIS_PORT: int = Field(
        default=6379
    )

    REDIS_PASSWORD: Optional[str] = Field(
        default=None
    )

    # Propriedade computada dinamicamente para a conexão Redis
    @computed_field
    @property
    def REDIS_URL(self) -> str:
        if self.REDIS_PASSWORD:
            return (
                f"redis://:{self.REDIS_PASSWORD}"
                f"@{self.REDIS_HOST}:{self.REDIS_PORT}"
            )

        return f"redis://{self.REDIS_HOST}:{self.REDIS_PORT}"

    # Flag utilitária rápida
    @property
    def DEBUG(self) -> bool:
        return self.APP_ENV == AppEnvironment.DEVELOPMENT

    # Configuração do Pydantic Settings
    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding="utf-8",
        extra="ignore",
    )

    def validate_critical_services(self):
        """
        Verifica componentes fundamentais da infraestrutura
        do Optimus e exibe avisos quando necessário.

        A IA local não depende de API Key externa.
        """

        warnings = []

        if not self.FIREBASE_PROJECT_ID:
            warnings.append(
                "FIREBASE_PROJECT_ID "
                "(O Firestore local ou remoto poderá falhar)"
            )

        if not self.REDIS_HOST:
            warnings.append(
                "REDIS_HOST "
                "(A comunicação entre os componentes poderá falhar)"
            )

        if warnings:
            print(
                "\n[CONFIG-ALERTA]: "
                "Componentes vitais ausentes no ambiente:"
            )

            for warn in warnings:
                print(f"   - {warn}")

            print(
                "O cérebro do robô iniciará "
                "em modo de degradação parcial.\n"
            )

        else:
            print(
                f"[CONFIG]: Variáveis validadas com sucesso "
                f"para o ambiente: [{self.APP_ENV.value.upper()}]"
            )


# Instancia o objeto global de configurações (Singleton)
Config = Settings()

# Executa o check de sanidade inicial
Config.validate_critical_services()