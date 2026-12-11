"""Create WonderBuddy MVP persistence tables."""
from alembic import op
import sqlalchemy as sa

revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table("conversations",
        sa.Column("id", sa.String(36), primary_key=True), sa.Column("owner_id", sa.String(100), nullable=False),
        sa.Column("title", sa.String(200), nullable=False), sa.Column("age_group", sa.String(10), nullable=False),
        sa.Column("subject_id", sa.String(100), nullable=False), sa.Column("subject_name", sa.String(150), nullable=False),
        sa.Column("topic_id", sa.String(100), nullable=False), sa.Column("topic_name", sa.String(150), nullable=False),
        sa.Column("preferences", sa.JSON(), nullable=False), sa.Column("provider", sa.String(40), nullable=False),
        sa.Column("model", sa.String(120), nullable=False), sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False))
    op.create_index("ix_conversations_owner_id", "conversations", ["owner_id"])
    op.create_table("messages", sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("conversation_id", sa.String(36), sa.ForeignKey("conversations.id", ondelete="CASCADE"), nullable=False),
        sa.Column("role", sa.String(20), nullable=False), sa.Column("content", sa.Text(), nullable=False),
        sa.Column("provider", sa.String(40), nullable=False), sa.Column("model", sa.String(120), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False))
    op.create_index("ix_messages_conversation_id", "messages", ["conversation_id"])
    op.create_table("user_preferences", sa.Column("owner_id", sa.String(100), primary_key=True),
        sa.Column("explanation_style", sa.String(50), nullable=False), sa.Column("answer_length", sa.String(20), nullable=False),
        sa.Column("personality", sa.String(50), nullable=False), sa.Column("response_format", sa.String(30), nullable=False),
        sa.Column("additional_elements", sa.JSON(), nullable=False))
    op.create_table("saved_knowledge", sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("owner_id", sa.String(100), nullable=False), sa.Column("question", sa.Text(), nullable=False),
        sa.Column("normalized_question", sa.String(1000), nullable=False), sa.Column("answer", sa.Text(), nullable=False),
        sa.Column("subject_id", sa.String(100), nullable=False), sa.Column("subject_name", sa.String(150), nullable=False),
        sa.Column("topic_id", sa.String(100), nullable=False), sa.Column("topic_name", sa.String(150), nullable=False),
        sa.Column("age_group", sa.String(10), nullable=False), sa.Column("explanation_style", sa.String(50), nullable=False),
        sa.Column("provider", sa.String(40), nullable=False), sa.Column("model", sa.String(120), nullable=False),
        sa.Column("prompt_version", sa.String(30), nullable=False), sa.Column("saved_at", sa.DateTime(timezone=True), nullable=False))
    op.create_index("ix_saved_knowledge_owner_id", "saved_knowledge", ["owner_id"])
    op.create_index("ix_knowledge_duplicate", "saved_knowledge", ["owner_id", "normalized_question", "subject_id", "age_group"])

def downgrade():
    op.drop_index("ix_knowledge_duplicate", table_name="saved_knowledge")
    op.drop_index("ix_saved_knowledge_owner_id", table_name="saved_knowledge")
    op.drop_table("saved_knowledge")
    op.drop_table("user_preferences")
    op.drop_index("ix_messages_conversation_id", table_name="messages")
    op.drop_table("messages")
    op.drop_index("ix_conversations_owner_id", table_name="conversations")
    op.drop_table("conversations")
