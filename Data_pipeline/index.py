import os
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, Settings
from llama_index.core.node_parser import SentenceSplitter
from llama_index.embeddings.ollama import OllamaEmbedding

def build_llamaindex_db():
    # 1. กำหนดโฟลเดอร์ต้นทางและปลายทาง
    txt_dir = r"C:\งานอัดคลิป\data\txt"
    md_dir = r"C:\งานอัดคลิป\data\md"
    db_dir = r"C:\งานอัดคลิป\Database"

    os.makedirs(db_dir, exist_ok=True)

    # 2. ตั้งค่า Embedding Model เป็น bge-m3 (รันผ่าน Ollama)
    print("กำลังตั้งค่า Embedding Model (bge-m3)...")
    Settings.embed_model = OllamaEmbedding(model_name="bge-m3:567m")

    # 3. ตั้งค่า Text Splitter (Chunk size: 1024, Overlap: 124)
    print("กำลังตั้งค่าการตัดแบ่งข้อความ...")
    Settings.text_splitter = SentenceSplitter(chunk_size=1024, chunk_overlap=124)

    # 4. โหลดเอกสารจากทั้ง 2 โฟลเดอร์
    documents = []
    if os.path.exists(txt_dir):
        print(f"กำลังโหลดเอกสารจาก: {txt_dir}")
        documents.extend(SimpleDirectoryReader(input_dir=txt_dir).load_data())
        
    if os.path.exists(md_dir):
        print(f"กำลังโหลดเอกสารจาก: {md_dir}")
        documents.extend(SimpleDirectoryReader(input_dir=md_dir).load_data())

    print(f"\nโหลดเอกสารสำเร็จ รวมทั้งหมด {len(documents)} ไฟล์")

    # 5. สร้าง Vector Database
    print("กำลังสร้าง Vector Index และทำ Embeddings (อาจใช้เวลาสักครู่)...")
    # กระบวนการ Chunking และ Embedding จะถูกทำอัตโนมัติในขั้นตอนนี้
    index = VectorStoreIndex.from_documents(documents)

    # 6. บันทึกฐานข้อมูล
    index.storage_context.persist(persist_dir=db_dir)
    print(f"เสร็จสิ้น! บันทึกฐานข้อมูล LlamaIndex เรียบร้อยแล้วที่: {db_dir}")

if __name__ == "__main__":
    build_llamaindex_db()