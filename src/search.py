from src.embedding import EmbeddingManager
from src.vector_store import VectorStore
from typing import List, Dict, Any

class RAGRetriever:
    
    def __init__(self, vector_store: VectorStore, embedding_manager: EmbeddingManager):
        self.vector_store = vector_store
        self.embedding_manager = embedding_manager
        
    def retrieve(self, query: str, top_k: int = 5, score_threshold: float = 0.0) -> List[Dict[str, Any]]:
        print(f"Retrieve query: {query}")
        print(f"Top k : {top_k}, Score threshold: {score_threshold}")
        
        query_embedding = self.embedding_manager.generate_embeddings([query])[0]
        
        try:
            if self.vector_store.collection is None:
                raise RuntimeError("Vector store is not initialized")
            results = self.vector_store.collection.query(query_embeddings=[query_embedding.tolist()], n_results=top_k)
            
            retrieved_docs = []
            
            if results["documents"] and results["documents"][0]:
                documents = results['documents'][0]
                metadatas = results['metadatas'][0]
                distances = results['distances'][0]
                ids = results['ids'][0]
                
                for i, (doc_id, document, metadata, distance) in enumerate(zip(ids, documents, metadatas, distances)):
                    similarity_score = 1 - distance
                    
                    if similarity_score >= score_threshold:
                        retrieved_docs.append({
                            'id': doc_id,
                            'content': document,
                            'metadata': metadata,
                            'similarity_score': similarity_score,
                            'distance': distance,
                            'rank': i+1
                        })
                print(f"Retrieved {len(retrieved_docs)} documents (after filtering)")
            else:
                print("No document found")
            
            return retrieved_docs
        except Exception as e:
            print(f"Error during retrieval: {e}")
            return []
        
    def rag_advanced(self, query, llm, top_k=5, min_score=0.2, return_context=False):
        results = self.retrieve(query, top_k=top_k, score_threshold=min_score)
        if not results:
            return {'answer': 'No relevant context found.', 'scores': [], 'confidence': 0.0, 'context': ''}

        context = "\n\n".join([doc['content'] for doc in results])
        sources = [{
            'source': doc['metadata'].get('source_file', doc['metadata'].get('source', 'unknown')),
            'page': doc['metadata'].get('page', 'unknown'),
            'score': doc['similarity_score'],
            'preview': doc['content'][:300] + '...'
        } for doc in results]

        confidence = max([doc['similarity_score'] for doc in results])

        prompt = f"""Use the following context to answer the question concisely. \n Content:\n{context}\n\nQuestion: {query}\n\nAnswer:"""

        response = llm.invoke([prompt.format(context=context, query=query)])

        output = {
            'answer': response.content,
            'sources': sources,
            'confidence': confidence
        }

        if return_context:
            output['context'] = context

        return output