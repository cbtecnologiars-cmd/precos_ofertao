from sqlalchemy import BigInteger, Boolean, Column, DateTime, String, func

from app.core.database import Base


class Empresa(Base):
    __tablename__ = "empresas"

    id = Column(BigInteger, primary_key=True)
    nome = Column(String(150), nullable=False)
    cnpj = Column(String(20), unique=True)
    ativo = Column(Boolean, nullable=False, default=True)
    criado_em = Column(DateTime, nullable=False, server_default=func.now())
