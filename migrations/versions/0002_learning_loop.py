"""Add response language, custom subjects, quiz attempts and mistake notebook."""
from alembic import op
import sqlalchemy as sa

revision = "0002_learning_loop"
down_revision = "0001_initial"
branch_labels = None
depends_on = None

def upgrade():
    with op.batch_alter_table("user_preferences") as batch:
        batch.add_column(sa.Column("response_language", sa.String(20), nullable=False, server_default="English"))
    with op.batch_alter_table("saved_knowledge") as batch:
        batch.add_column(sa.Column("response_language", sa.String(20), nullable=False, server_default="English"))
    op.create_table("custom_subjects",
        sa.Column("id", sa.String(36), primary_key=True), sa.Column("owner_id", sa.String(100), nullable=False),
        sa.Column("age_group", sa.String(10), nullable=False), sa.Column("name", sa.String(120), nullable=False),
        sa.Column("topic_name", sa.String(120), nullable=False), sa.Column("description", sa.Text(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False))
    op.create_index("ix_custom_subjects_owner_id", "custom_subjects", ["owner_id"])
    op.create_table("quiz_attempts",
        sa.Column("id", sa.String(36), primary_key=True), sa.Column("owner_id", sa.String(100), nullable=False),
        sa.Column("age_group", sa.String(10), nullable=False), sa.Column("response_language", sa.String(20), nullable=False),
        sa.Column("subject_name", sa.String(150), nullable=False), sa.Column("topic_name", sa.String(150), nullable=False),
        sa.Column("score", sa.Integer(), nullable=False), sa.Column("total", sa.Integer(), nullable=False),
        sa.Column("details", sa.JSON(), nullable=False), sa.Column("created_at", sa.DateTime(timezone=True), nullable=False))
    op.create_index("ix_quiz_attempts_owner_id", "quiz_attempts", ["owner_id"])
    op.create_table("mistake_items",
        sa.Column("id", sa.String(36), primary_key=True), sa.Column("owner_id", sa.String(100), nullable=False),
        sa.Column("age_group", sa.String(10), nullable=False), sa.Column("response_language", sa.String(20), nullable=False),
        sa.Column("subject_name", sa.String(150), nullable=False), sa.Column("topic_name", sa.String(150), nullable=False),
        sa.Column("question", sa.Text(), nullable=False), sa.Column("learner_answer", sa.Text(), nullable=False),
        sa.Column("explanation", sa.Text(), nullable=False), sa.Column("status", sa.String(20), nullable=False),
        sa.Column("next_practice_at", sa.DateTime(timezone=True)), sa.Column("last_practised_at", sa.DateTime(timezone=True)),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False))
    op.create_index("ix_mistake_items_owner_id", "mistake_items", ["owner_id"])

def downgrade():
    op.drop_index("ix_mistake_items_owner_id", table_name="mistake_items"); op.drop_table("mistake_items")
    op.drop_index("ix_quiz_attempts_owner_id", table_name="quiz_attempts"); op.drop_table("quiz_attempts")
    op.drop_index("ix_custom_subjects_owner_id", table_name="custom_subjects"); op.drop_table("custom_subjects")
    with op.batch_alter_table("saved_knowledge") as batch: batch.drop_column("response_language")
    with op.batch_alter_table("user_preferences") as batch: batch.drop_column("response_language")
