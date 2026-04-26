"""initial

Revision ID: f5643e86bef9
Revises:
Create Date: 2026-04-26 16:23:12.689445

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f5643e86bef9'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "categoria",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True, nullable=False),
        sa.Column("nome", sa.String(), nullable=False),
    )

    op.create_table(
        "estabelecimento",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True, nullable=False),
        sa.Column("nome_loja", sa.String(), nullable=False),
        sa.Column("chave_pix", sa.String(), nullable=False),
        sa.Column("nome_titular", sa.String(), nullable=False),
        sa.Column("email", sa.String(), nullable=False),
        sa.Column("password_hash", sa.String(), nullable=False),
        sa.Column("created_at", sa.DateTime(), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=True),
    )
    op.create_index(op.f("ix_estabelecimento_email"), "estabelecimento", ["email"], unique=True)

    op.create_table(
        "menu",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True, nullable=False),
        sa.Column("nome", sa.String(), nullable=False),
        sa.Column("preco", sa.Numeric(10, 2), nullable=False),
        sa.Column("url_imagem", sa.String(), nullable=True),
        sa.Column("descricao", sa.String(), nullable=True),
        sa.Column("is_disponivel", sa.Boolean(), nullable=True),
        sa.Column("created_at", sa.DateTime(), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=True),
        sa.Column("updated_at", sa.DateTime(), nullable=True),
        sa.Column("id_categoria", sa.Integer(), sa.ForeignKey("categoria.id"), nullable=False),
        sa.Column("id_estabelecimento", sa.Integer(), sa.ForeignKey("estabelecimento.id"), nullable=False),
    )

    op.create_table(
        "pedido",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True, nullable=False),
        sa.Column("id_estabelecimento", sa.Integer(), sa.ForeignKey("estabelecimento.id"), nullable=False),
        sa.Column("created_at", sa.DateTime(), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=True),
    )

    op.create_table(
        "item_pedido",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True, nullable=False),
        sa.Column("id_pedido", sa.Integer(), sa.ForeignKey("pedido.id"), nullable=False),
        sa.Column("id_menu", sa.Integer(), sa.ForeignKey("menu.id"), nullable=False),
        sa.Column("quantidade", sa.Integer(), nullable=False),
        sa.Column("subtotal", sa.Numeric(10, 2), nullable=False),
    )

    op.create_table(
        "pagamento",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True, nullable=False),
        sa.Column("id_pedido", sa.Integer(), sa.ForeignKey("pedido.id"), nullable=False),
        sa.Column("valor", sa.Numeric(10, 2), nullable=False),
        sa.Column("status_pagamento", sa.String(), nullable=False),
        sa.Column("data_hora", sa.DateTime(), server_default=sa.text("CURRENT_TIMESTAMP"), nullable=True),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("pagamento")
    op.drop_table("item_pedido")
    op.drop_table("pedido")
    op.drop_table("menu")
    op.drop_index(op.f("ix_estabelecimento_email"), table_name="estabelecimento")
    op.drop_table("estabelecimento")
    op.drop_table("categoria")
