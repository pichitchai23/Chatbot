from llama_index.core import StorageContext, load_index_from_storage, Settings
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.llms.ollama import Ollama

def test_rag_query():
    # 1. กำหนดโฟลเดอร์ที่เก็บฐานข้อมูล
    db_dir = r"C:\งานอัดคลิป\Database"

    # 2. ตั้งค่า LLM (gemma3:4b) และ Embedding Model (bge-m3:567m)
    print("กำลังเตรียมความพร้อมของโมเดล...")
    Settings.llm = Ollama(model="gemma3:4b", request_timeout=120.0)
    # ต้องระบุชื่อให้เป๊ะเหมือนตอนสร้าง Database
    Settings.embed_model = OllamaEmbedding(model_name="bge-m3:567m") 

    # 3. โหลดฐานข้อมูล (อ่านไฟล์ JSON ทั้งก้อนในโฟลเดอร์)
    print("กำลังโหลดฐานข้อมูล Vector DB...")
    storage_context = StorageContext.from_defaults(persist_dir=db_dir)
    index = load_index_from_storage(storage_context)

    # 4. สร้าง Query Engine (ตัวค้นหาข้อมูลและส่งให้ LLM ตอบ)
    # similarity_top_k=3 คือให้ดึงข้อความที่เกี่ยวข้องที่สุดมา 3 ชิ้นเพื่อประกอบการตอบ
    query_engine = index.as_query_engine(similarity_top_k=3)

    # 5. ทดสอบตั้งคำถาม
    query_text = "การอายัดที่ดินต้องใช้เอกสารอะไรบ้าง มีขั้นตอนอย่างไร?"
    print(f"\nคำถาม: {query_text}")
    print("ระบบกำลังค้นหาข้อมูลและประมวลผลคำตอบ (อาจใช้เวลาสักครู่)...\n")
    
    # 6. ประมวลผลและแสดงคำตอบ
    response = query_engine.query(query_text)
    
    print("--- คำตอบจาก RAG (Gemma3) ---")
    print(response)
    print("-" * 30)

    # (แถม) เช็คว่ามันดึงข้อมูลมาจากส่วนไหนของเอกสาร
    print("\n[ข้อมูลอ้างอิงที่ดึงมาใช้งาน]")
    for i, node in enumerate(response.source_nodes):
        print(f"ชิ้นที่ {i+1}: ความคล้าย {node.score:.4f}")

if __name__ == "__main__":
    test_rag_query()