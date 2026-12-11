from wonderbuddy.domain.exceptions import NotFoundError

class KnowledgeService:
    def __init__(self, repositories):
        self.repositories = repositories

    def save(self, **record):
        return self.repositories.save_knowledge(**record)

    def search(self, owner_id, query="", subject=""):
        return self.repositories.search_knowledge(owner_id, query, subject)

    def open(self, record_id, owner_id):
        return self.repositories.get_knowledge(record_id, owner_id)

    def delete(self, record_id, owner_id):
        self.repositories.delete_knowledge(record_id, owner_id)
