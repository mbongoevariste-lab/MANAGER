import os


DB_ENGINE = os.environ.get("DB_ENGINE", "mysql")

MYSQL = {
    "HOST": os.environ.get("MYSQL_HOST", "127.0.0.1"),
    "PORT": int(os.environ.get("MYSQL_PORT", "3306")),
    "USER": os.environ.get("MYSQL_USER", "root"),
    "PASSWORD": os.environ.get("MYSQL_PASSWORD", ""),
    "DATABASE": os.environ.get("MYSQL_DATABASE", "Gestion-des-Etudiant"),
}
