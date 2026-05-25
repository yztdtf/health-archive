import os
from pathlib import Path

env_path = Path(__file__).resolve().parent.parent / ".env"
if env_path.exists():
    for line in env_path.read_text().strip().splitlines():
        if "=" in line and not line.startswith("#"):
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip())

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_NAME = os.getenv("DB_NAME", "health_archive")

# TDSQL 使用 MySQL 协议，连接串与 MySQL 相同；腾讯云实例常需开启 DB_SSL
DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    "?charset=utf8mb4"
)


def _database_connect_args() -> dict:
    """pymysql 连接参数；TDSQL-C 等云库可配置 DB_SSL / DB_SSL_CA。"""
    if os.getenv("DB_SSL", "").lower() not in ("1", "true", "yes"):
        return {}
    ssl_opts: dict = {}
    ca = os.getenv("DB_SSL_CA", "").strip()
    if ca:
        ssl_opts["ca"] = ca
    if os.getenv("DB_SSL_CHECK_HOSTNAME", "true").lower() in ("0", "false", "no"):
        ssl_opts["check_hostname"] = False
    return {"ssl": ssl_opts or True}


DATABASE_CONNECT_ARGS = _database_connect_args()


def pymysql_connect_kwargs() -> dict:
    """供 init_data 等直连 pymysql 时使用，与 SQLAlchemy connect_args 一致。"""
    kw = {
        "host": DB_HOST,
        "port": int(DB_PORT),
        "user": DB_USER,
        "password": DB_PASSWORD,
    }
    ssl = DATABASE_CONNECT_ARGS.get("ssl")
    if ssl is not None:
        kw["ssl"] = ssl
    return kw
# 云数据库若禁止 CREATE DATABASE，在控制台建库后设 DB_SKIP_CREATE_DATABASE=true
DB_SKIP_CREATE_DATABASE = os.getenv("DB_SKIP_CREATE_DATABASE", "").lower() in (
    "1",
    "true",
    "yes",
)

JWT_SECRET = os.getenv("JWT_SECRET", "health-archive-secret-key-shu-2024")
JWT_ALGORITHM = "HS256"
JWT_EXPIRE_MINUTES = 60 * 24
