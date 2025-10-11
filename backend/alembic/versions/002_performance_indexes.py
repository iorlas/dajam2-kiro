"""Add performance optimization indexes

Revision ID: 002
Revises: 001
Create Date: 2025-01-01 12:00:00.000000

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '002'
down_revision = '001'
branch_labels = None
depends_on = None


def upgrade() -> None:
    """Add performance optimization indexes."""
    
    # Add composite index for statistics queries that filter by user and date range
    op.create_index(
        'idx_fuel_entries_user_date_desc', 
        'fuel_entries', 
        ['user_id', sa.text('date DESC')], 
        unique=False
    )
    
    # Add index for brand comparison queries
    op.create_index(
        'idx_fuel_entries_user_brand_grade', 
        'fuel_entries', 
        ['user_id', 'fuel_brand', 'fuel_grade'], 
        unique=False
    )
    
    # Add index for vehicle-specific queries with date ordering
    op.create_index(
        'idx_fuel_entries_vehicle_date_desc', 
        'fuel_entries', 
        ['vehicle_id', sa.text('date DESC'), sa.text('id DESC')], 
        unique=False
    )
    
    # Add index for odometer validation queries (finding previous entries)
    op.create_index(
        'idx_fuel_entries_vehicle_date_id', 
        'fuel_entries', 
        ['vehicle_id', 'date', 'id'], 
        unique=False
    )
    
    # Add index for session cleanup queries
    op.create_index(
        'idx_auth_sessions_expires_user', 
        'auth_sessions', 
        ['expires_at', 'user_id'], 
        unique=False
    )


def downgrade() -> None:
    """Remove performance optimization indexes."""
    
    op.drop_index('idx_auth_sessions_expires_user', table_name='auth_sessions')
    op.drop_index('idx_fuel_entries_vehicle_date_id', table_name='fuel_entries')
    op.drop_index('idx_fuel_entries_vehicle_date_desc', table_name='fuel_entries')
    op.drop_index('idx_fuel_entries_user_brand_grade', table_name='fuel_entries')
    op.drop_index('idx_fuel_entries_user_date_desc', table_name='fuel_entries')