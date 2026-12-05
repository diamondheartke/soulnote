# ava/services/rag_service.py

"""
The main purpose of this service is to enable Ava have semantic based retrival into user chat history and capture
relevant information, making her feel even more personal and make a user feel seen.
"""

from pathlib import Path

import faiss # cpu
import os
import numpy as np

from threading import Thread

from sentence_transformers import SentenceTransformer

from ava.models import ConversationHistory, Message

from django.conf import settings
from django.contrib.auth import get_user_model

convrp = ConversationRepository(User)

class RagModel:
	MODEL_PATH = (Path(settings.BASE_DIR) / "ava" / "models" / "rag" / "sbert_model")
	INDEX_DIRECTORY = (Path(settings.BASE_DIR) / "ava" / "models" / "rag" / "indexes")
	
	def __init__(self, user_id):
		self.model = self.load_model()

	def build_index(self):
		pass
		
	def load_model(*arges, **kwargs):
		def load(*arges, **kwargs):
			return SentenceTransformer(str(MODEL_PATH))
			
		target = Thread(target=load, daemon=True).start()
		
		return target
		
if __name__ == "__main__":
	rag = RagModel(1)
			
