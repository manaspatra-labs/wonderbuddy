from wonderbuddy.domain.exceptions import NotFoundError
from wonderbuddy.observability import observe_operation

class KnowledgeService:
    def __init__(self, repositories, observability=None):
        self.repositories = repositories
        self.observability = observability

    @observe_operation("wonderbuddy.knowledge.save")
    def save(self, **record):
        return self.repositories.save_knowledge(**record)

    @observe_operation("wonderbuddy.knowledge.search")
    def search(self, owner_id, query="", subject=""):
        return self.repositories.search_knowledge(owner_id, query, subject)

    @observe_operation("wonderbuddy.knowledge.open")
    def open(self, record_id, owner_id):
        return self.repositories.get_knowledge(record_id, owner_id)

    @observe_operation("wonderbuddy.knowledge.delete")
    def delete(self, record_id, owner_id):
        self.repositories.delete_knowledge(record_id, owner_id)
