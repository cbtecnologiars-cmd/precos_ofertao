"""schema inicial - empresas e usuarios

Revision ID: a8ef11cb79d1
Revises: 
Create Date: 2026-07-31 18:23:33.699728

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a8ef11cb79d1'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.execute("CREATE EXTENSION IF NOT EXISTS postgis")

    op.create_table(
        "empresas",
        sa.Column("id", sa.BigInteger(), primary_key=True),
        sa.Column("nome", sa.String(length=150), nullable=False),
        sa.Column("cnpj", sa.String(length=20), nullable=True),
        sa.Column("ativo", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("criado_em", sa.DateTime(), nullable=False, server_default=sa.func.now()),
        sa.UniqueConstraint("cnpj", name="uq_empresas_cnpj"),
    )

    op.create_table(
        "usuarios",
        sa.Column("id", sa.BigInteger(), primary_key=True),
        sa.Column("empresa_id", sa.BigInteger(), sa.ForeignKey("empresas.id"), nullable=False),
        sa.Column("nome", sa.String(length=150), nullable=False),
        sa.Column("email", sa.String(length=150), nullable=False),
        sa.Column("senha_hash", sa.String(length=255), nullable=False),
        sa.Column("perfil", sa.String(length=20), nullable=False),
        sa.Column("ativo", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("criado_em", sa.DateTime(), nullable=False, server_default=sa.func.now()),
        sa.Column("atualizado_em", sa.DateTime(), nullable=True),
        sa.UniqueConstraint("email", name="uq_usuarios_email"),
        sa.CheckConstraint(
            "perfil IN ('administrador', 'comprador', 'gerente', 'consulta')",
            name="ck_usuarios_perfil",
        ),
    )
    op.create_index("ix_usuarios_empresa_id", "usuarios", ["empresa_id"])


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_index("ix_usuarios_empresa_id", table_name="usuarios")
    op.drop_table("usuarios")
    op.drop_table("empresas")
