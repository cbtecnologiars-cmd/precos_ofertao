from sqlalchemy import (
    BigInteger,
    Boolean,
    CheckConstraint,
    Column,
    DateTime,
    ForeignKey,
    String,
    func,
)

from app.core.database import Base

PERFIS_VALIDOS = ("administrador", "comprador", "gerente", "consulta")


class Usuario(Base):
    __tablename__ = "usuarios"
    __table_args__ = (
        CheckConstraint(f"perfil IN {PERFIS_VALIDOS}", name="ck_usuarios_perfil"),
    )

    id = Column(BigInteger, primary_key=True)
    empresa_id = Column(BigInteger, ForeignKey("empresas.id"), nullable=False)
    nome = Column(String(150), nullable=False)
    email = Column(String(150), unique=True, nullable=False)
    senha_hash = Column(String(255), nullable=False)
    perfil = Column(String(20), nullable=False)
    ativo = Column(Boolean, nullable=False, default=True)
    criado_em = Column(DateTime, nullable=False, server_default=func.now())
    atualizado_em = Column(DateTime)
