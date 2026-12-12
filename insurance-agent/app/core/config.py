from pathlib import Path

from pydantic import Field, PostgresDsn, computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict

# 以当前文件为基准 然后 向回寻找两级的 父目录
APP_ROOT = Path(__file__).resolve().parents[2]


# 环境 配置 读取 .env
class EnvSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=(APP_ROOT / '.env'),
        env_file_encoding='utf-8',
        # settings中未定义的字段被忽略
        extra="ignore"
    )


# app 设置
class AppSettings(EnvSettings):
    name: str = Field(alias="APP_NAME")
    host: str = Field(alias="APP_HOST", default="127.0.0.1")
    port: int = Field(alias="APP_PORT", default=8001)
    debug: bool = Field(alias="APP_DEBUG", default=True, description="是否开启FastAPI的DEBUG模式")


# 数据库 配置
class DatabaseSettings(EnvSettings):
    host: str = Field(alias="DB_HOST", default="localhost")
    port: int = Field(alias="DB_PORT", default=5432)
    name: str = Field(alias="DB_NAME", default="insurance")
    user: str = Field(alias="DB_USER", default="insurance")
    password: str = Field(alias="DB_PASSWORD", default="insurance123")
    echo: bool = Field(alias="DB_ECHO", default=False)
    pool_size: int = Field(alias="DB_POOL_SIZE", default=5)
    max_overflow: int = Field(alias="DB_MAX_OVERFLOW", default=10)
    pool_recycle: int = Field(alias="DB_POOL_RECYCLE", default=1800)

    # 方便 组合成 url
    @computed_field
    # 直接就是属性使用 而不需要方法调用
    @property
    def url(self) -> str:
        return PostgresDsn.build(
            scheme="postgresql+asyncpg",
            host=self.host,
            port=self.port,
            username=self.user,
            password=self.password
        ).encoded_string()


# 模型 配置
class LlmSettings(EnvSettings):
    model_url: str = Field(alias="MODEL_URL")
    MODEL_KEY: str = Field(alias="MODEL_KEY")
    MODEL_NAME: str = Field(alias="MODEL_NAME")


# 日志 配置
class LoggingSettings(EnvSettings):
    """日志相关配置"""
    level: str = Field(alias="LOGGING_LEVEL", default="INFO")  # 可选值：DEBUG、INFO、


# 统一 配置
class Settings(BaseSettings):
    app: AppSettings = Field(default_factory=AppSettings)
    db: DatabaseSettings = Field(default_factory=DatabaseSettings)
    llm: LlmSettings = Field(default_factory=LlmSettings)
    log: LoggingSettings = Field(default_factory=LoggingSettings)

# 先创建
settings = Settings()