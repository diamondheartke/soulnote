# ava/services/rag_service.py

"""
The main purpose of this service is to enable Ava have semantic based retrival into user chat history and capture
relevant information, making her feel even more personal and make a user feel seen.
"""

from sentence_transformers import SentenceTransformer
from ava.models import ConversationHistory
from ava.repositories import ConversationRepository
from django.contrib.auth.models import User

import faiss # cpu
import os

convrp = ConversationRepository(User)

class RagModel:
	def __init__(self):
		conversations = convrp.get_conversations()
		conversations_uuid = ConversationHistory.object.conversation_uuid
		messages = {}
		for conv in self.conversations:
			pass
			
		self.model = SentenceTransformer(r"ava\models\rag\sbert_model")
		self.message_embeddings = model.encode(messages)
		self.conversation_embeddings = model.encode(conversations)
		
		index_path = r"\ava\models\rag\faiss_index.bin"
		
		if not os.path.exists(index_path) and os.path.get_size(index_path):
			d = self.message_embeddings.shape[1]
			self.index = faiss.IndexFlatIp(d)
			self.index.add((self.message_embeddings, self.conversation_embeddings))
			
			faiss.write_index(self.index, index_path)
		
		self.index = faiss.read_index(index_path)
		self.index.add((self.message_embeddings, self.conversation_embeddings))

