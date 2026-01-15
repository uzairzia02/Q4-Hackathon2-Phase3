"""Initial migration for Phase III: AI Chatbot with MCP Tools

Revision ID: 001_initial_phase3
Revises: 
Create Date: 2026-01-04 10:00:00.000000

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel
import uuid
from datetime import datetime


# revision identifiers, used by Alembic.
revision = '001_initial_phase3'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Create the conversation table
    op.create_table('conversation',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('user_id', sqlmodel.sql.sqltypes.GUID(), 
                  sa.ForeignKey('userbase.id'), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )
    
    # Create the message table
    op.create_table('message',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('conversation_id', sa.Integer(), 
                  sa.ForeignKey('conversation.id'), nullable=False),
        sa.Column('user_id', sqlmodel.sql.sqltypes.GUID(), 
                  sa.ForeignKey('userbase.id'), nullable=False),
        sa.Column('role', sa.String(), nullable=False),
        sa.Column('content', sa.Text(), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )
    
    # Create indexes for performance
    op.create_index('ix_conversation_user_id', 'conversation', ['user_id'])
    op.create_index('ix_conversation_updated_at', 'conversation', ['updated_at'])
    op.create_index('ix_message_conversation_id', 'message', ['conversation_id'])
    op.create_index('ix_message_user_id', 'message', ['user_id'])
    op.create_index('ix_message_created_at', 'message', ['created_at'])


def downgrade() -> None:
    # Drop indexes
    op.drop_index('ix_message_created_at', table_name='message')
    op.drop_index('ix_message_user_id', table_name='message')
    op.drop_index('ix_message_conversation_id', table_name='message')
    op.drop_index('ix_conversation_updated_at', table_name='conversation')
    op.drop_index('ix_conversation_user_id', table_name='conversation')
    
    # Drop tables
    op.drop_table('message')
    op.drop_table('conversation')